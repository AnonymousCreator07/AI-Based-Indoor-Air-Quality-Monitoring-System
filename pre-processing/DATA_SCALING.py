# =====================================
# Feature Scaling
# =====================================

from sklearn.preprocessing import MinMaxScaler

feature_scaler = MinMaxScaler()
target_scaler = MinMaxScaler()

X_scaled = feature_scaler.fit_transform(X_data)
y_scaled = target_scaler.fit_transform(y_data)
