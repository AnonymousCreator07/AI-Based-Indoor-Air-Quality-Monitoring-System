# Model Performance Metrics

## Overview

The IAQ prediction model was evaluated on the test dataset using standard regression evaluation metrics. These metrics assess the model's prediction accuracy, average error, and overall goodness of fit.

---

## Evaluation Metrics

| Metric | Value |
|---------|------:|
| Mean Absolute Error (MAE) | 0.4276 |
| Mean Squared Error (MSE) | 0.4983 |
| Coefficient of Determination (R² Score) | 0.9976 |

> **Note:** Replace the placeholder values with the final evaluation results obtained from your trained model.

---

## Metric Description

### Mean Absolute Error (MAE)

Mean Absolute Error (MAE) represents the average absolute difference between the predicted and actual Indoor Air Quality (IAQ) values.

Lower MAE values indicate higher prediction accuracy and demonstrate that the model consistently produces predictions close to the true IAQ values.

---

### Mean Squared Error (MSE)

Mean Squared Error (MSE) measures the average of the squared differences between predicted and actual IAQ values.

Since larger errors are squared, MSE penalizes significant prediction errors more heavily, making it useful for evaluating overall model performance.

Lower MSE values indicate better predictive capability.

---

### Coefficient of Determination (R² Score)

The Coefficient of Determination (R² Score) measures how well the prediction model explains the variability present in the IAQ dataset.

An R² value closer to **1.0** indicates that the model successfully captures the relationship between environmental sensor readings and the Indoor Air Quality Index, resulting in strong predictive performance.

---

## Summary

The combined evaluation metrics demonstrate the effectiveness of the proposed IAQ prediction model in accurately estimating indoor air quality from real-time environmental sensor measurements. Together, these metrics provide a comprehensive assessment of prediction accuracy and model reliability.
