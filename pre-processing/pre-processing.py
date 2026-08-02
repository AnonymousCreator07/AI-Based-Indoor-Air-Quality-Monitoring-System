# =====================================
# Remove Missing Values
# =====================================

import pandas as pd

df = df.dropna()

# Replace missing values with the mean of each numeric column

df.fillna(df.mean(numeric_only=True), inplace=True)
