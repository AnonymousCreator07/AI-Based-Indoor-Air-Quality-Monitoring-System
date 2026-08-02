# Pin Configuration

The firmware interfaces with multiple sensors and peripherals using the ESP32 GPIOs.

## Analog Inputs

| GPIO | Peripheral |
|------|------------|
| GPIO32 | MQ2 Gas Sensor |
| GPIO33 | MQ7 Carbon Monoxide Sensor |
| GPIO34 | MQ135 Air Quality Sensor |

---

## Digital Inputs

| GPIO | Peripheral |
|------|------------|
| GPIO4 | DHT11 Temperature & Humidity Sensor |

---

## Motor Driver

| GPIO | Function |
|------|----------|
| GPIO25 | Motor Direction IN1 |
| GPIO26 | Motor Direction IN2 |
| GPIO27 | PWM Fan Speed Control |

---

## I2C Communication

| GPIO | Function |
|------|----------|
| GPIO21 | SDA |
| GPIO22 | SCL |

---

The detailed hardware wiring is documented in:

```

hardware/ESP32_Pin_Connections.md

```
hardware/ESP32_Pin_Connections.md

```
