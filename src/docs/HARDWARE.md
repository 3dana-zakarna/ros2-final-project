# Hardware design

![Wiring diagram](wiring.png)

## Parts list
| Part | Qty | Supply voltage | Signal level |
|---|---|---|---|
| Raspberry Pi 4 | 1 | 5 V (USB-C power bank, 3 A) | 3.3 V GPIO |
| HC-SR04 ultrasonic sensor | 1 | 5 V | ECHO is 5 V, divided to 3.3 V |
| TB6612FNG motor driver | 1 | VCC 3.3 V, VM 6 V | 3.3 V |
| DC gear motor (TT) with wheel | 2 | 3-6 V | from driver |
| Battery pack 4 x AA | 1 | 6 V | motors only |
| Speaker with amplifier | 1 | 5 V (USB) | 3.5 mm audio |
| Resistors 1 kOhm and 2 kOhm | 1 + 1 | - | ECHO divider |
| Caster wheel | 1 | - | - |

## Pin numbers
| Signal | GPIO (BCM) | Physical pin |
|---|---|---|
| HC-SR04 VCC | 5 V | 2 |
| HC-SR04 TRIG | GPIO23 | 16 |
| HC-SR04 ECHO (through divider) | GPIO24 | 18 |
| Driver VCC | 3.3 V | 1 |
| Driver STBY | GPIO25 | 22 |
| Left motor PWMA / AIN1 / AIN2 | GPIO12 / 5 / 6 | 32 / 29 / 31 |
| Right motor PWMB / BIN1 / BIN2 | GPIO13 / 16 / 26 | 33 / 36 / 37 |
| Ground | GND | 6, 14 |

All grounds (Pi, driver, sensor, motor battery) are connected together.
The display is optional and is not wired in this version.
