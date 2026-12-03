import pickle

from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

from experiments.train_full_manhattan import (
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

    route_lengths = []

    route = env.a_star_route()

    a_star_distance = 0.0

    for i in range(
        len(route) - 1
    ):

        u = route[i]
        v = route[i + 1]

        edge_data = env.graph.get_edge_data(
            u,
            v
        )

        first_edge = list(
            edge_data.values()
        )[0]

        a_star_distance += (
            first_edge["length"]
        )

    print(
        f"A* First Nodes: "
        f"{route[:10]}"
    )

    print(
        f"A* Last Nodes: "
        f"{route[-10:]}"
    )

    print(
        "\n=== POLICY EVALUATION ==="
    )

    print(
        f"\nStart Node: {env.start_node}"
    )

    print(
        f"Goal Node: {env.goal_node}"
    )

    print(
        f"A* Nodes: "
        f"{len(route)}"
    )

    print(
        f"A* Nodes: {len(route)}"
    )

    print(
        f"A* Actions: {len(route) - 1}"
    )

    print(
        f"A* Distance: "
        f"{a_star_distance:.2f} m"
    )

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

                route_lengths.append(
                    step + 1
                )

                route_distance = 0.0

                for i in range(
                    len(visited_nodes) - 1
                ):

                    u = visited_nodes[i]
                    v = visited_nodes[i + 1]

                    edge_data = env.graph.get_edge_data(
                        u,
                        v
                    )

                    if edge_data:

                        first_edge = list(
                            edge_data.values()
                        )[0]

                        route_distance += (
                            first_edge["length"]
                        )

                route_distances.append(
                    route_distance
                )

                if episode == 0:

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

    print()

    print(
        f"Evaluation Episodes: "
        f"{EVALUATION_EPISODES}"
    )
    print(
        f"Success Rate: "
        f"{success_rate:.2f}%"
    )

    if route_lengths:

        print(
            f"Best Route Length: "
            f"{min(route_lengths)}" 
        )

        print(
            f"Average Route Length: "
            f"{sum(route_lengths) / len(route_lengths):.2f}"
        )

        print(
            f"Worst Route Length: "
            f"{max(route_lengths)}"
        )

        print(
            f"First 10 Routes: "
            f"{route_lengths[:10]}"
        )

    if route_distances:

        print()

        print(
            f"Best Route Distance: "
            f"{min(route_distances):.2f} m"
        )

        print(
            f"Average Route Distance: "
            f"{sum(route_distances) / len(route_distances):.2f} m"
        )

        print(
            f"Worst Route Distance: "
            f"{max(route_distances):.2f} m"
        )

        average_rl_distance = (
            sum(route_distances)
            / len(route_distances)
        )

        distance_difference = (
            average_rl_distance
            - a_star_distance
        )

        percentage_difference = (
            (distance_difference 
            / a_star_distance)
        ) * 100

        print()

        print(
            f"Distance Difference: "
            f"{distance_difference:.2f} m"
        )

        print(
            f"Relative Difference: "
            f"{percentage_difference:.2f}%"
        )

if __name__ == "__main__":

    evaluate()

