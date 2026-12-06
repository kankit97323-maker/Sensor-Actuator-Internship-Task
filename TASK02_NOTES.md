# Task 02 - Timers and Non-Blocking Code

## Objective
Rewrite the sensor loop so that scheduling does not use `delay()` and multiple tasks can run at different rates.

## Task timing
- Ultrasonic sensor trigger: every 200 ms
- LED update: every 50 ms
- Serial output: every 500 ms

## Implementation
- `millis()` is used to schedule the periodic tasks.
- An interrupt on the Arduino Uno Echo pin (D2) captures the echo pulse duration.
- The main loop keeps checking and scheduling tasks without waiting for long delays.
- A short `delayMicroseconds(10)` is used only to generate the HC-SR04 trigger pulse.

## Why non-blocking code?
Using `delay()` pauses normal loop execution for the duration of the delay. Using `millis()` lets the program check elapsed time and keep multiple tasks running at their own intervals.

## Wiring
| Component | Arduino Uno connection |
|---|---|
| HC-SR04 VCC | 5V |
| HC-SR04 GND | GND |
| HC-SR04 TRIG | D9 |
| HC-SR04 ECHO | D2 (interrupt pin) |
| LED anode (+) | D3 through 220 ohm resistor |
| LED cathode (-) | GND |
