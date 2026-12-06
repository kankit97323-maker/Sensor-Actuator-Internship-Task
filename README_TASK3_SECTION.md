## Task 3: Network-Connected Device

### Overview
This task sends HC-SR04 distance readings from an Arduino Uno to an MQTT broker. The Arduino sends JSON data over USB Serial, and a laptop connected to Wi-Fi acts as the network gateway.

### Features
- Sensor readings published over MQTT
- Automatic MQTT reconnection attempts
- Offline readings buffered locally
- Buffered readings sent after reconnection
- Sampling schedule uses `millis()`

### Hardware
- Arduino Uno
- HC-SR04 ultrasonic sensor
- USB-connected laptop with Wi-Fi
- Optional LED and 220-ohm resistor

### Files
- `task03_network.ino` – Arduino Uno program
- `mqtt_gateway.py` – Laptop serial-to-MQTT gateway
- `requirements.txt` – Python dependencies
- `TASK03_NOTES.md` – Wiring, setup, and explanation

### How to Run
Follow the step-by-step instructions in `TASK03_NOTES.md`.

### Network Architecture
Arduino Uno → USB Serial → Laptop Wi-Fi Gateway → MQTT Broker
