from environments.manhattan_graph_env import(
    ManhattanGraphEnv
)

env = ManhattanGraphEnv()

sample_node = env.nodes[0]

print(sample_node)

print(
    env.graph.nodes[sample_node]
)