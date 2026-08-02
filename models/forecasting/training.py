# =====================================================
# PARAMETERS
# =====================================================

SEQ_LEN = 120
HORIZON = 10
BATCH_SIZE = 64
EPOCHS = 200

# =====================================================
# TRAINING
# =====================================================

for epoch in range(EPOCHS):

    model.train()

    total_loss = 0

    for xb, yb in train_loader:

        xb = xb.to(device)
        yb = yb.to(device)

        optimizer.zero_grad()

        pred, _ = model(xb)

        loss = criterion(
            pred,
            yb
        )

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

    avg_loss = (
        total_loss /
        len(train_loader)
    )

    scheduler.step(
        avg_loss
    )

    if epoch % 10 == 0:

        print(
            f"Epoch {epoch} | "
            f"Loss = {avg_loss:.6f}"
        )
