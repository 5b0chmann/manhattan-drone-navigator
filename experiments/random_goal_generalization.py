# experiments/random_goal_generalization.py

import pickle
import random

from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

from experiments.train_full_manhattan import(
    FullManhattanQLearningAgent
)

MODEL_PATH = (
    "models/manhattan_q_table.pkl"
)

EVALUATION_EPISODES = 100
MAX_STEPS = 500

def evaluate():

    env = ManhattanGraphEnv()

    agent = FullManhattanQLearningAgent()

    with open(
        MODEL_PATH,
        "rb"
    ) as file:

        agent.q_table = (
            pickle.load(file)
        )

    agent.epsilon = 0.0

    successes = 0
    failures = 0

    successful_steps = []

    print(
        "\n=== RANDOM GOAL GENERALIZATION ==="
    )

    for episode in range(
        EVALUATION_EPISODES
    ):

        env.start_node = random.choice(
            env.nodes
        )

        env.goal_node = random.choice(
            env.nodes
        )

        while (
            env.goal_node
            == env.start_node
        ):

            env.goal_node = random.choice(
                env.nodes
            )

        state = env.start_node
        env.current_node = state

        reached_goal = False

        if episode < 5:

            print()

            print(
                f"Episode {episode + 1}"
            )

            print(
                f"Start Node: "
                f"{env.start_node}"
            )

            print(
                f"Goal Node: "
                f"{env.goal_node}"
            )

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

            next_state, reward, done = (
                env.step(action)
            )

            state = next_state

            if done:

                successes += 1

                successful_steps.append(
                    step + 1
                )

                reached_goal = True

                if episode < 5:

                    print(
                        f"Steps: "
                        f"{step + 1}"
                    )

                    print(
                        "Goal Reached: True"
                    )

                break

        if not reached_goal:

                failures += 1

                if episode < 5:

                    print(
                        "Goal Reached: False"
                    )

    success_rate = (
        successes
        / EVALUATION_EPISODES
    ) * 100

    print()

    print(
        "=" * 60
    )

    print(
        "RANDOM GOAL RESULTS"
    )

    print(
        "=" * 60
    )

    print()

    print(
        f"Episodes: "
        f"{EVALUATION_EPISODES}"
    )

    print(
        f"Successes: "
        f"{successes}"
    )

    print(
        f"Failures: "
        f"{failures}"
    )

    print(
        f"Success Rate: "
        f"{success_rate:.2f}%"
    )

    if successful_steps:

        print()

        print(
            f"Best Steps: "
            f"{min(successful_steps)}"
        )

        print(
            f"Average Steps: "
            f"{sum(successful_steps) / len(successful_steps):.2f}"
        )

        print(
            f"Worst Steps: "
            f"{max(successful_steps)}"
        )

if __name__ == "__main__":

    evaluate()

        