# Task 04 - Capstone: Complete IoT System

## Overview
Task 04 brings the sensor, network transport, and dashboard together. The system uses an Arduino Uno with an HC-SR04 ultrasonic sensor, a Python serial-to-MQTT gateway, an MQTT broker, and a browser dashboard.

## Architecture
See [`SYSTEM_DIAGRAM.md`](SYSTEM_DIAGRAM.md) for the Mermaid system diagram and design notes.

**Data path:** HC-SR04 → Arduino Uno → USB Serial → Python MQTT Gateway → MQTT Broker → Web Dashboard.

## Dashboard
Open [`dashboard/index.html`](dashboard/index.html) in a modern browser. The default demo broker is `wss://broker.emqx.io:8084/mqtt`, and the default topic is `upstartinterns/deepak/ultrasonic`. The broker URL and topic can be changed in the dashboard.

The Python gateway must publish to the same broker and topic. Example, when the Arduino is physically connected:

```bash
python mqtt_gateway.py --port COM3 --baud 9600 --broker broker.emqx.io --mqtt-port 1883 --topic upstartinterns/deepak/ultrasonic
```

Replace `COM3` with the actual serial port. The command expects JSON readings from the Arduino over USB serial.

## Example message
```json
{"device":"uno-ultrasonic-01","distance_cm":24.6}
```

The dashboard accepts `distance_cm`, `distanceCm`, `distance`, or `distanceCM` as the distance field.

## Reliability
The existing Python gateway buffers readings locally when its MQTT connection is unavailable and replays them after reconnecting. It publishes with QoS 1. The browser dashboard automatically reconnects and displays the latest 30 readings.

## Security
The firmware and dashboard contain no broker password or API secret. The public broker/topic are for demonstration only; do not send private data. A production deployment should use a private broker, TLS, authentication, and topic access controls.

## Hardware test limitation
Wokwi simulation has been used for sensor JSON output. Physical Arduino COM-port and end-to-end hardware testing remain pending because physical Arduino hardware is not available. These tests must be completed on real hardware before claiming hardware validation.
