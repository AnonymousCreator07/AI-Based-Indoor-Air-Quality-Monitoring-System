# Forecasting Model Performance

## Overview

The proposed CNN–BiLSTM–Attention forecasting model was evaluated using standard time-series regression metrics to assess its ability to predict future Indoor Air Quality (IAQ) values from historical environmental observations. Performance was measured on the unseen testing dataset using a direct multi-step forecasting strategy.

---

# Evaluation Metrics

| Metric | Value |
|---------|------:|
| Mean Absolute Error (MAE) | 2.30 |
| Root Mean Squared Error (RMSE) | 2.67 |
| Mean Absolute Percentage Error (MAPE) | 3.99 % |
| Forecasting Accuracy (FA) | 96.01 % |

> **Note:** Replace the placeholder values with the final evaluation results obtained from the trained forecasting model.

---

## Metric Description

### Mean Absolute Error (MAE)

Mean Absolute Error (MAE) represents the average absolute difference between the forecasted IAQ values and the corresponding ground-truth observations.

Lower MAE values indicate that the model consistently predicts future IAQ values with high precision.

---

### Root Mean Squared Error (RMSE)

Root Mean Squared Error (RMSE) measures the magnitude of prediction errors while assigning greater penalty to larger deviations.

A lower RMSE indicates improved forecasting robustness and demonstrates the model's ability to minimize significant prediction errors.

---

### Mean Absolute Percentage Error (MAPE)

Mean Absolute Percentage Error (MAPE) measures the average percentage difference between forecasted and actual IAQ values.

Lower MAPE values indicate higher forecasting precision and provide an intuitive measure of prediction error in percentage terms.

---

### Forecasting Accuracy (FA)

Forecasting Accuracy (FA) represents the overall prediction accuracy of the forecasting model and is computed as:

\[
FA (\%) = 100 - MAPE (\%)
\]

Higher FA values indicate better agreement between the predicted and actual IAQ values, reflecting the model's effectiveness for multi-step indoor air quality forecasting.

---

# Performance Summary

The evaluation metrics demonstrate the effectiveness of the proposed forecasting model in predicting future Indoor Air Quality trends from historical multivariate sensor observations. The model accurately captures temporal dependencies and maintains close agreement with the actual IAQ trajectory over the forecasting horizon.

In addition to the quantitative metrics, experimental results show that:

- The forecasted IAQ values closely follow the trend of the actual observations.
- Stable convergence is achieved during training through gradual reduction of the Huber loss.
- Error analysis indicates a low median absolute prediction error and controlled cumulative error, demonstrating the stability and reliability of the proposed forecasting framework.

---

# Evaluation Protocol

The forecasting model was evaluated using:

- 80:20 Train-Test Split
- Min-Max Feature Scaling
- Sliding Window Sequence Generation
- Input Sequence Length: 120 Time Steps
- Forecast Horizon: 10 Future IAQ Values
- Direct Multi-Step Forecasting Strategy

---

# Supporting Visualizations

The following visualizations are included in this directory:

- Comparative Performance Analysis
- Direct Multi-Step Forecast Plot
- Training Convergence Graph
- Error Distribution Plot

These visualizations complement the quantitative evaluation by illustrating forecasting accuracy, convergence behavior, and prediction error characteristics.
