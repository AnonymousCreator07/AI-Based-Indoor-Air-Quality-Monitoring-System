# =====================================================
# DIRECT 10 STEP FORECAST
# =====================================================

model.eval()

history = train_scaled[-SEQ_LEN:]

history = history.reshape(
    1,
    SEQ_LEN,
    len(features)
)

history_tensor = torch.tensor(
    history,
    dtype=torch.float32
).to(device)

with torch.no_grad():

    pred_scaled, attention_weights = model(
        history_tensor
    )

    pred_scaled = (
        pred_scaled
        .cpu()
        .numpy()
    )

    attention_weights = (
        attention_weights
        .cpu()
        .numpy()
        .squeeze()
    )

# =====================================================
# INVERSE SCALE
# =====================================================

iaq_min = scaler.data_min_[iaq_idx]
iaq_max = scaler.data_max_[iaq_idx]

pred_10 = (
    pred_scaled.flatten()
    *
    (iaq_max - iaq_min)
    +
    iaq_min
)

actual_10 = test_data[
    0:HORIZON,
    iaq_idx
]
