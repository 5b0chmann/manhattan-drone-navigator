import random
from collections import deque

import numpy as np
import pandas as pd

import torch
import torch.nn as nn
import torch.optim as optim

from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

#--------------------------------
# PATHS
#--------------------------------

RUN_NAME = "dqn_v3_relative_state"

MODEL_PATH = ("/content/drive/MyDrive/"
    "Colab Notebooks/"
    "Manhattan-Drone-Navigator/"
    "q-tables/"
    f"{RUN_NAME}_manhattan.pt")

CSV_PATH = ("/content/drive/MyDrive/"
    "Colab Notebooks/"
    "Manhattan-Drone-Navigator/"
    "results/"
    f"{RUN_NAME}_learning_curve.csv"
)

EPISODE_LOG_PATH = (
    "/content/drive/MyDrive/"
    "Colab Notebooks/"
    "Manhattan-Drone-Navigator/"
    "results/"
    f"{RUN_NAME}_episode_log.csv"    
)

#--------------------------------
# HYPERPARAMETERS
#--------------------------------

EPISODES = 1000

MAX_STEPS = 500

GAMMA = 0.99

LEARNING_RATE = 0.001

BATCH_SIZE = 64

MEMORY_SIZE = 100000

EPSILON_START = 1.0

EPSILON_END = 0.05

EPSILON_DECAY = 0.995

TARGET_UPDATE = 1000

DEVICE = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

#--------------------------------
# NETWORK
#--------------------------------

class DQN(nn.Module):

    def __init__(self):

        super().__init__()

        self.network = nn.Sequential(

            nn.Linear(6, 128),

            nn.ReLU(),

            nn.Linear(128, 128),

            nn.ReLU(),

            nn.Linear(128, 1)
        )

    def forward(
            self,
            x
    ):

        return self.network(x)

#--------------------------------
# REPLAY BUFFER
#--------------------------------

class ReplayBuffer:

    def __init__(
            self,
            capacity
    ):

        self.buffer = deque(
            maxlen=capacity
        )

    def push(
            self,
            state,
            reward,
            next_value,
            done
    ):

        self.buffer.append(

            (
                state,
                reward,
                next_value,
                done
            )
        )

    def sample(
            self,
            batch_size
    ):

        batch = random.sample(
            self.buffer,
            batch_size
        )

        return zip(*batch)

    def __len__(self):

        return len(
            self.buffer
        )

#--------------------------------
# FEATURE ENCODING
#--------------------------------

def encode_edge_state(

        env,

        current_node,

        goal_node,

        candidate_node
):

    current = env.graph.nodes[
        current_node
    ]

    goal = env.graph.nodes[
        goal_node
    ]

    candidate = env.graph.nodes[
        candidate_node
    ]

    goal_dx = goal["x"] - current["x"]
    goal_dy = goal["y"] - current["y"]

    candidate_dx = (
        candidate["x"] - current["x"]
                
    )
    candidate_dy = (
        candidate["y"] - current["y"]
    )


    current_goal_distance = (
        abs(goal_dx)
        +
        abs(goal_dy)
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
        ],

        dtype=np.float32

    )

#--------------------------------
# ACTION SELECTION
#--------------------------------

def choose_action(

        env,

        model,

        current_node,

        goal_node,

        epsilon

):

    neighbors = env.get_actions()

    if not neighbors:

        return None

    if random.random() < epsilon:

        return random.choice(
            neighbors
        )

    best_neighbor = None

    best_q = -float("inf")

    model.eval()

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

#--------------------------------
# TRAIN STEP
#--------------------------------

def optimize(

        model,

        target_model,

        memory,

        optimizer

):

    model.train()

    if len(memory) < BATCH_SIZE:

        return

    states, rewards, next_values, dones = (
        
        memory.sample(
            BATCH_SIZE
        )
    )

    states = torch.tensor(

        np.array(

            list(states)
        ),

        dtype=torch.float32
    ).to(
        DEVICE
    )

    rewards = torch.tensor(

        list(rewards),

        dtype=torch.float32

    ).unsqueeze(1).to(
        DEVICE
    )

    next_values = torch.tensor(

        list(next_values),

        dtype=torch.float32

    ).unsqueeze(1).to(
        DEVICE
    )

    dones = torch.tensor(

        list(dones),

        dtype=torch.float32

    ).unsqueeze(1).to(
        DEVICE
    )

    predictions = model(
        states
    )

    targets = (

        rewards

        +

        (1 - dones)

        * GAMMA

        * next_values

    )

    loss = nn.MSELoss()(
        predictions,
        targets
    )

    optimizer.zero_grad()

    loss.backward()

    optimizer.step()

