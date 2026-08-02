# Sensor Specifications

## Overview

The Indoor Air Quality Monitoring System utilizes a combination of environmental sensors to continuously monitor atmospheric conditions. The collected sensor readings are processed by the ESP32 microcontroller and used as input features for the machine learning-based IAQ prediction and forecasting modules.

---

## Sensor Summary

| Sensor | Parameter Measured | Output Type | Purpose |
|---------|-------------------|-------------|---------|
| MQ2 | Smoke, LPG, Methane, Hydrogen | Analog | Detection of combustible gases and smoke |
| MQ7 | Carbon Monoxide (CO) | Analog | Monitoring of carbon monoxide concentration |
| MQ135 | Air Quality (NH₃, Benzene, Smoke, CO₂ Proxy) | Analog | Overall indoor air quality assessment |
| DHT22 | Temperature and Relative Humidity | Digital | Environmental monitoring |

---

## Sensor Descriptions

### MQ2 Gas Sensor

The MQ2 sensor is used for detecting combustible gases and smoke. In this project, its analog output is utilized as one of the input features for estimating the Indoor Air Quality (IAQ) index.

**Measured Parameters**
- Smoke
- LPG
- Methane
- Hydrogen

**Output**
- Analog Voltage

---

### MQ7 Carbon Monoxide Sensor

The MQ7 sensor measures the concentration of carbon monoxide (CO), an important indoor pollutant that directly impacts air quality.

**Measured Parameter**
- Carbon Monoxide (CO)

**Output**
- Analog Voltage

---

### MQ135 Air Quality Sensor

The MQ135 sensor is widely used for indoor air quality monitoring. It responds to several gases and serves as a general indicator of air pollution levels.

**Measured Parameters**
- Ammonia (NH₃)
- Benzene
- Smoke
- Carbon Dioxide (Approximate Indicator)

**Output**
- Analog Voltage

---

### DHT22 Temperature & Humidity Sensor

The DHT22 sensor provides digital measurements of ambient temperature and relative humidity, which are important environmental variables used by the machine learning models.

**Measured Parameters**
- Temperature
- Relative Humidity

**Output**
- Digital Signal

---

## Sensor Integration

All sensor readings are acquired by the ESP32 development board, synchronized, and stored for preprocessing. After feature engineering, the processed data is used by the IAQ prediction and forecasting models to estimate current and future indoor air quality conditions.

---

## Future Improvements

- Addition of a CO₂ NDIR sensor for direct carbon dioxide measurement.
- Addition of PM 2.5 and PM 10 sensors for particulate matter concentration measurement.
- Automatic sensor calibration.
- Improved sensor fusion for enhanced prediction accuracy.
