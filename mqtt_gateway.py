#!/usr/bin/env python3
"""USB Serial -> MQTT gateway. Offline readings are saved locally and replayed."""
import argparse, json, os, threading, time
import serial
import paho.mqtt.client as mqtt

QUEUE_FILE = "pending_readings.jsonl"
MAX_QUEUE_ITEMS = 2000
lock = threading.Lock()
pending = []
connected = threading.Event()
inflight_mid = None
client = None
topic = None

def save_queue_locked():
    tmp = QUEUE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for item in pending:
            f.write(json.dumps(item, separators=(",", ":")) + "\n")
    os.replace(tmp, QUEUE_FILE)

def load_queue():
    global pending
    if os.path.exists(QUEUE_FILE):
        with open(QUEUE_FILE, encoding="utf-8") as f:
            for line in f:
                try:
                    pending.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    pending = pending[-MAX_QUEUE_ITEMS:]

def enqueue(item):
    with lock:
        pending.append(item)
        if len(pending) > MAX_QUEUE_ITEMS:
            pending.pop(0)
        save_queue_locked()

def publish_next():
    global inflight_mid
    if not connected.is_set():
        return
    with lock:
        if inflight_mid is not None or not pending:
            return
        info = client.publish(topic, json.dumps(pending[0]), qos=1)
        if info.rc == mqtt.MQTT_ERR_SUCCESS:
            inflight_mid = info.mid

def on_connect(c, userdata, flags, reason_code, properties):
    if int(reason_code) == 0:
        print("MQTT connected")
        connected.set()
        publish_next()
    else:
        print("MQTT connection failed:", reason_code)
        connected.clear()

def on_disconnect(c, userdata, disconnect_flags, reason_code, properties):
    connected.clear()
    print("MQTT disconnected; readings will be buffered")

def on_publish(c, userdata, mid, reason_code, properties):
    global inflight_mid
    with lock:
        if inflight_mid == mid:
            if pending:
                pending.pop(0)
                save_queue_locked()
            inflight_mid = None
    publish_next()

def main():
    global client, topic
    p = argparse.ArgumentParser()
    p.add_argument("--port", required=True, help="COM3 or /dev/ttyACM0")
    p.add_argument("--baud", type=int, default=9600)
    p.add_argument("--broker", default="test.mosquitto.org")
    p.add_argument("--mqtt-port", type=int, default=1883)
    p.add_argument("--topic", default="upstartinterns/deepak/ultrasonic")
    a = p.parse_args()
    topic = a.topic
    load_queue()
    print("Previously buffered readings:", len(pending))

    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
                         client_id="uno-gateway-" + str(int(time.time())))
    client.on_connect, client.on_disconnect, client.on_publish = on_connect, on_disconnect, on_publish
    client.reconnect_delay_set(min_delay=1, max_delay=30)
    client.connect_async(a.broker, a.mqtt_port, keepalive=30)
    client.loop_start()

    try:
        with serial.Serial(a.port, a.baud, timeout=1) as ser:
            time.sleep(2)  # allow Uno to reset after serial connection
            print("Serial connected. Waiting for Arduino JSON readings...")
            while True:
                line = ser.readline().decode("utf-8", errors="replace").strip()
                if not line:
                    continue
                try:
                    reading = json.loads(line)
                    if reading.get("device") != "uno-ultrasonic-01":
                        continue
                except (json.JSONDecodeError, AttributeError):
                    print("Ignored serial line:", line)
                    continue
                reading["gateway_received_unix"] = int(time.time())
                enqueue(reading)
                print("Received:", reading)
                if connected.is_set():
                    publish_next()
                else:
                    print("Saved offline. Buffered:", len(pending))
    except KeyboardInterrupt:
        print("Stopping gateway...")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
