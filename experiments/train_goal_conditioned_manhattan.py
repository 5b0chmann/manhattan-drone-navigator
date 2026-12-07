# experiments/train_goal_conditioned_manhattan.py

import pickle
import random
import pandas as pd

from pathlib import Path

from environments.manhattan_graph_env import(
    ManhattanGraphEnv
)

MODEL_PATH = (
    "models/goal_conditioned_q_table.pkl"
)

EPISODES = 1000
MAX_STEPS = 500

class GoalConditionedQLearningAgent:

    def __init__(self):

        self.alpha = 0.1
        self.gamma = 0.95
        self.epsilon = 0.1

        self.q_table = {}

    def get_q_value(
            self,
            state,
            action
    ):

        return self.q_table.get(
            (
                state,
                action
            ),
            0.0
        )

    def choose_action(
            self,
            state,
            actions
    ):

        if (
            random.random()
            < self.epsilon
        ):

            return random.choice(
                actions
            )

        q_values = [

            self.get_q_value(
                state,
                action
            )

            for action
            in actions

        ]

        max_q = max(
            q_values
        )

        best_actions = [

            action

            for action, q

            in zip(
                actions,
                q_values
            )

            if q == max_q
        ]

        return random.choice(
            best_actions
        )

    def update(
        self,
        state,
        action,
        reward,
        next_state,
        next_actions
    ):

        current_q = (
            self.get_q_value(
                state,
                action
            )
        )

        if next_actions:

            next_q = max(

                self.get_q_value(
                    next_state,
                    next_action
                )

                for next_action
                in next_actions
            )

        else:

            next_q = 0.0

        updated_q = (

            current_q

            +

            self.alpha * (

                reward

                +

                self.gamma
                * next_q

                -

                current_q
            )
        )

        self.q_table[
            (

                state,
                action
            )
        ] = updated_q


def train():

    success_history = []
    state_history = []
    qtable_history = []
    episode_history = []

    env = ManhattanGraphEnv()

    agent = (
        GoalconditionedQLearningAgent()
    )

    successes = 0

    for episode in range(
        EPISODES
    ):

        start_node = (
            random.choice(
                env.nodes
            )
        )

        goal_node = (
            random.choice(
                env.nodes
            )
        )

        while(
            goal_node
            == start_node
        ):

            goal_node = (
                random.choice(
                    env.nodes
                )
            )

        env.start_node = (
            start_node
        )

        env.goal_node = (
            goal_node
        )

        env.current_node= (
            start_node
        )

        state = (
            env.current_node,
            env.goal_node
        )

        reached_goal = False

        for step in range(
            MAX_STEPS
        ):

            actions = (
                env.get_actions()
            )

            if not actions:
                break

            action = (
                agent.choose_action(
                    state,
                    actions
                )
            )

            next_node, reward, done = (
                env.step(action)
            )

            next_state = (
                next_node,
                env.goal_node
            )

            next_actions = (
                env.get_actions()
            )

            agent.update(
                state,
                action,
                reward,
                next_state,
                next_actions
            )

            state = next_state

            if done:

                successes += 1

                reached_goal = True

                break

        if (
            episode + 1
        ) % 100 == 0:

            unique_states = {

                state

                for state, action

                in agent.q_table.keys()
            }

            success_rate = (

                successes
                /
                (episode + 1)

            ) * 100

            success_history.append(
                success_rate
            )

            state_history.append(
                len(unique_states)
            )

            qtable_history.append(
                len(agent.q_table)
            )

            episode_history.append(
                episode + 1
            )

            print(

                f"Episode "
                f"{episode + 1}"

                f" | "

                f"Success Rate: "
                f"{success_rate:.2f}%"

                f" | "

                f"Q-Table Entries: "
                f"{len(agent.q_table)}"

                f" | Unique States: {len(unique_states)}"
            )


    with open(
        MODEL_PATH,
        "wb"
    ) as file:

        pickle.dump(
            agent.q_table,
            file
        )

    print()

    print(
        "Training Finished"
    )

    print(
        f"Successes: "
        f"{successes}"
    )

    print(
        f"Success Rate: "
        f"{successes / EPISODES * 100:.2f}%"
    )

    print(
        f"Q-Table Entries: "
        f"{len(agent.q_table)}"
    )

    print(
        f"Saved: "
        f"{MODEL_PATH}"
    )

    df = pd.DataFrame({

        "episodes":
        episode_history,

        "success_rate":
        success_history,

        "unique_states":
        state_history,

        "q_table_entries":
        qtable_history
    })

    Path(
        "results"
    ).mkdir(
        exist_ok=True
    )

    df.to_csv(

        "results/goal_conditioned_learning_curve.csv",

        index = False
    )

if __name__ == "__main__":

    train()



            
