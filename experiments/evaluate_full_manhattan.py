from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

import random

def evaluate():

    env = ManhattanGraphEnv()

    episodes = 100
    max_steps = 500

    successes = 0

    success_steps = []

    route = env.a_star_route()

    print(
        "\n=== FULL MAHATTAN POLICY EVALUATION ==="
    )

    print(
        f"A* Route Length: "
        f"{len(route)}"
    )

    for episode in range(episodes):

        state = env.reset()

        for step in range(max_steps):

            actions = env.get_actions()

            if not actions:
                break

            #
            # Platzhalter
            # später Agent Policy
            #
            action = random.choice(
                actions
            )

            state, reward, done = env.step(
                action
            )

            if done:

                successes += 1

                success_steps.append(
                    step + 1
                )

                break
    
    success_rate = (
        successes / episodes
    ) * 100

    print("\n=== RESULTS ===")

    print(
        f"Episodes: {episodes}"
    )

    print(
        f"Success Rate: "
        f"{success_rate:.2f}%"
    )

    if success_steps:

        avg_steps = (
            sum(success_steps)
            / len(success_steps)
        )

        print(
            f"Average Success Steps: "
            f"{avg_steps:.2f}"
        )

        print(
            f"Best Success Steps: "
            f"{min(success_steps)}"
        )

        print(
            f"Worst Success Steps: "
            f"{max(success_steps)}"
        )

        efficiency = (
            len(route)
            / avg_steps
        ) * 100

        print(
            f"Route Efficiency: "
            f"{efficiency:.2f}%"
        )

    else:

        print(
            "No successful routes."
        )

if __name__ == "__main__":

    evaluate()