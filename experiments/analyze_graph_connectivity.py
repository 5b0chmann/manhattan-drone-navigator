from environments.manhattan_graph_env import (
    ManhattanGraphEnv
)

import networkx as nx

env = ManhattanGraphEnv()

components = list(
    nx.weakly_connected_components(
        env.graph
    )
)

print(
    f"Components: {len(components)}"
)

sizes = sorted(
    [
        len(component)
        for component in components
    ],
    reverse=True
)

print(
    "Largest Components:"
)

print(
    sizes[:10]
)