# =====================================================
# PARAMETERS
# =====================================================

SEQ_LEN = 120
HORIZON = 10
BATCH_SIZE = 64
EPOCHS = 200

# =====================================================
# CREATE SEQUENCES
# =====================================================

def create_sequences(data):

    X = []
    y = []

    for i in range(
        len(data) - SEQ_LEN - HORIZON + 1
    ):

        X.append(
            data[i:i+SEQ_LEN]
        )

        y.append(

            data[
                i+SEQ_LEN:
                i+SEQ_LEN+HORIZON,
                iaq_idx
            ]

        )

    return (
        np.array(X),
        np.array(y)
    )

X_train, y_train = create_sequences(
    train_scaled
)

print("X Train Shape:", X_train.shape)
print("y Train Shape:", y_train.shape)

# =====================================================
# TENSORS
# =====================================================

X_train = torch.tensor(
    X_train,
    dtype=torch.float32
)

y_train = torch.tensor(
    y_train,
    dtype=torch.float32
)

# =====================================================
# DATALOADER
# =====================================================

train_loader = DataLoader(
    TensorDataset(
        X_train,
        y_train
    ),
    batch_size=BATCH_SIZE,
    shuffle=True
)

# =====================================================
# ATTENTION
# =====================================================

class Attention(nn.Module):

    def __init__(self, hidden_dim):

        super().__init__()

        self.attn = nn.Linear(
            hidden_dim,
            1
        )

    def forward(self, x):

        weights = torch.softmax(
            self.attn(x),
            dim=1
        )

        context = torch.sum(
            weights * x,
            dim=1
        )

        return context, weights

# =====================================================
# MODEL
# =====================================================

class IAQForecaster(nn.Module):

    def __init__(self):

        super().__init__()

        self.cnn = nn.Sequential(

            nn.Conv1d(
                len(features),
                64,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.Conv1d(
                64,
                128,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.BatchNorm1d(
                128
            )
        )

        self.bilstm = nn.LSTM(
            input_size=128,
            hidden_size=128,
            num_layers=2,
            dropout=0.3,
            batch_first=True,
            bidirectional=True
        )

        self.dropout = nn.Dropout(
            0.3
        )

        self.attention = Attention(
            256
        )

        self.fc = nn.Linear(
            256,
            HORIZON
        )

    def forward(self, x):

        x = x.permute(
            0,
            2,
            1
        )

        x = self.cnn(x)

        x = x.permute(
            0,
            2,
            1
        )

        x, _ = self.bilstm(x)

        x = self.dropout(x)

        context, attention_weights = self.attention(x)

        out = self.fc(context)

        return out, attention_weights

# =====================================================
# INITIALIZE MODEL
# =====================================================

model = IAQForecaster().to(device)

criterion = nn.HuberLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.0005
)

scheduler = (
    torch.optim.lr_scheduler
    .ReduceLROnPlateau(
        optimizer,
        mode="min",
        factor=0.5,
        patience=10
    )
)
