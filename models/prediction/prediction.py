# =====================================================
# 5. Predict for all points and evaluate
# =====================================================
predictions = []
for i in range(len(X_scaled)):
    query_point = X_scaled[i]
    pred = density_regression_predict_clustered(query_point, X_scaled, y_data, clusters, eps=0.5, sigma=0.5)
    predictions.append(pred)

predictions = np.array(predictions)

# Add predictions to the dataframe
df['Predicted_IAQ'] = predictions
display(df.head())
