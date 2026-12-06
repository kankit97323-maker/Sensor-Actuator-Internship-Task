# Task 3: Network-Connected Device

## Aim
Send HC-SR04 distance readings from an Arduino Uno to an MQTT broker through a laptop acting as a Wi-Fi gateway.

## Hardware
- Arduino Uno
- HC-SR04 ultrasonic sensor
- USB cable
- Laptop with Wi-Fi
- Optional LED and 220-ohm resistor

## Wiring
| Component | Arduino Uno |
|---|---|
| HC-SR04 VCC | 5V |
| HC-SR04 GND | GND |
| HC-SR04 TRIG | D9 |
| HC-SR04 ECHO | D10 |
| Optional LED anode | D3 through 220-ohm resistor |
| Optional LED cathode | GND |

## Architecture
Arduino measures distance and sends one JSON line over USB Serial. The laptop runs `mqtt_gateway.py`, reads the serial data, and publishes it to MQTT over the laptop's Wi-Fi connection.

## Features
- MQTT automatic reconnect attempts
- Local offline buffer in `pending_readings.jsonl`
- Buffered messages published in order after reconnection
- Queue limit: 2,000 readings; oldest readings are dropped if full
- Arduino sampling scheduled with `millis()`; no `delay()` in `loop()`

## Setup
1. Open `task03_network.ino` in Arduino IDE.
2. Select Arduino Uno and the correct port, then upload.
3. Close Arduino IDE Serial Monitor before starting the gateway.
4. Install dependencies: `python -m pip install -r requirements.txt`
5. Run on Windows: `python mqtt_gateway.py --port COM3` (replace COM3 with your actual port).
6. On Linux, a typical command is `python mqtt_gateway.py --port /dev/ttyACM0`.
7. Subscribe to `upstartinterns/deepak/ultrasonic` using an MQTT client to view JSON readings.

## Example MQTT Message
```json
{"device":"uno-ultrasonic-01","seq":12,"uptime_ms":6000,"distance_cm":18.42,"gateway_received_unix":1760000000}
```

## Important Notes
- Arduino Uno has no built-in Wi-Fi. The laptop is the network gateway and must stay connected to the Uno by USB and to Wi-Fi.
- The default `test.mosquitto.org` broker is public. Use it only for non-sensitive demo readings; other users may see messages on a public topic.
- MQTT QoS 1 can occasionally deliver a duplicate after a connection interruption.
- `pulseIn()` has a finite timeout; it may briefly wait for an echo, but it cannot wait indefinitely.
