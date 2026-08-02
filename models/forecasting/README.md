# IAQ Forecasting Model

## Overview

This module predicts **future Indoor Air Quality (IAQ) values** using historical environmental observations and temporal machine learning models.

Unlike the prediction model, which estimates the current IAQ, this forecasting module provides early warning by estimating future indoor air quality trends.

---

## Objective

Forecast future IAQ values using historical sensor observations to enable proactive indoor air quality management.

---

## Forecast Horizon

Current implementation supports multi-step forecasting of future IAQ values.

Example:

Current Time
```
t
```

Forecast

```
t+1

t+2

...

t+n
```

---

## Input Features

Historical observations including:

- Temperature
- Relative Humidity
- MQ2
- MQ7
- MQ135
- Previous IAQ values
- Engineered temporal features

---

## Output

Future Indoor Air Quality (IAQ) values for the selected forecasting horizon.

---

## Forecasting Pipeline

```
Historical Sensor Data
          │
          ▼
Window Generation
          │
          ▼
Feature Engineering
          │
          ▼
Forecasting Model
          │
          ▼
Future IAQ Prediction
```

---

## Files

| File | Description |
|------|-------------|
| train.py | Model training |
| forecast.py | Multi-step forecasting |
| evaluate.py | Performance evaluation |

---

## Evaluation Metrics

The forecasting model is evaluated using:

- RMSE
- MAE
- MAPE
- SMAPE

---

## Applications

- Indoor pollution early warning
- Smart ventilation systems
- HVAC optimization
- Predictive building management
- Preventive air quality monitoring

---

## Future Improvements

- Transformer-based forecasting
- Probabilistic forecasting
- Uncertainty estimation
- Adaptive online learning
- Edge deployment
- Real-time streaming inference

---

## Research Status

🚧 Research in Progress

This forecasting module represents the ongoing extension of the Indoor Air Quality Monitoring System.

The implementation and experimental evaluation are available in this repository; however, the associated research manuscript has **not yet been published or accepted** in any conference or journal.
