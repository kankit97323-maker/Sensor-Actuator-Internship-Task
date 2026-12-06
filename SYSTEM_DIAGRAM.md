# Task 04 - IoT System Diagram

```mermaid
flowchart LR
    A["HC-SR04 ultrasonic sensor"] --> B["Arduino Uno"]
    B -->|"JSON over USB Serial"| C["Python MQTT Gateway"]
    C -->|"MQTT publish · QoS 1"| D["MQTT Broker"]
    D -->|"MQTT over WebSocket · subscribe"| E["Web Dashboard"]
    C -.->|"Offline queue: pending_readings.jsonl"| F["Local storage"]
    F -.->|"Replay after reconnect"| C
```

## Data flow

1. The HC-SR04 measures distance and the Arduino prepares a JSON reading.
2. The laptop gateway reads JSON lines from the Arduino USB serial port.
3. The Python gateway publishes readings to the configured MQTT broker.
4. The browser dashboard subscribes to the same topic over secure WebSockets.
5. If the gateway loses its broker connection, it stores readings locally and replays them after reconnecting.

## Power and reliability considerations

- Power the Arduino Uno and HC-SR04 from a stable regulated 5 V supply, observing the board's USB/power limits.
- Keep sensor wiring short and ensure a common ground.
- The gateway uses a persistent local queue and MQTT QoS 1 publishing.
- The dashboard automatically reconnects and displays the latest 30 readings.
- A public MQTT broker is suitable only for a demonstration. Use a private broker with authentication and TLS for a real deployment.

## Security

- No broker password or API secret is embedded in the Arduino firmware or dashboard source.
- The demo uses a public broker and a public topic; do not publish personal or confidential data.
- For production, provision unique credentials outside source control, enable broker ACLs, and use TLS.