#--------------------------------
# TRAINING
#--------------------------------

def train():

    env = ManhattanGraphEnv()

    model = DQN().to(
        DEVICE
    
    )
    target_model = DQN().to(
        DEVICE
    )

    target_model.load_state_dict(
        model.state_dict()
    )

    optimizer = optim.Adam(
        
        model.parameters(),
         
        lr=LEARNING_RATE
        
    )

    memory = ReplayBuffer(
        MEMORY_SIZE
    )

    epsilon = EPSILON_START

    successes = 0

    learning_curve = []

    episode_log = []

    update_counter = 0


    for episode in range(
        EPISODES
    ):

        env.random_start_goal_reset()

        start_node = env.current_node

        goal_node = env.goal_node

        done = False

        for step in range(
            MAX_STEPS
        ):

            current_node = (
                env.current_node
            )
            
            goal_node = (
                env.goal_node
            )
            

            action = choose_action(

                env,

                model,

                current_node,

                goal_node,

                epsilon

            )

            if action is None:
                
                break

            state = (

                encode_edge_state(

                    env, 

                    current_node,

                    goal_node,

                    action
                )
            )

            next_node, reward, done = (
                
                env.step(action)

            )

            next_q = 0.0

            if not done:

                next_neighbors = (

                    env.get_actions()
                )

                if next_neighbors:

                    values = []

                    for neighbor in next_neighbors:

                        feature = (

                            encode_edge_state(

                                env, 

                                next_node,

                                goal_node,

                                neighbor

                            )
                        )

                        tensor = torch.tensor(

                            feature,

                            dtype=torch.float32

                        ).unsqueeze(0).to(
                            DEVICE
                        )

                        with torch.no_grad():

                            value = target_model(
                                tensor
                            ).item()

                        values.append(
                            value
                        )

                    next_q = max(
                        values
                    )

            memory.push(

                state,

                reward,

                next_q,

                done

            )

            optimize(

                model,

                target_model,

                memory,

                optimizer

            )

            update_counter += 1

            if done:
                                                                
                        
                successes += 1
                        
                break

        goal_data = env.graph.nodes[goal_node]
        
        final_data = env.graph.nodes[env.current_node]
        
        distance_to_goal = (

        
            abs(
                final_data["x"]
                - goal_data["x"]
            )
                                
            +
                                
            abs(
                final_data["y"]
                - goal_data["y"]
            )
        
        )

        episode_log.append(

            {
                "episode": episode + 1,

                "start_node": start_node,

                "goal_node": goal_node,

                "final_node": env.current_node,

                "success": done,

                "steps": step + 1,

                "goal_x":
                env.graph.nodes[goal_node]["x"],

                "goal_y":
                env.graph.nodes[goal_node]["y"],

                "final_x":
                env.graph.nodes[
                    env.current_node
                    ]["x"],

                "final_y":
                env.graph.nodes[
                    env.current_node
                    ]["y"],

                "distance_to_goal":
                distance_to_goal
            }
        )            

        if (

            update_counter > 0
            and
            update_counter % TARGET_UPDATE 
            == 0
        ):

            target_model.load_state_dict(

                model.state_dict()

            )


        epsilon = max(

            EPSILON_END,
                  

            epsilon
            * EPSILON_DECAY
        )

        if (

            episode + 1
        ) % 100 == 0:
            

            success_rate = (
                
                successes 
                
                / 
                
                (episode + 1)

            ) * 100

            learning_curve.append(

                {

                    "episode": 
                    episode + 1,

                    "success_rate":
                    success_rate

                }

            )

            print(

                f"Episode {episode + 1}"
                f" | Success Rate: "
                f"{success_rate:.2f}%"

                f" | Epsilon: "
                f"{epsilon:.3f}"
            )
    torch.save(


        model.state_dict(),

        MODEL_PATH
    )

    pd.DataFrame(
        learning_curve
        ).to_csv(

            CSV_PATH,

            index=False

        )

    pd.DataFrame(
        episode_log
    ).to_csv(
        EPISODE_LOG_PATH,
        index=False
    )

    print(
        "\nTraining finished."
    )

if __name__ == "__main__":

    train()
    