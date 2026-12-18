import torch
import numpy as np
import networkx as nx
import pandas as pd

from environments.manhattan_graph_env import(
    ManhattanGraphEnv   
)

from collections import Counter

# --------------------------
# MODEL
# --------------------------

MODEL_PATH = (
    "results/"
    "dqn_v3_relative_state_manhattan.pt"
)

DEVICE = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"  
)

MAX_STEPS = 500

# --------------------------
# NETWORK
# --------------------------

class DQN(torch.nn.Module):

    def __init__(self):

        super().__init__()

        self.network = torch.nn.Sequential(

            torch.nn.Linear(6, 128),
            torch.nn.ReLU(),
            torch.nn.Linear(128, 128),
            torch.nn.ReLU(),
            torch.nn.Linear(128, 1)
        )

    def forward(self, x):
        
        return self.network(x)

# --------------------------
# FEATURES
# --------------------------

def encode_edge_state(

        env,
        current_node,
        goal_node,
        candidate_node
):

    current = env.graph.nodes[current_node]

    goal = env.graph.nodes[goal_node]

    candidate = env.graph.nodes[candidate_node]

    goal_dx = (
        goal["x"] - current["x"]
    )
    goal_dy = (
        goal["y"] - current["y"]
    )

    candidate_dx = (
        candidate["x"] - current["x"]
    )
    candidate_dy = (
        candidate["y"] - current["y"]
    )

    current_goal_distance = (
        abs(goal["x"] - current["x"])
        +
        abs(goal["y"] - current["y"])
    )

    candidate_goal_distance = (
        abs(goal["x"] - candidate["x"])
        +
        abs(goal["y"] - candidate["y"])
    )

    return np.array(
        [          
            goal_dx,
            goal_dy,
            candidate_dx,
            candidate_dy,
            current_goal_distance,
            candidate_goal_distance
        ], dtype=np.float32
    )

# --------------------------
# ACTION
# --------------------------

def choose_action(

        env,
        model,
        current_node,
        goal_node
):

    neighbors = env.get_actions()

    if not neighbors:

        return None

    best_neighbor = None

    best_q = -float("inf")

    with torch.no_grad():

        for neighbor in neighbors:

            state = encode_edge_state(

                env,
                current_node,
                goal_node,
                neighbor
            )

            tensor = torch.tensor(
                state,
                dtype=torch.float32
            ).unsqueeze(0).to(
                DEVICE
            )

            q_value = model(
                tensor
            ).item()

            if q_value > best_q:

                best_q = q_value
                best_neighbor = neighbor

    return best_neighbor

