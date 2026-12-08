import pandas as pd

df = pd.read_csv(
    "results/dqn_v2_episode_log.csv"
)

print(df.head())

print(df.columns)

print(
    df["distance_to_goal"].describe()
)

#print(
#    df.nlargest(
#        20,
#        "distance_to_goal"
#    )
#)

#print(
#    df.nlargest(
#        20,
#        "distance_to_goal"
#    )
#)

df["steps"].describe()

df["steps"].value_counts().head(20)

success_df = df[
    df["success"] == True
]

print(success_df.head())

print(len(success_df))


fail_df = df[
    df["success"] == False
]

print(
    fail_df["distance_to_goal"].describe()
)

print(
    df["steps"].describe()
)

print(
    df["steps"].value_counts().head(20)
)

success_df = df[
    df["success"] == True
]

print(success_df["steps"].describe())

fail_df = df[
    df["success"] == False
]

print(
    fail_df["steps"].value_counts().head(20)
)

success_df = df[
    df["success"] == True
]

fail_df = df[
    df["success"] == False
]

print(
    success_df["distance_to_goal"].describe()
)

print(
    fail_df["distance_to_goal"].describe()
)