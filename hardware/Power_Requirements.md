# Power Requirements

## Overview

The Indoor Air Quality Monitoring System is powered using a standard 5 V USB power source. The ESP32 development board regulates the supply voltage required for its onboard circuitry while simultaneously powering the connected environmental sensors.

---

## Power Supply

| Component | Specification |
|-----------|--------------|
| Input Voltage | 5 V DC |
| Power Source | USB Adapter / Laptop USB Port / Power Bank |
| ESP32 Logic Voltage | 3.3 V |

---

## Hardware Power Consumption

The overall system consists of multiple sensors connected to the ESP32. The power requirement depends on the active sensors and sampling frequency.

| Component | Supply Voltage |
|-----------|----------------|
| ESP32 Development Board | 5 V USB (3.3 V Logic) |
| MQ2 Sensor | 5 V |
| MQ7 Sensor | 5 V |
| MQ135 Sensor | 5 V |
| DHT22 Sensor | 3.3–5 V |
| PM2.5 Sensor | 5 V |

---

## Power Considerations

- A stable 5 V USB supply is recommended for reliable operation.
- Gas sensors (MQ2, MQ7, and MQ135) require a short warm-up period before producing stable measurements.
- Avoid powering the system from unstable USB sources that may introduce sensor noise or voltage fluctuations.
- Ensure all sensor grounds share a common reference with the ESP32.

---

## Recommended Power Sources

- USB Wall Adapter (5 V)
- Laptop USB Port
- Portable Power Bank
- Regulated DC Power Supply (5 V)

---

## Future Improvements

Future versions of the system may incorporate:

- Rechargeable lithium battery operation
- Battery Management System (BMS)
- Low-power sleep modes for extended runtime
- Solar-powered operation for autonomous deployments
- Battery level monitoring and power optimization
