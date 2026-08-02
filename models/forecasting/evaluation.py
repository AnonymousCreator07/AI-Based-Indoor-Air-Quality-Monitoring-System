# =====================================================
# METRICS
# =====================================================

rmse = np.sqrt(
    mean_squared_error(
        actual_10,
        pred_10
    )
)

mae = mean_absolute_error(
    actual_10,
    pred_10
)

mape = np.mean(
    np.abs(
        (actual_10 - pred_10)
        /
        (actual_10 + 1e-8)
    )
) * 100

accuracy = 100 - mape

# =====================================================
# RESULTS
# =====================================================

print("\n====================")
print("DIRECT 10 STEP FORECAST")
print("====================")

print("RMSE :", rmse)
print("MAE  :", mae)
print("MAPE :", mape)
print("Accuracy :", accuracy)

# =====================================================
# RESULTS TABLE
# =====================================================

results = pd.DataFrame({

    "Actual_IAQ":
        actual_10,

    "Predicted_IAQ":
        pred_10

})

print("\nForecast Comparison")
print(results)

import matplotlib.pyplot as plt

# Set global font
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.size"] = 20
plt.rcParams["font.weight"] = "bold"
plt.rcParams["axes.labelweight"] = "bold"
plt.rcParams["axes.titleweight"] = "bold"

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(
    actual_10,
    marker="o",
    linewidth=4,
    markersize=10,
    label="Actual IAQ"
)

ax.plot(
    pred_10,
    marker="s",
    linewidth=4,
    markersize=10,
    label="Forecasted IAQ"
)

ax.set_xlabel(
    "Forecast Step",
    fontsize=20
)

ax.set_ylabel(
    "IAQ",
    fontsize=20
)

# Remove top and right axes
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Increase thickness of remaining axes
ax.spines["left"].set_linewidth(4)
ax.spines["bottom"].set_linewidth(4)

# Increase tick label size
ax.tick_params(
    axis="both",
    labelsize=20,
    width=2
)

# Remove grid
ax.grid(False)

ax.legend(
    fontsize=20,
    frameon=False
)

plt.tight_layout()
plt.show()
