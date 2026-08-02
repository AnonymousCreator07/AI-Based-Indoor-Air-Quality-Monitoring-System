# IAQ Prediction Model

## Overview

This module is responsible for predicting the **current Indoor Air Quality (IAQ) Index** from real-time environmental sensor measurements collected using the ESP32-based IoT monitoring system.

The prediction model enables immediate assessment of indoor air quality without requiring manual interpretation of multiple environmental parameters.

---

## Objective

Estimate the current IAQ value using environmental sensor readings and engineered features.

---

## Input Features

The prediction model uses the following environmental parameters:

- Temperature (°C)
- Relative Humidity (%)
- MQ2 Gas Sensor
- MQ7 Carbon Monoxide Sensor
- MQ135 Air Quality Sensor

---

## Output

- Predicted Indoor Air Quality (IAQ) Index

---

## Machine Learning Workflow

```
Sensor Data
      │
      ▼
Preprocessing
      │
      ▼
Model Training
      │
      ▼
Prediction
      │
      ▼
Evaluation
```

---

## Files

| File | Description |
|------|-------------|
| train.py | Model training script |
| predict.py | Real-time prediction |
| evaluate.py | Model evaluation |

---

## Data Preprocessing

- Missing value handling
- Feature scaling
- Data normalization
- Train-Test splitting

---

## Model Evaluation

Evaluation metrics include:

- Mean Absolute Error (MAE)
- Mean Square Error (MSE)
- R² Score

---

## Applications

- Smart Homes
- Offices
- Hospitals
- Educational Institutions
- Public Buildings
- Industrial Indoor Environments

---

## Future Improvements

- Ensemble learning
- Explainable AI (SHAP/LIME)
- Edge optimization
- Automatic model retraining
- Lightweight deployment for microcontrollers

---

## Status

✅ Completed

The IAQ prediction module forms the core of the published Indoor Air Quality Monitoring System.
