# Firmware Workflow

The firmware executes a continuous monitoring and control cycle to maintain indoor air quality while ensuring reliable local operation and cloud connectivity.

---

## System Initialization

During startup the firmware performs the following operations:

- Initializes Serial Communication
- Initializes I2C Interface
- Initializes LCD Display
- Initializes DHT11 Sensor
- Configures Analog and Digital GPIO Pins
- Configures PWM for Fan Speed Control
- Connects to the configured Wi-Fi network
- Establishes communication with the Blynk IoT platform

---

## Network Management

Before each monitoring cycle, the firmware verifies network connectivity.

### Wi-Fi Monitoring

- Continuously checks Wi-Fi connection status.
- Automatically attempts reconnection every **5 seconds** if the connection is lost.
- Continues local monitoring and fan control during temporary network outages.

### Blynk Monitoring

- Verifies Blynk cloud connectivity after confirming Wi-Fi availability.
- Automatically reconnects to the Blynk server if disconnected.
- Sensor data is transmitted only when an active Blynk session is available.

---

## Sensor Acquisition

The firmware periodically acquires environmental data from:

- Temperature Sensor (DHT11)
- Humidity Sensor (DHT11)
- MQ2 Gas Sensor
- MQ7 Carbon Monoxide Sensor
- MQ135 Air Quality Sensor

---

## Data Processing

The acquired sensor readings undergo preprocessing before being used for fan control.

Processing steps include:

- Reading raw analog and digital sensor values
- Normalizing gas sensor outputs
- Scaling temperature values
- Preparing sensor data for environmental assessment

---

## Fusion Score Calculation

A weighted environmental fusion score is computed using:

- MQ2
- MQ7
- MQ135
- Temperature
- Relative Humidity

The calculated score provides an overall indication of indoor environmental conditions and serves as the primary input for automatic fan speed regulation.

---

## Fan Control

The firmware supports two operating modes.

### Automatic Mode

The PWM duty cycle is calculated from the environmental fusion score.

Higher pollution levels result in increased fan speed.

### Manual Mode

Fan speed is directly controlled through the Blynk mobile application using the user-selected speed value.

---

## Cloud Communication

When connected to the Blynk IoT platform, the firmware uploads:

- Temperature
- Relative Humidity
- MQ2 Reading
- MQ7 Reading
- MQ135 Reading
- Fan Speed
- Current Operating Mode

Cloud communication is skipped automatically whenever the Blynk connection is unavailable, allowing uninterrupted local operation.

---

## LCD Display

The LCD cycles through multiple display screens every two seconds, showing:

- Temperature
- Relative Humidity
- MQ2 Reading
- MQ7 Reading
- MQ135 Reading
- Fan Speed Percentage

---

## Serial Monitoring

Diagnostic information is continuously printed to the Serial Monitor, including:

- Temperature
- Humidity
- MQ2
- MQ7
- MQ135
- Fan Speed

The serial output assists with debugging, firmware validation, and sensor calibration.

---

## Continuous Operation

The firmware continuously repeats the following sequence:

1. Verify Wi-Fi connection.
2. Verify Blynk connection.
3. Acquire sensor readings.
4. Normalize and process sensor data.
5. Compute the environmental fusion score.
6. Determine fan speed based on the selected operating mode.
7. Drive the air purifier fan using PWM.
8. Update the LCD display.
9. Upload data to the Blynk cloud (when connected).
10. Print diagnostic information to the Serial Monitor.
11. Wait for the next acquisition cycle.

This workflow ensures reliable environmental monitoring, intelligent air purification, and continuous local operation even during temporary network interruptions.
