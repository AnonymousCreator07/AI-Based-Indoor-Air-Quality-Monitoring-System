# Communication Protocol

## Overview

The ESP32 firmware utilizes multiple communication protocols to interface with environmental sensors, peripheral devices, and the cloud platform. These communication interfaces enable real-time data acquisition, local display, cloud monitoring, and remote fan control.

The firmware also implements automatic Wi-Fi and Blynk reconnection mechanisms to ensure reliable long-term operation.

---

# Communication Architecture

```
Environmental Sensors
        │
        │
 ┌──────┴─────────────┐
 │                    │
ADC                 Digital
 │                    │
 └──────┬─────────────┘
        │
        ▼
      ESP32
        │
 ┌──────┼─────────────┐
 │                    │
I2C                 Wi-Fi
 │                    │
 ▼                    ▼
LCD              Blynk Cloud
                     │
                     ▼
              Mobile Application
```

---

# ADC Communication

The ESP32 continuously samples analog environmental sensors through its built-in 12-bit Analog-to-Digital Converter (ADC).

| GPIO | Sensor | Parameter |
|------|--------|-----------|
| GPIO32 | MQ2 | Smoke, LPG and Combustible Gases |
| GPIO33 | MQ7 | Carbon Monoxide (CO) |
| GPIO34 | MQ135 | Indoor Air Quality |

The analog values are normalized before being used in the fusion algorithm.

---

# Digital Communication

## DHT11

The DHT11 sensor communicates with the ESP32 using a single digital GPIO pin.

Measured Parameters:

- Temperature
- Relative Humidity

---

# I2C Communication

The firmware communicates with the 16×2 LCD over the I2C bus.

| Peripheral | Interface |
|------------|-----------|
| LCD Display | I2C |

Default Address:

```
0x27
```

The LCD cycles through multiple display pages showing:

- Temperature
- Humidity
- MQ2
- MQ7
- MQ135
- Fan Speed

---

# PWM Communication

PWM output is generated on GPIO27 to regulate the speed of the air purification fan through the L298N motor driver.

Configuration:

- Frequency: **1000 Hz**
- Resolution: **8-bit**
- Duty Cycle: **0–255**

The firmware supports two operating modes:

### Automatic Mode

Fan speed is dynamically adjusted using the environmental fusion score calculated from normalized sensor readings.

### Manual Mode

Fan speed is remotely controlled through the Blynk mobile application.

---

# Wi-Fi Communication

The ESP32 connects to a local Wi-Fi network to enable Internet connectivity and cloud communication.

The firmware continuously monitors the Wi-Fi connection status.

If the connection is lost, the firmware automatically attempts reconnection every **5 seconds** until connectivity is restored.

This ensures uninterrupted operation without requiring a system restart.

---

# Blynk Cloud Communication

The firmware communicates with the Blynk IoT platform for remote monitoring and fan control.

Sensor values are uploaded only when an active Blynk connection is available.

## Virtual Pin Mapping

| Virtual Pin | Parameter |
|-------------|-----------|
| V0 | MQ135 Reading |
| V1 | MQ7 Reading |
| V2 | MQ2 Reading |
| V3 | Temperature |
| V4 | Relative Humidity |
| V7 | Fan Operating Mode |
| V8 | Manual Fan Speed |
| V9 | Current Fan Speed (%) |

The firmware also monitors the Blynk connection status.

If the Wi-Fi connection is active but the Blynk session is interrupted, the firmware automatically attempts to reconnect to the Blynk cloud every **5 seconds**.

This mechanism improves system reliability during temporary network outages.

---

# Serial Communication

The Serial Monitor operates at **115200 baud**.

It provides real-time diagnostic information, including:

- Temperature
- Humidity
- MQ2 Reading
- MQ7 Reading
- MQ135 Reading
- Fan Speed
- System Status

The serial output is primarily intended for debugging, firmware validation, and sensor calibration.

---

# Communication Reliability

To improve long-term stability, the firmware implements several fault-tolerant communication strategies:

- Automatic Wi-Fi reconnection
- Automatic Blynk reconnection
- Conditional cloud data transmission
- Continuous local operation during network outages
- Independent sensor acquisition and fan control, even when cloud connectivity is unavailable

This architecture ensures that environmental monitoring and air purification continue uninterrupted regardless of temporary Internet connectivity issues.
