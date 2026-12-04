import pickle

import networkx as nx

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

    trained_states = {
         state
         for state, action
         in agent.q_table.keys()
     }

    successes = 0
    failures = 0

    successful_steps = []

    failed_start_nodes = []

    print(
        "\n=== GENERALIZATION EVALUATION ==="
    )

    print(
        f"Goal Node: {env.goal_node}"
    )

    for episode in range(
        EVALUATION_EPISODES
    ):

        state = env.random_reset()

        start_node = state

        if episode < 5:

            print(
                 f"Random Start: "
                 f"{start_node}"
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

                        print()

                        print(
                            f"Episode {episode + 1}"
                        )

                        print(
                            f"Start Node: "
                            f"{start_node}"
                        )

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

                    failed_start_nodes.append(
                         start_node
                    )

                    if episode < 5:

                        print()

                        print(
                            f"Episode {episode + 1}"
                        )

                        print(
                            f"Start Node: "
                            f"{start_node}"
                        )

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
        "GENERALIZATION RESULTS"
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

        if failed_start_nodes:

            print()

            print(
                 f"Failed Start Nodes: "
                 f"{len(failed_start_nodes)}"
            )

            print(
                  "FAILED START NODES"
            )
        
            print(
                  "=" * 60
            )

            failed_start_nodes.sort()

            reachable_failures = 0

            unreachable_failures = 0

            covered_failures = 0

            uncovered_failures = 0

            for node in failed_start_nodes:

                print(node)

                try:

                     distance = nx.shortest_path_length(
                          env.graph,
                          node,
                          env.goal_node,
                          weight="length"
                     )

                     reachable_failures += 1

                     print(
                          f"Distance to Goal: "
                          f"{distance:.2f} m"
                     )

                     if node in trained_states:

                          covered_failures += 1

                          print(
                               "Q-Table Coverage: YES"
                          )

                          print(
                               "KNOWN FAILURE STATE"
                          )

                     else:

                          uncovered_failures += 1

                          print("Q-Table Coverage: NO")


                except nx.NetworkXNoPath:

                     unreachable_failures += 1

                     print(
                          "No path found"
                     )

            print()

            print(
                 f"Reachable Failures: "
                 f"{reachable_failures}"
            )

            print(
                f"Unreachable Failures: "
                f"{unreachable_failures}"
            )

            print()

            print(
                 f"RL Failure Rate: "
                 f"{reachable_failures / EVALUATION_EPISODES * 100:.2f}%"
            )

            print(
                 f"Graph Failure Rate: "
                 f"{unreachable_failures / EVALUATION_EPISODES * 100:.2f}%"
            )

            print()

            print(
                 f"Covered Failures: "
                 f"{covered_failures}"
            )

            print(
                 f"Uncovered Failures: "
                 f"{uncovered_failures}"
            )

            print()

            print(
                 f"Q-Table States: "
                 f"{len(agent.q_table)}"
            )

            print(
                 f"Unique Trained States: "
                 f"{len(trained_states)}"
            )

            print(
                 f"Graph Nodes: "
                 f"{len(env.nodes)}"
            )

            


if __name__ == "__main__":

     evaluate()