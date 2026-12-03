import pickle

from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

from experiments.train_full_manhattan import (
    FullManhattanQLearningAgent
)

MODEL_PATHS = [
    "models/manhattan_q_table.pkl",
    "models/q_table_run_1.pkl",
    "models/q_table_run_2.pkl"
]

EVALUATION_EPISODES = 100
MAX_STEPS = 500

def calculate_distance(
        graph,
        node_list
):

    distance = 0.0

    for i in range(
        len(node_list) - 1
    ):

        u = node_list[i]
        v = node_list[i + 1]

        edge_data = graph.get_edge_data(
            u,
            v
        )

        if edge_data:

            first_edge = list(
                edge_data.values()
            )[0]

            distance += (
                first_edge["length"]
            )

    return distance

def evaluate():

    env = ManhattanGraphEnv()

    route = env.a_star_route()

    a_star_distance = (
        calculate_distance(
            env.graph,
            route
        )
    )

    print(
        "\n=== A* REFERENCE ==="
    )

    print(
        f"Start Node: "
        f"{env.start_node}"
    )

    print(
        f"Goal Node: "
        f"{env.goal_node}"
    )

    print(
        f"A* Nodes: "
        f"{len(route)}"
    )

    print(
        f"A* Actions: "
        f"{len(route) - 1}"
    )

    print(
        f"A* Distance: "
        f"{a_star_distance:.2f} m"
    )

    results = []

    for model_path in MODEL_PATHS:

        print(
            "\n" + "=" * 60
        )

        print(
            f"Model: {model_path}"
        )

        print(
            "=" * 60
        )

        agent = (
            FullManhattanQLearningAgent()
        )

        with open(
            model_path,
            "rb"
        ) as file:

            agent.q_table = (
                pickle.load(file)
            )

        agent.epsilon = 0.0

        successes = 0

        route_distances = []

        for episode in range(
            EVALUATION_EPISODES
        ):

            state = env.reset()

            visited_nodes = [state]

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

                visited_nodes.append(state)

                if done:

                    successes += 1

                    route_distance = (
                        calculate_distance(
                            env.graph,
                            visited_nodes
                        )
                    )

                    route_distances.append(
                        route_distance
                    )

                    if episode == 0:

                        print()

                        print(
                            f"RL Nodes: "
                            f"{len(visited_nodes)}"
                        )

                        print(
                            f"RL First Nodes: "
                            f"{visited_nodes[:10]}"
                        )

                        print(
                            f"RL Last Nodes: "
                            f"{visited_nodes[-10:]}"
                        )

                    break

        success_rate = (
            successes
            / EVALUATION_EPISODES
        ) * 100

        if not route_distances:

            print(
                "No successful routes."
            )

            continue

        average_distance = (
            sum(route_distances)
            / len(route_distances)
        )

        distance_difference = (
            average_distance
            - a_star_distance
        )

        percentage_difference = (
            distance_difference
            / a_star_distance
        ) * 100

        print()

        print(
            f"Success Rate: "
            f"{success_rate:.2f}%"
        )

        print(
            f"Best Route Distance: "
            f"{min(route_distances):.2f} m"
        )

        print(
            f"Average Route Distance: "
            f"{average_distance:.2f} m"
        )

        print(
            f"Worst Route Distance: "
            f"{max(route_distances):.2f} m"
        )

        print(
            f"Distance Difference: "
            f"{distance_difference:.2f} m"
        )

        print(
            f"Relative Difference: "
            f"{percentage_difference:.2f}%"
        )

        results.append(
            (
                model_path,
                success_rate,
                average_distance,
                percentage_difference
            )
        )

    print(
        "\n" + "=" * 60
    )

    results.sort(
        key=lambda x: x[3]
    )

    print(
        "FINAL COMPARISON"
    )

    print(
        "=" * 60
    )

    for (
        model,
        success,
        distance,
        difference
    ) in results:

        print()

        print(
            f"Model: {model}"
        )

        print(
            f"Success Rate: "
            f"{success:.2f}%"
        )

        print(
            f"Distance: "
            f"{distance:.2f} m"
        )

        print(
            f"Relative Difference: "
            f"{difference:.2f}%"
        )

if __name__ == "__main__":

    evaluate()

