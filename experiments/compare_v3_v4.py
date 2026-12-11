from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).parent.parent


v3 = pd.read_csv(
    PROJECT_ROOT /
     "results" /
     "dqn_v3_relative_state_episode_log.csv"
)

v4 = pd.read_csv(
    PROJECT_ROOT /
    "results" /
    "dqn_v4_relative_state_episode_log.csv"
)

print("=" * 60)
print("OVERVIEW")
print("=" * 60)

summary = pd.DataFrame(
    {
        "v3": [
            v3["success"].mean() * 100,
            v3["steps"].mean(),
            v3["steps"].median(),
            v3["distance_to_goal"].mean()
        ],
        "v4": [
            v4["success"].mean() * 100,
            v4["steps"].mean(),
            v4["steps"].median(),
            v4["distance_to_goal"].mean()
        ]
    },
    index= [
        "Success Rate (%)",
        "Mean Steps",
        "Median Steps",
        "Mean Distance"
    ]
)

print(summary)

print()
print("=" * 60)
print("SUCCESSFUL EPISODES ONLY")
print("=" * 60)

v3_success = v3[v3["success"] == True]
v4_success = v4[v4["success"] == True]

print(
    pd.DataFrame(
        {
            "v3": [
                v3_success["steps"].mean(),
                v3_success["steps"].median(),
                v3_success["steps"].min(),
                v3_success["steps"].max()
            ],
            "v4": [
                v4_success["steps"].mean(),
                v4_success["steps"].median(),
                v4_success["steps"].min(),
                v4_success["steps"].max()
            ]
        },
        index=[
            "Mean Steps",
            "Median Steps",
            "Min Steps",
            "Max Steps"
        ]
    )
)

print()
print("=" * 60)
print("FAILED EPISODES ONLY")
print("=" * 60)

v3_fail = v3[v3["success"] == False]
v4_fail = v4[v4["success"] == False]

print(
    pd.DataFrame(
        {
            "v3": [
                v3_fail["distance_to_goal"].mean(),
                v3_fail["distance_to_goal"].median(),
                v3_fail["distance_to_goal"].min(),
                v3_fail["distance_to_goal"].max(),
            ],
            "v4": [
                v4_fail["distance_to_goal"].mean(),
                v4_fail["distance_to_goal"].median(),
                v4_fail["distance_to_goal"].min(),
                v4_fail["distance_to_goal"].max(),
            ]
        },
        index= [
            "Mean Distance",
            "Median Distance",
            "Min Distance",
            "Max Distance"
        ]
    )
)
