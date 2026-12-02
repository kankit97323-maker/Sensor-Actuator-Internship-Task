# Ultrasonic Distance Detection with LED Response

## Overview
This project uses an HC-SR04 ultrasonic sensor with an Arduino Uno to measure distance. An LED turns ON when an object is detected within 10 cm and turns OFF when the object is farther away.

## Components
- Arduino Uno
- HC-SR04 ultrasonic distance sensor
- LED
- 220 ohm resistor
- Breadboard and jumper wires

## Wiring
| Component | Arduino connection |
|---|---|
| HC-SR04 VCC | 5V |
| HC-SR04 GND | GND |
| HC-SR04 TRIG | D9 |
| HC-SR04 ECHO | D10 |
| LED anode (+) | D3 through 220 ohm resistor |
| LED cathode (-) | GND |

See `wiring_diagram.png`.

## How it works
1. The Arduino sends a short trigger pulse to the HC-SR04.
2. The sensor returns an echo pulse; the Arduino measures its duration.
3. Distance is calculated from the echo duration.
4. The sensor is read approximately every 200 milliseconds.
5. If distance is 10 cm or less, the LED turns ON. Otherwise it turns OFF.

## Code
Open `sensor_actuator.ino` in the Arduino IDE, select the correct Arduino board and port, then upload.

## Simulation
The circuit can also be recreated and tested in Tinkercad Circuits. Adjust the simulated object's distance and check the LED response and Serial Monitor.

## Files
- `sensor_actuator.ino` — Arduino program
- `wiring_diagram.png` — wiring diagram
