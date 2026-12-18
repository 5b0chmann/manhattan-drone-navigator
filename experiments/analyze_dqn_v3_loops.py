import pandas as pd

# Load the DQN v3 graph diagnostics.
df = pd.read_csv(
    "results/dqn_v3_graph_diagnostics.csv"
)

# Selected failed episodes that reached the step limit.
failures = df[
    (df['success'] == False) 
    & (df["steps"] == 500)
]

# Display navigation loop metrics.
columns = [
    "episode",
    "graph_distance",
    "unique_nodes",
    "revisited_steps",
    "most_visited_node",
    "most_visited_count",
    "backtracks",
    "cycle_detected",
    "cycle_length",
    "cycle_entry_step",
    "persistent_cycle_length",
    "cycle_repetitions"
]

print(
    failures[columns]
    .head(15)
    .to_string(index=False)
)

# --------------------------------------------
# DQN V3 FAILURE AND CYCLE SUMMARY
# --------------------------------------------

# Select all failed episodes.
all_failures = df[
    df['success'] == False
].copy()

# Identify failures with persistent cycles.
persistent_failures = all_failures[
    all_failures['persistent_cycle_length'].notna()
]

# Separate failures by termination condition.
step_limit_failures = all_failures[
    all_failures["steps"] == 500
]

no_path_failures = all_failures[
    all_failures["no_path"] == True
]

print("\n=== DQN V3 FAILURE SUMMARY ===")

print(f"Total Episodes: {len(df)}")
print(f"Failed Episodes: {len(all_failures)}")

print(
    f"Step Limit Failures: "
    f"{len(step_limit_failures)}"
)

print(
    f"No Path Failures: "
    f"{len(no_path_failures)}"  
)

print(
    f"Persistent Cycle Failures: "
    f"{len(persistent_failures)}"
)

# Calculate the percentage of failures with persistent cycles.
if not all_failures.empty:

    persistent_rate = (
        len(persistent_failures)
        / len(all_failures)
        * 100
    )

    print(
        f"Persistent Cycle Failure Rate: "
        f"{persistent_rate:.2f}%"
    )

# --------------------------------------------
# PERSISTENT CYCLE LENGTH DISTRIBUTION
# --------------------------------------------

print("\n=== CYCLE LENGTH DISTRIBUTION ===")

print(
    persistent_failures[
        'persistent_cycle_length'
        ].value_counts().sort_index()
)

# --------------------------------------------
# PERSISTENT CYCLE STATISTICS
# --------------------------------------------

print("\n=== PERSISTENT CYCLE STATISTICS ===")

if not persistent_failures.empty:

    print(
        f"Average Cycle Entry Step: "
        f"{persistent_failures['cycle_entry_step'].mean():.2f}"
    )

    print(
        f"Average Cycle Length: "
        f"{persistent_failures['persistent_cycle_length'].mean():.2f}"
    )

    print(
        f"Average Cycle Repetitions: "
        f"{persistent_failures['cycle_repetitions'].mean():.2f}"
    )

    print(
        f"Median Cycle Repetitions: "
        f"{persistent_failures['cycle_repetitions'].median():.2f}"
    )

else:
    print("No persistent detected.")

# --------------------------------------------
# CYCLE AND NO-PATH OVERLAP
# --------------------------------------------

print("\n=== FAILURE CATEGORIES OVERLAP ===")

print(
    pd.crosstab(
        all_failures["no_path"],
        all_failures["persistent_cycle_length"].notna(),
        rownames=["No Path"],
        colnames=["Persistent Cycle"]
    )
)
