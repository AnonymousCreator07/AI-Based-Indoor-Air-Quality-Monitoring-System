# Firmware Workflow

The firmware executes a continuous monitoring and control cycle to maintain indoor air quality.

---

## System Initialization

During startup the firmware performs the following operations:

- Initializes Serial Communication
- Initializes I2C Interface
- Initializes LCD Display
- Initializes DHT11 Sensor
- Initializes Optical Dust Sensor
- Configures GPIO Pins
- Configures PWM Output
- Connects to Wi-Fi (if available)
- Connects to Blynk Cloud (if connected to Wi-Fi)

---

## Sensor Acquisition

The firmware periodically collects data from:

- Temperature Sensor
- Humidity Sensor
- MQ2 Gas Sensor
- MQ7 Carbon Monoxide Sensor
- MQ135 Air Quality Sensor

---

## Data Processing

The acquired analog readings are normalized to a common percentage scale before further processing.

Temperature is independently scaled to match the fusion score calculation.

---

## Fusion Score Calculation

A weighted fusion score is computed using:

- MQ2
- MQ7
- MQ135
- Temperature
- Humidity

This score represents the overall environmental condition and is used for automatic fan control.

---

## Fan Control

The firmware supports two operating modes.

### Automatic Mode

The PWM duty cycle is calculated using the environmental fusion score.

Higher pollution levels result in higher fan speeds.

### Manual Mode

Fan speed is controlled directly using the Blynk mobile application.

---

## LCD Display

The LCD cycles through multiple information screens displaying:

- Temperature
- Humidity
- MQ2
- MQ7
- MQ135
- Fan Speed

The display automatically changes every two seconds.

---

## Cloud Communication

The firmware uploads sensor readings to the Blynk cloud platform including:

- Temperature
- Humidity
- MQ2
- MQ7
- MQ135
- Fan Speed

---

## Serial Monitoring

Diagnostic information is continuously printed to the Serial Monitor for debugging and performance verification.

---

## Continuous Operation

The complete monitoring cycle repeats every two seconds to provide near real-time environmental monitoring.
