from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

import random
import networkx as nx
import pandas as pd

def evaluate():

    env = ManhattanGraphEnv()

    episodes = 100
    max_steps = 500

    successes = 0

    success_steps = []
    graph_distances = []
    failure_graph_distances = []

    episode_log = []

    route = env.a_star_route()

    print(
        "\n=== FULL MAHATTAN POLICY EVALUATION ==="
    )

    print(
        f"A* Route Length: "
        f"{len(route)}"
    )

    for episode in range(episodes):

        state = env.random_start_goal_reset()

        start_node = env.current_node
        goal_node = env.goal_node

        episode_success = False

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

                episode_success = True

                successes += 1

                success_steps.append(
                    step + 1
                )

                break

        final_node = env.current_node
        goal_node = env.goal_node

        if episode_success:

            graph_distance = 0

        else:
            
            try: 

                graph_distance = nx.shortest_path_length(
                    env.graph,
                    source=final_node,
                    target=goal_node
                )

            except nx.NetworkXNoPath:
                
                graph_distance = None
            
        graph_distances.append(
            graph_distance
        )

        if graph_distance is None:
        
                print(
                    f"NO PATH | Episode {episode + 1}"
                    f" | Start: {start_node}"
                    f" | Final: {final_node}"
                    f" | Goal: {goal_node}"
                )
        
        elif not episode_success:
                
                print(
                    f"FAIL | Episode {episode + 1}"
                    f" | Start: {start_node}"
                    f" | Final: {final_node}"
                    f" | Goal: {goal_node}"
                    f" | Graph Distance: "
                    f"{graph_distance}"
                )

        episode_log.append(
            {
                "episode": episode + 1,
                "start_node": start_node,
                "final_node": final_node,
                "goal_node": goal_node,
                "success": episode_success,
                "steps": step + 1,
                "graph_distance": graph_distance,
                "no_path": graph_distance is None
            }
        )
    

        if(
            not episode_success
            and
            graph_distance is not None
        ):

            failure_graph_distances.append(
                graph_distance
            )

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

    valid_distances = [
        
        d 
        
        for d in graph_distances 
        
        if d is not None
    ]

    if valid_distances:
        print(
            f"Average Valid Graph Distance: "
            f"{sum(valid_distances) / len(valid_distances):.2f}"
        )

        print(
            f"Min Valid Graph Distance: "
            f"{min(valid_distances)}"
        )
        print(
            f"Max Valid Graph Distance: "
            f"{max(valid_distances)}"
        )

    no_path_count = sum(
        d is None
        for d in graph_distances
    )
    print(
        f"No Path Episodes: "
        f"{no_path_count}"
    )
    pd.DataFrame(
            episode_log
        ).to_csv(
            "results/random_agent_graph_diagnostics.csv",
            index=False
        )
    
    print(
        "\nSaved: "
        "results/random_agent_graph_diagnostics.csv"
    )

    
if __name__ == "__main__":

    evaluate()