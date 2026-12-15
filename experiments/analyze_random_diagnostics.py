from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "results" / "random_agent_graph_diagnostics.csv"


def header(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def print_top(df, column, n, label=None):
    print(f"\nTop {n} {label or column}:")
    counts = df[column].value_counts().head(n)
    print(counts.rename_axis(column).reset_index(name="count").to_string(index=False))


def analyze():
    df = pd.read_csv(CSV_PATH)

    success = df["success"].astype(str).str.lower() == "true"
    no_path = df["no_path"].astype(str).str.lower() == "true"

    header("OVERVIEW")
    print(f"File: {CSV_PATH}")
    print(f"Number of episodes:            {len(df)}")
    print(f"Number of successful episodes: {int(success.sum())}")
    print(f"Number of no-path episodes:    {int(no_path.sum())}")

    header("GRAPH DISTANCE STATISTICS")
    distances = pd.to_numeric(df["graph_distance"], errors="coerce").dropna()
    if distances.empty:
        print("No valid graph_distance values.")
    else:
        print(f"Count: {int(distances.count())}")
        print(f"Mean:  {distances.mean():.2f}")
        print(f"Std:   {distances.std():.2f}")
        print(f"Min:   {distances.min():.2f}")
        print(f"Max:   {distances.max():.2f}")
        print(f"25%:   {distances.quantile(0.25):.2f}")
        print(f"50%:   {distances.quantile(0.50):.2f}")
        print(f"75%:   {distances.quantile(0.75):.2f}")

    header("SUCCESSFUL EPISODES")
    if success.any():
        print(df[success].to_string(index=False))
    else:
        print("No successful episodes.")

    header("MOST COMMON NODES (ALL EPISODES)")
    for column in ("final_node", "goal_node", "start_node"):
        print_top(df, column, 20)

    header("NO-PATH CASES")
    no_path_df = df[no_path]
    print(f"Count: {len(no_path_df)}")
    if not no_path_df.empty:
        print("\nSample rows:")
        sample = no_path_df[["episode", "start_node", "goal_node", "final_node"]].head(20)
        print(sample.to_string(index=False))

    header("MOST COMMON NODES (NO-PATH CASES)")
    if no_path_df.empty:
        print("No no-path cases.")
    else:
        print_top(no_path_df, "final_node", 10, "final_node (no-path)")
        print_top(no_path_df, "goal_node", 10, "goal_node (no-path)")
        print_top(no_path_df, "start_node", 10, "start_node (no-path)")


if __name__ == "__main__":
    analyze()
