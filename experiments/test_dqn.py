import torch
import numpy as np

from environments.manhattan_graph_env import(
    ManhattanGraphEnv   
)

# --------------------------
# MODEL
# --------------------------

MODEL_PATH = (
    "q-tables/"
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

# --------------------------
# TEST
# --------------------------

def test():

    env = ManhattanGraphEnv()

    model = DQN().to(
        DEVICE
    )

    model.load_state_dict(
        torch.load(
            MODEL_PATH,
            map_location=DEVICE
        )
    )

    model.eval()

    successes = 0

    steps_total = []

    episodes = 100

    for episode in range(episodes):

        env.random_start_goal_reset()

        done = False

        for step in range(MAX_STEPS):

            action = choose_action(

                env,

                model,

                env.current_node,

                env.goal_node

            )

            if action is None:

                break

            _, _, done = env.step(
                action
            )

            if done:

                successes += 1

                steps_total.append(step + 1)

                break
    
    print(
        f"Test Success Rate: "
        f"{successes / episodes * 100:.2f}%"
    )

    if len(steps_total) > 0:

        print(
            f"Average Steps: "
            f"{np.mean(steps_total):.2f}"
        )

        print(
            f"Median Steps: "
            f"{np.median(steps_total):.2f}"
        )

        print(
            f"Min Steps: "
            f"{np.min(steps_total)}"
        )

        print(
            f"Max Steps "
            f"{np.max(steps_total)}"
        )           

if __name__ == "__main__":

    test()