def detect_persistent_cycle(visited_nodes):
    """
    Detect a repeating cycle at the end of a trajectory.
    
    A cycle is considered persistent if its pattern
    repeats at least three complete times and 
    continues until the final recorded node.
    """

    n = len(visited_nodes)
    best_cycle = None

    # Include all cycle periods allowing three complete laps.
    for period in range(1, (n - 1) // 3 + 1):

        # Find the longest matching suffix for this period.
        j = n - 1

        while (
            j >= period
            and visited_nodes[j] == visited_nodes[j - period]
        ):
            j -= 1

        # Determine where the repeating pattern begins.
        start = max(0, j - period + 1)

        # Count complete cycle  repetitions.
        repetitions = (n - 1 - start) // period

        if repetitions < 3:
            continue

        candidate = {
            "cycle_entry_step": start,
            "persistent_cycle_length": period,
            "cycle_repetitions": repetitions
        }

        # Prefer the longest repeating suffix.
        # For equal coverage, prefer the shorter cycle.
        if (
            best_cycle is None
            or start < best_cycle["cycle_entry_step"]
            or (
                start == best_cycle["cycle_entry_step"]
                and period < best_cycle["persistent_cycle_length"]
            )
        ):
            best_cycle = candidate

    return best_cycle

def evaluate():

    env = ManhattanGraphEnv()

    model = DQN().to(DEVICE)

    model.load_state_dict(
        torch.load(
            MODEL_PATH,
            map_location=DEVICE,
            weights_only=True
        )
    )

    model.eval()

    episodes = 100
    episode_log = []

    for episode in range(episodes):

        env.random_start_goal_reset()

        start_node = env.current_node
        goal_node = env.goal_node

        success = start_node == goal_node
        steps = 0

        # Track the complete sequence of visited nodes.
        # Include the starting node as the first trajectory enty.

        visited_nodes = [start_node]

        # Optimaler Pfad vom Start zum Ziel
        try:
            optimal_distance = nx.shortest_path_length(
                env.graph,
                source=start_node,
                target=goal_node
            )
        except nx.NetworkXNoPath:
            optimal_distance = None

        for step in range(MAX_STEPS):

            if success:
                break

            action = choose_action(
                env,
                model,
                env.current_node,
                goal_node
            )

            if action is None:
                break

            _, _, done = env.step(action)

            steps += 1

            # Record the node reached after each environment step.
            visited_nodes.append(env.current_node)

            if done:
                success = True
                break

        # Count the number of distinct nodes visited during the episode
        unique_nodes = len(set(visited_nodes))

        # Count visits to previously encountered nodes
        revisited_steps = len(visited_nodes) - unique_nodes

        # Identify the most frequently visited node.
        node_counts = Counter(visited_nodes)

        most_visited_node, most_visited_count = (
            node_counts.most_common(1)[0]
        )

        # Count immediate backtracking patterns (A -> B -> A).
        backtracks = sum(
            visited_nodes[i] == visited_nodes[i - 2]
            for i in range(2, len(visited_nodes))
        )

        # Detect the first repeated node in the trajectory.
        first_visit = {}
        cycle_detected = False
        cycle_length = None

        for i, node in enumerate(visited_nodes):

            if node in first_visit:
                cycle_detected = True
                cycle_length = i - first_visit[node]
                break

            first_visit[node] = i

        # Detect persistent navigation cycles.
        persistent_cycle = detect_persistent_cycle(
            visited_nodes
        )

        if persistent_cycle is not None:

            cycle_entry_step = persistent_cycle[
                "cycle_entry_step"
            ]

            persistent_cycle_length = persistent_cycle[
                "persistent_cycle_length"
            ]

            cycle_repetitions = persistent_cycle[
                "cycle_repetitions"
            ]

        else:

            cycle_entry_step = None
            persistent_cycle_length = None
            cycle_repetitions = None

        final_node = env.current_node

        # Resdistanz nach der Episode
        try:
            graph_distance = nx.shortest_path_length(
                env.graph,
                source=final_node,
                target=goal_node
            )
        except nx.NetworkXNoPath:
            graph_distance = None

        # Effizienz nur für erfolgreiche Routen 
        route_efficiency = None

        if success and steps > 0:

            if optimal_distance is not None:
                route_efficiency = (
                    optimal_distance / steps
                )

        episode_log.append({
            "episode": episode + 1,
            "start_node": start_node,
            "goal_node": goal_node,
            "final_node": final_node,
            "success": success,
            "steps": steps,
            "graph_distance": graph_distance,
            "no_path": graph_distance is None,
            "optimal_path_length": optimal_distance,
            "route_efficiency": route_efficiency,
            "unique_nodes": unique_nodes,
            "revisited_steps": revisited_steps,
            "most_visited_node": most_visited_node,
            "most_visited_count": most_visited_count,
            "backtracks": backtracks,
            "cycle_detected": cycle_detected,
            "cycle_length": cycle_length,
            "cycle_entry_step": cycle_entry_step,
            "persistent_cycle_length": persistent_cycle_length,
            "cycle_repetitions": cycle_repetitions
        })

        print(
            f"Episode {episode + 1} | "
            f"Success: {success} | "
            f"Steps: {steps} | "
            f"Graph Distance: {graph_distance}"
        )

    df = pd.DataFrame(episode_log)

    df.to_csv(
        "results/dqn_v3_graph_diagnostics.csv",
        index=False
    )

    print("\n=== DQN v3 GRAPH DIAGNOSTICS ===")
    print(f"Success Rate: {df['success'].mean() * 100:.2f}%")
    print(f"No Path Episodes: {df['no_path'].sum()}")
    print(f"Average Graph Distance: {df['graph_distance'].mean():.2f}")

    # Route Efficiency auswerten
    valid_efficiencies = df[
        'route_efficiency'
    ].dropna()

    if not valid_efficiencies.empty:
        print(
            f"Average Route Efficiency: "
            f"{valid_efficiencies.mean():.3f}"
        )
    else:
        print("No valid route efficiency.")


    print("\nSaved DQN v3 diagnotics.")

if __name__ == "__main__":
    evaluate()


            

