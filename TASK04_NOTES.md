# Task 04 - Capstone Notes

## Objective
Connect the sensor device, MQTT transport, and a human-readable dashboard into one end-to-end IoT demonstration.

## Existing project reused
- Arduino Uno and HC-SR04 sensor from the earlier tasks.
- Python serial-to-MQTT gateway (`mqtt_gateway.py`).
- Existing MQTT topic: `upstartinterns/deepak/ultrasonic`.

## Task 04 additions
- `dashboard/index.html`: browser dashboard using MQTT over secure WebSockets.
- `SYSTEM_DIAGRAM.md`: system architecture, data flow, reliability, and security notes.

## Run the dashboard
1. Open `dashboard/index.html` in a modern browser.
2. Keep the broker URL as `wss://broker.emqx.io:8084/mqtt` for the demo.
3. Keep the topic as `upstartinterns/deepak/ultrasonic`.
4. The dashboard should show Connected when the WebSocket broker is reachable.
5. Send a JSON message to the same broker and topic to verify the display.

## Run the existing Python gateway with the matching broker
From the repository root, use the actual serial port when physical Arduino hardware is available:

```bash
python mqtt_gateway.py --port COM3 --baud 9600 --broker broker.emqx.io --mqtt-port 1883 --topic upstartinterns/deepak/ultrasonic
```

Replace `COM3` with the actual port on the computer. This command requires the Arduino to be connected and sending JSON lines over serial.

## Expected JSON payload
The dashboard accepts a numeric distance in any of these fields: `distance_cm`, `distanceCm`, `distance`, or `distanceCM`.

Example:

```json
{"device":"uno-ultrasonic-01","distance_cm":24.6}
```

## Current validation status
- The user has reported that Wokwi produces JSON distance readings.
- Actual Arduino COM-port and physical MQTT hardware testing remain pending because physical Arduino hardware is not available.
- A live dashboard connection depends on the selected public broker's WebSocket service being reachable.
- Do not claim physical hardware testing is complete until it has been performed.

## Reliability and security decisions
- The existing gateway maintains a local pending-readings queue and uses MQTT QoS 1.
- The dashboard reconnects automatically and retains only the latest 30 points in its chart.
- No password or secret is included in firmware or dashboard code.
- The public broker/topic are for demonstration only; use authenticated private infrastructure for production.
