!pip install pandas numpy matplotlib scikit-learn
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from google.colab import files
uploaded = files.upload()

df = pd.read_csv(list(uploaded.keys())[0])

print("Original size:", len(df))
df.head()
# Convert timestamp
df['Timestamp'] = pd.to_datetime(df['Timestamp'], format='%d-%m-%Y %H:%M')

print(len(df))
# Sort
df = df.sort_values('Timestamp')

# Remove exact duplicates
df = df.drop_duplicates()

# Remove consecutive duplicates (critical)
df = df.loc[(df.shift() != df).any(axis=1)]

df = df.reset_index(drop=True)

print("After cleaning:", len(df))
time_col = 'Elapsed_Time_sec'
timestamp_col = 'Timestamp'
categorical_cols = ['Room']

sensor_cols = ['Temp', 'Hum', 'MQ2', 'MQ7', 'MQ135']

# Keep only sensors for modeling
data = df[sensor_cols].copy()
data = data.interpolate().bfill().ffill()

# Keep others separately
time_data = df[time_col].values
timestamp_data = df[timestamp_col]
room_data = df['Room'].values
window = 20

trend = data.rolling(window=window, center=True).mean()
trend = trend.bfill().ffill()

residual = data - trend
spike_mask = (residual > (residual.mean() + 2 * residual.std()))
spike_data = residual[spike_mask.any(axis=1)]

print("Spike samples:", len(spike_data))
def create_windows(df, window_size=50):
    windows = []
    for i in range(len(df) - window_size):
        windows.append(df.iloc[i:i+window_size].values)
    return np.array(windows)

window_size = 50
res_windows = create_windows(residual, window_size)

print("Normal windows:", res_windows.shape)
change = (data.diff().abs() > data.std()).any(axis=1)
event_indices = np.where(change)[0]

def sample_event_windows(df, window_size=50, n_samples=300):
    windows = []
    for _ in range(n_samples):
        idx = np.random.choice(event_indices)
        start = max(0, idx - window_size//2)
        end = start + window_size
        if end < len(df):
            windows.append(df.iloc[start:end].values)
    return np.array(windows)

event_windows = sample_event_windows(residual, 50, 500)

# Combine
res_windows = np.concatenate([res_windows, event_windows], axis=0)

print("Total windows after event boost:", res_windows.shape)
def generate_synthetic_residuals(windows, target_samples=15000):
    synthetic = []

    while len(synthetic) < target_samples:
        idx = np.random.randint(0, len(windows))
        w = windows[idx].copy()

        noise = np.random.normal(0, 1, w.shape)

        std_local = np.std(w, axis=0)
        std_local[std_local == 0] = 1e-6

        # Sensor-specific variance scaling
        for i, col in enumerate(sensor_cols):
            if 'MQ' in col:
                factor = 0.8   # more spikes
            else:
                factor = 0.3   # smoother sensors

            w[:, i] += factor * std_local[i] * noise[:, i]

        synthetic.append(w)

    synthetic = np.vstack(synthetic)
    return synthetic[:target_samples]

synthetic_residual = generate_synthetic_residuals(res_windows, 15000)
def inject_spikes(data, spike_data, prob=0.05):
    data = data.copy()

    for i in range(len(data)):
        if np.random.rand() < prob and len(spike_data) > 0:
            spike = spike_data.sample(1).values[0]
            data[i] += spike

    return data

synthetic_residual = inject_spikes(synthetic_residual, spike_data, prob=0.03)
# Extend trend
trend_extended = np.tile(trend.values, (int(15000/len(trend))+1, 1))[:15000]

synthetic_sensor = trend_extended + synthetic_residual

synthetic_df = pd.DataFrame(synthetic_sensor, columns=sensor_cols)

# Room reconstruction (FIXED)
room_extended = np.tile(room_data, int(15000/len(room_data))+1)[:15000]
synthetic_df['Room'] = room_extended
def calculate_air_quality(row):
    """
    Calibrated Indoor Air Quality Index (IAQ)
    """

    # Weights
    weight_mq2 = 0.20
    weight_mq7 = 0.50
    weight_mq135 = 0.35
    weight_temp = 0.10
    weight_humidity = 0.10

    total_weight = (weight_mq2 + weight_mq7 + weight_mq135 +
                    weight_temp + weight_humidity)

    # Max values
    max_mq2 = 30
    max_mq7 = 90
    max_mq135 = 200
    max_temp = 50
    max_humidity = 100

    # Normalization
    normalized_mq2 = (row['MQ2'] / max_mq2) * 100
    normalized_mq7 = (row['MQ7'] / max_mq7) * 100
    normalized_mq135 = (row['MQ135'] / max_mq135) * 100
    normalized_temp = (row['Temp'] / max_temp) * 100
    normalized_humidity = (row['Hum'] / max_humidity) * 100

    # IAQ calculation
    air_quality_index = (
        normalized_mq2 * weight_mq2 +
        normalized_mq7 * weight_mq7 +
        normalized_mq135 * weight_mq135 +
        normalized_temp * weight_temp +
        normalized_humidity * weight_humidity
    ) / total_weight

    return air_quality_index
