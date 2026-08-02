# 🌍 AI-Based Indoor Air Quality Monitoring, Prediction and Forecasting System

An end-to-end **IoT and Artificial Intelligence** solution for real-time Indoor Air Quality (IAQ) monitoring, intelligent air purification, current IAQ prediction, and future IAQ forecasting using an ESP32-based embedded system and machine learning.

The system continuously acquires environmental data from multiple sensors, processes and analyzes the collected information, automatically regulates air purifier speed, and predicts both current and future indoor air quality to enable proactive environmental management.

---

## ✨ Project Highlights

- 🌫️ Real-time Indoor Air Quality Monitoring
- 🤖 Machine Learning-based IAQ Prediction
- 📈 Deep Learning-based Multi-step IAQ Forecasting
- 🌡️ Multi-sensor Environmental Data Acquisition
- 🌐 IoT-enabled Cloud Monitoring using Blynk
- 💨 Automatic Air Purifier Control
- 📱 Remote Monitoring and Manual Fan Control
- 📊 Real-time LCD Display
- 🔄 Automatic Wi-Fi & Cloud Reconnection
- 🧠 Feature Engineering and Time-Series Analysis
- 📑 Research-Oriented Implementation

---

# 📌 Project Overview

Poor indoor air quality has become a major concern in residential, commercial, healthcare, and educational environments. Conventional air quality monitoring systems typically provide only real-time measurements without offering predictive insights.

This project addresses that limitation by integrating IoT, Embedded Systems, Machine Learning, and Deep Learning into a unified platform capable of:

- Monitoring indoor environmental conditions
- Predicting the current Indoor Air Quality Index (IAQ)
- Forecasting future IAQ trends
- Automatically controlling air purification systems
- Providing remote monitoring through cloud connectivity

---

# 🏗️ System Architecture

The complete workflow consists of three major stages:

```
Environmental Sensors
        │
        ▼
ESP32 Data Acquisition
        │
        ▼
Real-Time Monitoring
        │
        ▼
Data Preprocessing
        │
        ▼
Feature Engineering
        │
        ├──────────────┐
        ▼              ▼
 IAQ Prediction   IAQ Forecasting
        │              │
        └──────┬───────┘
               ▼
      Intelligent Fan Control
               │
               ▼
       Blynk IoT Dashboard
```

---

# 🔧 Hardware Components

The prototype utilizes the following hardware:

- ESP32 Development Board
- MQ2 Gas Sensor
- MQ7 Carbon Monoxide Sensor
- MQ135 Air Quality Sensor
- DHT11 Temperature & Humidity Sensor
- 16×2 I2C LCD Display
- L298N Motor Driver
- DC Fan (Air Purifier)

---

# 💻 Software Stack

### Programming Languages

- Python
- C++
- Arduino

### Machine Learning

- Scikit-learn
- TensorFlow
- Keras

### Embedded Development

- Arduino IDE
- ESP32 Framework

### Data Analysis

- NumPy
- Pandas
- Matplotlib

### IoT

- Wi-Fi
- Blynk IoT Platform

---

# 🧠 Machine Learning Pipeline

The repository contains two independent machine learning modules.

## 1️⃣ IAQ Prediction

Predicts the **current Indoor Air Quality Index** using environmental sensor readings.

Features:

- Data Cleaning
- Feature Engineering
- Feature Scaling
- Model Training
- Performance Evaluation
- Real-time Prediction

---

## 2️⃣ IAQ Forecasting

Forecasts **future Indoor Air Quality values** using historical environmental observations and temporal deep learning techniques.

Features:

- Sliding Window Generation
- Sequence Processing
- Multi-step Forecasting
- Time-Series Learning
- Forecast Evaluation

---

# 📂 Repository Structure

```
AI-Based-Indoor-Air-Quality-Monitoring-System
│
├── docs/
├── hardware/
├── firmware/
├── dataset/
├── preprocessing/
├── models/
│   ├── prediction/
│   └── forecasting/
├── notebooks/
├── results/
```

---

# 📊 Key Features

✅ Real-time environmental monitoring

✅ Indoor Air Quality prediction

✅ Multi-step IAQ forecasting

✅ Automatic fan speed control

✅ Manual fan override via Blynk

✅ PWM motor control

✅ LCD-based local monitoring

✅ Cloud-based remote monitoring

✅ Automatic Wi-Fi reconnection

✅ Automatic Blynk reconnection

✅ Feature Engineering

✅ Time-Series Forecasting

---

# 📈 Experimental Results

The repository contains:

- Model Performance Metrics
- Actual vs Predicted Comparisons
- Forecast Plots
- Feature Importance Analysis
- Correlation Heatmaps
- Error Distribution Analysis
- Hardware Demonstration
- LCD Output
- Blynk Dashboard
- Serial Monitor Outputs

---

# 📖 Documentation

Comprehensive documentation is available for every major component of the project.

- Hardware Design
- ESP32 Firmware
- Sensor Integration
- Data Preprocessing
- Feature Engineering
- Prediction Pipeline
- Forecasting Pipeline
- Experimental Results

---

# 🚀 Future Improvements

Planned enhancements include:

- MQTT Integration
- Edge AI Inference on ESP32
- OTA Firmware Updates
- FreeRTOS-based Multitasking
- Cloud Database Integration
- Mobile Application
- Explainable AI (SHAP/LIME)
- Transformer-based Forecasting Models
- Online Learning and Continuous Model Updates
- Battery-powered Deployment
- Solar-powered Operation

---

# 📚 Research

This repository accompanies ongoing research in Intelligent Indoor Air Quality Monitoring.

### IAQ Prediction

**Status:** Accepted for publication in an IEEE Conference.

### IAQ Forecasting

**Status:** Research in Progress.

The forecasting implementation and experimental evaluation are available in this repository, while the associated research manuscript is currently under review / preparation.

---

# 🤝 Contributions

Contributions, suggestions, and discussions are welcome.

If you would like to improve this project, feel free to fork the repository and submit a pull request.

---

# 📄 License

This project is released under the **MIT License**.

See the `LICENSE` file for more information.

---

# 👨‍💻 Author

**Sumit Chatterjee**

B.Tech – Computer Science & Engineering (Artificial Intelligence & Machine Learning)

Embedded Systems • Machine Learning • IoT • Data Analytics
