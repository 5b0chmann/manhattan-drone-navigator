from pathlib import Path

import torch
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_ROOT /
    "results/"
    "dqn_v4_relative_state_manhattan.pt"
)

print(MODEL_PATH)

checkpoint = torch.load(
    MODEL_PATH,
    map_location="cpu"
)

print("=" * 60)
print("STATE DICT KEYS")
print("=" * 60)

for key, value in checkpoint.items():

    print(
        f"{key:25}",
        value.shape
    )

for key, value in checkpoint.items():

    print(
        f"{key:25}"
        f" mean={value.mean():.5f}"
        f"std={value.std():.5f}"
    )

print()

total_parameters = sum(
    tensor.numel()
    for tensor in checkpoint.values()
)

print("=" * 60)
print(f"TOTAL PARAMETERS: {total_parameters:,}")
print("=" * 60)


df = pd.read_csv(
    PROJECT_ROOT / "results/dqn_v3_relative_state_learning_curve.csv"
)

print(df.head())
print(df.tail())

plt.plot(
    df["episode"],
    df["success_rate"]
)

plt.xlabel("Episode")
plt.ylabel("Success Rate (%)")
plt.title("DQN v3 Learning Curve")

plt.grid(True)

plt.show()
