# Compute regression metrics
r2 = r2_score(y_data, predictions)
mae = mean_absolute_error(y_data, predictions)
mse = mean_squared_error(y_data, predictions)

print(f"\nModel Evaluation (DBSCAN-Dependent Density Regression):")
print(f"R² Score: {r2:.4f}")
print(f"MAE: {mae:.4f}")
print(f"MSE: {mse:.4f}")
