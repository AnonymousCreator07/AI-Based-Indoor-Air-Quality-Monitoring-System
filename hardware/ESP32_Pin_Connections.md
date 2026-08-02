# ESP32 Pin Connections

## Overview

The ESP32 Development Board serves as the central processing unit of the Indoor Air Quality Monitoring System. It interfaces with multiple environmental sensors, processes the acquired data, controls the air purification fan using PWM, communicates with the Blynk IoT platform over Wi-Fi, and displays real-time environmental parameters on a 16×2 I2C LCD.

---

# ESP32 GPIO Mapping

| ESP32 GPIO | Connected Device | Interface | Function |
|------------|------------------|-----------|----------|
| GPIO 4 | DHT22 Temperature & Humidity Sensor | Digital | Reads temperature and relative humidity |
| GPIO 32 | MQ2 Gas Sensor | Analog Input | Smoke, LPG and combustible gas sensing |
| GPIO 33 | MQ7 Gas Sensor | Analog Input | Carbon Monoxide (CO) sensing |
| GPIO 34 | MQ135 Gas Sensor | Analog Input | Indoor air quality sensing |
| GPIO 21 | I2C SDA | I2C | LCD Data Line |
| GPIO 22 | I2C SCL | I2C | LCD Clock Line |
| GPIO 25 | L298N Motor Driver IN1 | Digital Output | Fan Rotation Direction Control |
| GPIO 26 | L298N Motor Driver IN2 | Digital Output | Fan Rotation Direction Control |
| GPIO 27 | L298N Motor Driver ENA | PWM Output | Fan Speed Control |
| USB | Serial Monitor | USB UART | Debugging and Programming |

---

# Communication Interfaces

## Analog Inputs

The following sensors provide analog voltage outputs that are converted into digital values using the ESP32's built-in ADC.

| Sensor | GPIO |
|---------|------|
| MQ2 | GPIO32 |
| MQ7 | GPIO33 |
| MQ135 | GPIO34 |

---

## Digital Input

| Sensor | GPIO |
|---------|------|
| DHT22 | GPIO4 |

---

## I2C Communication

The 16×2 LCD communicates using the ESP32's I2C interface.

| ESP32 Pin | Function |
|------------|----------|
| GPIO21 | SDA |
| GPIO22 | SCL |

LCD I2C Address:

```
0x27
```

---

## PWM Output

The air purification fan is driven through an L298N motor driver.

| GPIO | Function |
|-------|----------|
| GPIO27 | PWM Speed Control (ENA) |

PWM Configuration:

- Frequency: **1000 Hz**
- Resolution: **8-bit**
- Duty Cycle: **0–255**

Fan speed is automatically adjusted based on the calculated air quality score or manually controlled through the Blynk mobile application.

---

# Wi-Fi Connectivity

The ESP32 connects to a Wi-Fi network to enable cloud-based monitoring using the Blynk IoT platform.

The firmware periodically uploads:

- Temperature
- Humidity
- MQ2 Reading
- MQ7 Reading
- MQ135 Reading
- Fan Speed

allowing real-time visualization and remote monitoring.

---

# Functional Overview

The ESP32 performs the following operations:

1. Reads data from all connected environmental sensors.
2. Normalizes the sensor values.
3. Computes an overall air quality fusion score.
4. Automatically determines the required fan speed.
5. Drives the air purifier using PWM.
6. Displays environmental information on the LCD.
7. Uploads sensor readings and system status to the Blynk cloud platform.
8. Continuously repeats the monitoring cycle for real-time indoor air quality assessment.

---

# Connection Notes

- All sensors share a common ground (GND) with the ESP32.
- Analog sensors operate using the ESP32's ADC channels.
- The DHT22 communicates through a single digital GPIO pin.
- The LCD utilizes the ESP32's default I2C interface.
- The L298N motor driver isolates the high-current fan load from the ESP32 while enabling PWM-based speed control.
