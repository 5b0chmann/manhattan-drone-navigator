# 🚁 Manhattan Drone Navigator

A Reinforcement Learning project that teaches an autonomous drone to navigate through Manhattan using OpenStreetMap, graph theory, and Reinforcement Learning.

---

# Vision

The long-term goal is to create a realistic 3D navigation environment in which an autonomous drone learns optimal flight paths through Manhattan while avoiding obstacles, buildings, and restricted airspace.

```text
OpenStreetMap
        +
Street Network
        +
Building Data
        +
Building Heights
        +
Reinforcement Learning
        =
Manhattan Drone Navigator
```

---

# Project Motivation

The project originated from the Manhattan distance metric:

```math
d = |x_1 - x_2| + |y_1 - y_2|
```

Because Manhattan's street layout resembles a grid, it provides an ideal environment for Reinforcement Learning experiments.

The project evolves from a simple Grid World into a realistic graph-based urban navigation system and later into a full 3D drone simulation.

---

# Development Roadmap

## ✅ Phase 1 – Reinforcement Learning Fundamentals

Completed Topics:

- Markov Decision Process (MDP)
- Reward Functions
- Q-Learning
- DQN Fundamentals
- PPO Fundamentals
- Exploration vs Exploitation

Status:

```text
Completed
```

---

## ✅ Phase 2 – Manhattan Grid World

Implemented:

- ✅ Manhattan Grid Environment
- ✅ Manhattan Distance Reward
- ✅ ASCII Rendering
- ✅ Random Agent
- ✅ Q-Learning Agent
- ✅ Q-Table Implementation
- ✅ Training Loop
- ✅ Learned Navigation Policy

State Representation:

```python
(x, y)
```

Actions:

```text
NORTH
SOUTH
EAST
WEST
```

Reward Function:

```python
reward = old_distance - new_distance
```

Goal Reward:

```python
reward += 100
```

Training Result:

```text
Episode 900 | Total Reward: 118
```

Result:

✅ Agent successfully learned the optimal Manhattan route.

---

## ✅ Phase 3 – Obstacle Navigation

Implemented:

- ✅ Static Obstacles
- ✅ Collision Detection
- ✅ Collision Penalties
- ✅ Obstacle-aware Q-Learning

Environment Example:

```text
. . . . . . . . . G
. . X X X X . . . .
. . X X X X . . . .
. . X X X X . . . .
. . . . . . . . . .
. . . . . . . . . .
D . . . . . . . . .
```

Result:

✅ Agent learns alternative routes while avoiding collisions.

---

## ✅ Phase 4 – Environment Analytics

Implemented:

- ✅ Success Rate Analysis
- ✅ Reward Analytics
- ✅ Step Analytics
- ✅ Performance Evaluation

Results:

```text
Success Rate : 100.00%
Average Reward : 117.72
Average Steps : 20.42
Best Reward : 118
Best Steps : 18
Worst Reward : 78
Worst Steps : 74
```

Result:

✅ Analytics confirmed convergence toward a near-optimal policy.

---

# ✅ Phase 5 – Graph Reinforcement Learning

Current Status:

```text
✅ Phase 5.0 – Manhattan Street Graph
✅ Phase 5A – Mini Manhattan
✅ Phase 5B – Neighborhood Manhattan
✅ Phase 5C – Large Neighborhood Manhattan
✅ Phase 5D.1 – Full Manhattan Environment
✅ Phase 5D.2 – Random Benchmark
✅ Phase 5D.3 – Full Manhattan Q-Learning
✅ Phase 5D.4 – Policy Evaluation
✅ Phase 5D.5A – Random Start Generalization

🚧 Current Focus:
Phase 5D.5B – Random Goal Generalization
```

## Goal

Replace the artificial Grid World with a real-world Manhattan street network and evaluate how Reinforcement Learning scales from small graph environments to a complete urban road network.

Technologies:

- OpenStreetMap
- OSMnx
- NetworkX
- Graph Theory
- Reinforcement Learning

---

## ✅ Phase 5.0 – Manhattan Street Graph

Implemented:

- ✅ Manhattan Graph Download
- ✅ OSMnx Integration
- ✅ GraphML Persistence
- ✅ Graph Loading
- ✅ Node Inspection
- ✅ Neighbor Inspection
- ✅ Shortest Path Calculation
- ✅ A* Baseline
- ✅ Graph Visualization
- ✅ Route Visualization

Graph Statistics:

```text
Nodes : 4630
Edges : 9915
```

A* Results:

```text
Path Length  : 134 Nodes
Route Length : 10332.86 meters
Goal Reached : True
```

Result:

✅ Real-world Manhattan street network successfully generated and visualized.

---

## ✅ Phase 5A – Mini Manhattan

Goal:

Validate Reinforcement Learning on a real graph.

Environment:

```text
Mini Manhattan
```

Training Results:

```text
Nodes          : 9
Shortest Route : 3 Nodes
Success Rate   : 95.8%
```

Implemented:

- ✅ MiniManhattanEnv
- ✅ DroneNavigatorAgent
- ✅ Graph-based Actions
- ✅ Graph-based States
- ✅ Graph Training Pipeline

Result:

✅ Agent successfully learns to reach the goal on a real-world Manhattan subgraph.

---

## ✅ Phase 5B – Neighborhood Manhattan

Goal:

Scale Reinforcement Learning to a larger graph.

Environment:

```text
Neighborhood Manhattan
```

Training Results:

```text
Nodes          : 24
Shortest Route : 9 Nodes
Success Rate   : 97.9%
```

Agent Statistics:

```text
Q-Table Entries : 52
```

Implemented:

- ✅ NeighborhoodManhattanEnv
- ✅ Neighborhood Training
- ✅ Success Tracking
- ✅ Graph Navigation

Result:

✅ Agent successfully scales beyond Mini Manhattan.

---

## ✅ Phase 5C – Large Neighborhood Manhattan

Goal:

Scale Reinforcement Learning to significantly larger Manhattan subgraphs.

Environment:

```text
Large Neighborhood Manhattan
```

Training Results:

```text
Nodes          : 127
Shortest Route : 11 Nodes
Success Rate   : 97.3%
```

Agent Statistics:

```text
Q-Table Entries : 257
```

Implemented:

- ✅ Radius 10 Graph Generation
- ✅ Large Neighborhood Environment
- ✅ Large Neighborhood Training
- ✅ Random Agent Benchmark
- ✅ Policy Evaluation
- ✅ Route Inspection
- ✅ Root Cause Analysis
- ✅ Bug Fix Validation

Result:

✅ Agent successfully scales to 127-node Manhattan subgraphs.

✅ Success Rate exceeds 97%.

✅ Large Neighborhood Manhattan completed.

### Bug Fix Validation

After fixing the Q-learning update implementation:

```text
Large Neighborhood Manhattan

Nodes          : 127
Shortest Route : 11 Nodes

Success Rate:
3.1%
→
97.3%
```

This confirmed that the primary limitation was not graph size, reward shaping, or state representation, but an implementation defect in the Q-value update rule.

---

## ✅ Phase 5D.1 – Full Manhattan Environment

Environment Validation:

```text
Nodes : 4630
Edges : 9915
```

Implemented:

- ✅ Full Manhattan Environment
- ✅ Graph Connectivity Testing
- ✅ Environment Validation Suite
- ✅ Random Walk Testing
- ✅ A* Route Validation

Tests Passed:

```text
✅ Graph Loaded
✅ Reset
✅ Actions
✅ Step Function
✅ Connectivity
✅ A* Routing
✅ Episode Generation
✅ Environment Stability
```

Result:

✅ Full Manhattan RL environment successfully validated.

---

## ✅ Phase 5D.2 – Full Manhattan Random Benchmark

Goal:

Measure the baseline performance of a completely random agent on the full Manhattan graph.

Results:

```text
Episodes      : 100
Successes     : 0
Success Rate  : 0.00%
Average Reward: 42.00
```

Conclusion:

```text
Random exploration is
insufficient for solving
the full Manhattan
navigation problem.
```

Result:

✅ Official baseline established.

---

## ✅ Phase 5D.3 – Full Manhattan Q-Learning

### Environment

```text
Nodes : 4630
Edges : 9915
```

### A* Baseline

```text
Route Length : 134 Nodes
Goal Reached : True
```

### Random Agent Benchmark

```text
Episodes      : 100
Successes     : 0
Success Rate  : 0.00%
```

### Key Result

```text
Random Agent     : 0.00%
Q-Learning Agent : 95.00%
```

### Training Configuration

Primary Training Run

```text
Episodes  : 5000
Max Steps : 500
```

### Best Results

```text
Episodes         : 5000
Successes        : 4750
Success Rate     : 95.00%
Q-Table Entries  : 4683
```

### Learning Progress

```text
Episode 500   : 67.80%
Episode 1000  : 81.80%
Episode 1500  : 86.80%
Episode 2000  : 89.55%
Episode 2500  : 91.00%
Episode 3000  : 92.00%
Episode 3500  : 93.11%
Episode 4000  : 93.90%
Episode 4500  : 94.51%
Episode 5000  : 95.00%
```

### Convergence Validation

To investigate whether additional training
would further improve performance,
an additional training run with
6000 episodes was performed.

```text
Episodes         : 6000
Successes        : 5660
Success Rate     : 94.33%
Q-Table Entries  : 5218
Q-Table Saved    : True

Saved Model      :
manhattan_q_table.pkl
```

Observation:

```text
Additional training beyond
5000 episodes did not produce
a meaningful improvement.

Performance remained within
the same range, suggesting
that the learning process
had largely converged.
```

### Conclusion

```text
Q-Learning successfully scaled
from small Manhattan graphs
to the complete Manhattan
street network.

Performance improved from

0.00% success rate
(Random Agent)

to

95.00% success rate
(Q-Learning).

A follow-up convergence run
with 6000 episodes confirmed
that performance gains had
largely plateaued.
```

Result:

✅ Full Manhattan Q-Learning completed.

✅ Best Success Rate reached 95.00%.

✅ Convergence behavior validated with an additional 6000-episode run.

✅ Q-Table persistence implemented.

✅ Phase 5D.3 completed.

---

## ✅ Phase 5D.3A – Reproducibility Study

### Objective

Validate whether Full Manhattan Q-Learning
produces consistent results across
independent training runs.

### Environment

```text
Nodes : 4630
Edges : 9915
```

### A* Baseline

```text
Route Length : 134 Nodes
Goal Reached : True
```

### Independent Training Runs

```text
Run 1
Success Rate : 94.57%
Q-Table Entries : 5009

Run 2
Success Rate : 95.77%
Q-Table Entries : 5055
```

### Saved Models

```text
models/

├── manhattan_q_table.pkl
├── q_table_run_1.pkl
└── q_table_run_2.pkl
```

### Observation

```text
Both independent training runs
converged to approximately
95% success rate.

Performance remained within
a narrow range despite
different random exploration
during training.
```

### Conclusion

```text
The Full Manhattan Q-Learning
result is reproducible.

Independent training runs
consistently achieved
approximately 95% success rate
on the complete Manhattan
street network.

The stored Q-Tables provide
the foundation for the next
project phase:
Policy Evaluation.
```

Result:

✅ Reproducibility validated.

✅ Independent Q-Tables saved.

✅ Models added to repository.

✅ Ready for Phase 5D.4 Policy Evaluation.

---

## ✅ Phase 5D.4 – Policy Evaluation (Part I)

### Objective

Evaluate route quality and compare
learned policies against the
A* optimum.

### Evaluation Setup

```text
Start Node : 42421728
Goal Node  : 42424408

Evaluation Episodes : 100
```

### A* Reference Route

```text
Nodes     : 134
Actions   : 133
Distance  : 10332.86 m
```

### Learned Q-Learning Policy

```text
Nodes     : 127
Actions   : 126
Distance  : 10929.99 m

Success Rate : 100.00%
```

### Route Quality Analysis

```text
Distance Difference : 597.13 m

Relative Difference : 5.78%
```

### Observation

```text
The learned policy consistently
reached the goal in every
evaluation episode.

The policy followed a stable
and reproducible route.

Although the learned route used
fewer nodes than the A* route,
its overall travel distance was
5.78% longer.
```

### Conclusion

```text
Q-Learning successfully learned
a reliable navigation policy
for the Manhattan street network.

The learned policy achieved
100% success rate and produced
routes within approximately
6% of the optimal A* solution.
```

Result:

✅ Policy evaluation completed.

✅ 100.00% success rate achieved.

✅ Route distance measured.

✅ Relative gap to A* quantified.

✅ Foundation established for
further policy analysis.

---

## ✅ Phase 5D.4 – Policy Evaluation (Part II)

### Objective

Compare independently trained
Q-Learning policies using the
same Manhattan navigation task.

### A* Reference

```text
Distance : 10332.86 m
```

### Policy Comparison

```text
manhattan_q_table.pkl

Distance            : 10929.99 m
Relative Difference : 5.78%
Success Rate        : 100.00%
```

```text
q_table_run_2.pkl

Distance            : 10979.62 m
Relative Difference : 6.26%
Success Rate        : 100.00%
```

```text
q_table_run_1.pkl

Distance            : 11085.77 m
Relative Difference : 7.29%
Success Rate        : 100.00%
```

### Ranking

```text
1. manhattan_q_table.pkl
   5.78%

2. q_table_run_2.pkl
   6.26%

3. q_table_run_1.pkl
   7.29%
```

### Observation

```text
All three policies reached
100% success rate.

Differences appeared in
route quality rather than
goal completion.

The original Manhattan
Q-Table produced the
closest approximation to
the optimal A* solution.
```

### Conclusion

```text
Independent training runs
produce slightly different
navigation policies.

The best learned policy
remained within 5.78%
of the optimal A* route.
```

Result:

✅ Multi-policy comparison completed.

✅ Best policy identified.

✅ Reproducibility further validated.

✅ Ready for Phase 5D.5 –
Generalization Evaluation.

---

## ✅ Phase 5D.5A – Random Start Generalization Evaluation

### Objective

Evaluate whether the learned Q-Learning policy can successfully
reach the fixed goal node when starting from previously unseen
locations in the Manhattan street network.

### Evaluation Setup

```text
Environment:
    Manhattan Street Network

Goal Node:
    Fixed

Start Node:
    Random

Episodes:
    100

Maximum Steps:
    500
```

The policy used for evaluation was:

```text
models/manhattan_q_table.pkl
```

The Manhattan road graph and navigation environment were used
without retraining the agent. 

---

### Results

```text
Episodes           : 100

Successes          : 86
Failures           : 14

Success Rate       : 86.00%
```

```text
Best Steps         : 11
Average Steps      : 104.63
Worst Steps        : 484
```

---

### Failure Analysis

```text
Reachable Failures   : 12
Unreachable Failures : 2
```

```text
RL Failure Rate      : 12.00%
Graph Failure Rate   : 2.00%
```

Interpretation:

- Reachable failures are start nodes for which a valid path to the goal exists, but the agent failed to reach the target within the evaluation limit.
- Unreachable failures are graph components with no valid path to the goal node.

---

### Q-Table Coverage Analysis

The Q-table stores state-action pairs:

```text
(state, action)
```

and contains:

```text
Q-Table Entries      : 5218
Unique Trained States: 2816
Graph Nodes          : 4630
```

Training coverage:

```text
2816 / 4630 ≈ 60.8%
```

Failure-state coverage:

Observation:

```text
Across multiple evaluation runs,
most reachable failures occurred
outside the training coverage
of the Q-table.

A smaller number of failures
occurred in states that were
present in the training data.

This indicates that state coverage
is the primary limitation of the
current tabular Q-Learning approach,
although some failures cannot be
explained solely by unseen states.
```

---

### Key Findings

1. The learned policy generalized successfully to random start nodes.

2. Despite covering only 60.8% of graph nodes during training, 
   the learned policy achieved success rates between 85% and 91% 
   during random-start generalization tests.

3. Most failures occurred in states that were never visited
   during training.

4. A small fraction of failures was caused by disconnected
   graph components where no valid path to the goal existed.

5. Generalization performance significantly exceeded
   the percentage of graph states visited during training.

---

### Conclusion

```text
Generalization was successfully demonstrated.

The policy did not simply memorize a single route.
Instead, it learned navigation behavior that transferred
to many previously unseen starting locations across the
Manhattan street network.

The primary limitation of the current tabular Q-Learning
approach is state coverage. Failures occur mainly in
regions of the graph that were never visited during
training.
```

### Status

```text
✅ Phase 5D.5A Completed
```

## ✅ Phase 5D.5B – Random Goal Generalization

### Objective

Evaluate whether a Q-Learning policy trained for a
single fixed destination can generalize to arbitrary
navigation tasks across the Manhattan street network.

### Evaluation Setup

```text
Environment:
    Manhattan Street Network

Start Node:
    Random

Goal Node:
    Random

Episodes:
    100

Maximum Steps:
    500
```

Policy:

```text
models/manhattan_q_table.pkl
```

The policy was evaluated without retraining.
For every episode a new random start node and
a new random goal node were selected. 

---

### Results

```text
Episodes      : 100

Successes     : 1
Failures      : 99

Success Rate  : 1.00%
```

```text
Best Steps    : 38
Average Steps : 38.00
Worst Steps   : 38
```

---

### Comparison with Phase 5D.5A

```text
Random Start
Fixed Goal

Success Rate:
86.00%
```

↓

```text
Random Start
Random Goal

Success Rate:
1.00%
```

---

### Observation

```text
The learned policy was able to
generalize across different
starting locations when the
goal remained fixed.

However, performance collapsed
when both start and goal nodes
were randomized.

Only 1 out of 100 episodes
successfully reached the target.
```

---

### Interpretation

The trained Q-Table learned a navigation strategy
toward a specific destination rather than a
goal-independent routing policy.

The stored Q-values encode:

```text
State
→ Action
```

for a particular goal node.

They do not represent a general navigation strategy:

```text
(State, Goal)
→ Action
```

Consequently, changing the goal node invalidates
most of the learned decision structure.

---

### Key Findings

1. Random-start generalization was successful
   (86–91% success rate). 

2. Random-goal generalization failed
   (1% success rate).

3. The learned policy is highly goal-dependent.

4. Tabular Q-Learning successfully learned a route
   to a specific destination but did not learn a
   reusable graph-navigation strategy.

5. The experiment reveals a fundamental limitation
   of the current state representation.

---

### Conclusion

```text
Goal generalization was not achieved.

The learned policy successfully
generalized across starting
locations but failed to
generalize across arbitrary
goal locations.

The stored Q-values represent
a destination-specific policy
rather than a universal
navigation strategy for the
Manhattan graph.

Future work should incorporate
goal information directly into
the state representation or
transition to Deep Reinforcement
Learning approaches.
```

### Result

✅ Random Goal Evaluation completed.

✅ Limitation of fixed-goal Q-Learning identified.

✅ Goal-dependent behavior verified.

✅ Motivation established for future
goal-conditioned and deep RL approaches.

### Phase 5D.5C

Goal-Conditioned Navigation with DQN

Research Question:

Can a policy learn arbitrary routes if the goal node becomes
part of the state representation?

### Result

A Deep Q-Network (DQN) was trained on the Manhattan street graph
using a goal-conditioned state representation consisting of:

- current node coordinates
- goal node coordinates
- candidate node coordinates

Training setup:

- 1000 episodes
- maximum 500 steps per episode

Observed outcome:

- 7 successful episodes out of 1000
- final success rate below 1 %
- 763 episodes reached the maximum step limit of 500 steps

### Additional Diagnostics

An episode logger was introduced and recorded:

- start node
- goal node
- final node
- success flag
- episode length
- goal coordinates
- final coordinates
- coordinate-based distance to goal

Analysis showed that most failed episodes ended at the step limit,
indicating that the agent frequently failed to reach the goal within
the available search horizon.

### Interpretation

The experiments demonstrate that a goal-conditioned policy can
occasionally reach arbitrary target nodes.

However, the current results are not sufficient to conclude that the
present state representation supports reliable navigation in the
Manhattan street network.

The logged distance metric is based on coordinate differences and not
on graph distance. Therefore no strong conclusion can yet be drawn
about how close unsuccessful episodes finished relative to the target
within the street network.

### Conclusion

The hypothesis is currently only partially supported.

Including the goal node in the state representation appears to make
goal-conditioned navigation possible in principle, but the current
feature representation and training setup do not achieve reliable
performance.

# Experiment: DQN v3 vs. DQN v4

## Objective

Evaluate whether increasing the capacity of the Deep Q-Network improves navigation performance on a real Manhattan street graph.

The experiment uses:

- the same state representation
- the same reward function
- the same training environment
- the same number of training episodes

Only the neural network architecture was modified.

---

## DQN v3

### Architecture

```text
6 → 128 → 128 → 1
```

### Model Size

```text
17,537 parameters
```

### Training Results

| Metric | Value |
|----------|-----------:|
| Success Rate | 65.7 % |
| Mean Steps | 203.6 |
| Median Steps | 149 |
| Mean Distance to Goal | 0.0163 |

### Successful Episodes

| Metric | Value |
|----------|-----------:|
| Mean Steps | 156.1 |
| Median Steps | 132 |
| Min Steps | 1 |
| Max Steps | 497 |

### Failed Episodes

| Metric | Value |
|----------|-----------:|
| Mean Distance | 0.0475 |
| Median Distance | 0.0229 |
| Min Distance | 0.0002 |
| Max Distance | 0.2666 |

### Learning Curve

The training success rate increased steadily from approximately 28 % to 65.7 % and converged to a stable plateau after about 600 episodes.

---

## DQN v4

### Architecture

```text
6 → 256 → 256 → 1
```

### Model Size

```text
67,841 parameters
```

### Training Results

| Metric | Value |
|----------|-----------:|
| Success Rate | 60.9 % |
| Mean Steps | 217.6 |
| Median Steps | 168 |
| Mean Distance to Goal | 0.0177 |

### Successful Episodes

| Metric | Value |
|----------|-----------:|
| Mean Steps | 165.1 |
| Median Steps | 145 |
| Min Steps | 2 |
| Max Steps | 493 |

### Failed Episodes

| Metric | Value |
|----------|-----------:|
| Mean Distance | 0.0452 |
| Median Distance | 0.0274 |
| Min Distance | 0.0001 |
| Max Distance | 0.2333 |

---

## Comparison

| Metric | DQN v3 | DQN v4 |
|----------|-----------:|-----------:|
| Success Rate (%) | **65.7** | 60.9 |
| Mean Steps | **203.6** | 217.6 |
| Median Steps | **149** | 168 |
| Successful Episode Mean Steps | **156.1** | 165.1 |
| Failed Episode Mean Distance | 0.0475 | **0.0452** |

---

## Results

Increasing the network size from 17,537 parameters to 67,841 parameters did **not** improve navigation performance.

Compared to DQN v4, DQN v3 achieved:

- a higher success rate
- shorter episodes on average
- fewer steps in successful navigations

DQN v4 ended slightly closer to the goal in failed episodes, but this improvement was not sufficient to increase the overall success rate.

---

## Conclusion

The experimental results suggest that the current performance limit is **not primarily caused by insufficient model capacity**.

The largest improvement during development was obtained by introducing a relative state representation:

```python
goal_dx
goal_dy
candidate_dx
candidate_dy
current_goal_distance
candidate_goal_distance
```

Increasing the network size alone did not produce additional gains.

These results indicate that future improvements are more likely to come from:

- improved state representations
- graph-based features
- improved diagnostics
- better generalization strategies

rather than larger neural networks.

---

## Next Phase: Graph-Based Diagnostics

The next development step will focus on extending the episode logger with a true graph-based distance metric:

```python
networkx.shortest_path_length(
    graph,
    final_node,
    goal_node
)
```

This will allow the project to measure how many graph edges away from the goal a failed episode terminates, instead of relying solely on coordinate differences.

### Research Question

> Is the current generalization limit caused more by the state representation than by model capacity?

The DQN v3 and DQN v4 results strongly suggest that future progress will come from better features and graph-aware information rather than larger networks.

---

## ✅ Phase 5D.7A – Random Agent Graph Diagnostics

### Objective

Establish a graph-aware baseline for navigation performance on the complete Manhattan street network.

Unlike previous evaluations, this experiment measures not only success rate, but also how far failed episodes terminate from the target node in graph space.

---

### Evaluation Setup

```text
Environment:
    Full Manhattan Street Graph

Nodes:
    4630

Edges:
    9915

Episodes:
    100

Maximum Steps:
    500

Policy:
    Random Action Selection

Start Node:
    Random

Goal Node:
    Random
```

---

### Graph Diagnostics

For each episode the following information was logged:

```text
episode
start_node
goal_node
final_node
success
steps
graph_distance
no_path
```

Results were stored in:

```text
results/random_agent_graph_diagnostics.csv
```

---

### Results

```text
Episodes            : 100
Successes           : 1
Success Rate        : 1.00%

No Path Episodes    : 61
```

Graph Distance Statistics:

```text
Count               : 39
Mean                : 34.82
Std                 : 12.52

Min                 : 0
Median              : 33
Max                 : 61
```

---

### Successful Episodes

```text
Successful Episodes : 1

Steps Required      : 481
```

Route Efficiency:

```text
A* Route Length     : 134 Nodes
Random Route Length : 481 Steps
```

This demonstrates that successful random navigation is extremely inefficient compared to graph search baselines.

---

### Observation

The random agent reached the goal only once in 100 evaluation episodes.

No-path cases occurred frequently:

```text
61%
```

Several terminal nodes appeared repeatedly in the failed episodes:

```text
171245253
3276524465
374470740
277481765
42423514
486819531
42433881
```

The repeated appearance of these nodes suggests that random exploration does not sample the Manhattan graph uniformly and tends to drift into recurring regions of the network.

---

### Conclusion

The random-agent benchmark establishes the first graph-based baseline for the Manhattan Drone Navigator project.

Key findings:

1. Random exploration is insufficient for solving arbitrary navigation tasks on the Manhattan graph.

2. Graph-distance diagnostics provide significantly more insight than coordinate-based distance metrics.

3. Failure cases tend to terminate in a small number of recurring graph regions.

4. The resulting benchmark serves as a control group for evaluating DQN-based navigation policies.

---

### Phase 5D.7B – DQN v3 Graph Diagnostics

**Status: Diagnostic implementation completed; validation ongoing.**

The trained goal-conditioned DQN v3 was evaluated on the full Manhattan graph using graph-based navigation diagnostics.

The evaluation includes:

- Success rate and final graph distance
- Directed no-path analysis
- Route efficiency against shortest paths
- Node revisit and immediate backtracking statistics
- Persistent navigation cycle detection
- Cycle length, entry step, and repetition analysis

#### Latest Evaluation Results

| Metric | Result |
| --- | ---: |
| Episodes | 100 |
| Success rate | 26% |
| Failed episodes | 74 |
| Step-limit failures | 70 |
| No-path failures | 5 |
| Persistent-cycle failures | 70 |
| Share of failures with persistent cycles | 94.59% |
| Two-step persistent cycles | 40 |
| Average cycle entry step | 52.27 |
| Average persistent cycle length | 5.14 |
| Average cycle repetitions | 159.46 |

#### Key Finding

Persistent navigation loops are a dominant observed failure mode of the deterministic DQN v3 policy. Two-step cycles are particularly common, although longer periodic paths also occur.

The results suggest that relative goal-position features support useful local navigation but do not reliably prevent cyclic behavior. This does not establish that the model has learned global graph structure.

#### Limitations and Next Steps

- Validate cycle detection against complete recorded node trajectories.
- Evaluate DQN v3 and the random-agent baseline on identical start-goal pairs.
- Use fixed evaluation scenarios for reproducible comparisons.
- Investigate cycle prevention and richer graph-state representations in subsequent experiments.

The reported statistics come from one randomly sampled evaluation run and should not be interpreted as a direct paired comparison with the random-agent baseline.

Evaluation scripts:
- `experiments/dqn_v3_graph_diagnostics.py`
- `experiments/analyze_dqn_v3_loops.py`


---

## ⬜ Phase 6 – Building Data Integration

Goal:

Introduce realistic urban constraints.

Data Sources:

- OpenStreetMap
- NYC Open Data
- GIS Datasets
- Kaggle

Planned Features:

- ⬜ Building Footprints
- ⬜ No-Fly Zones
- ⬜ Restricted Areas
- ⬜ Urban Obstacles

Target Version:

```text
v0.6.0
```

---

## ⬜ Phase 7 – 3D Drone Navigation

State Space:

```python
(node, altitude)
```

Actions:

```text
LEFT
RIGHT
FORWARD
UP
DOWN
```

Planned Features:

- ⬜ Building Heights
- ⬜ Altitude Control
- ⬜ Building Avoidance
- ⬜ Energy-Aware Routing
- ⬜ Wind Simulation

Target Version:

```text
v0.7.0
```

---

## ⬜ Phase 8 – Deep Reinforcement Learning

Goal:

Scale beyond the limits of tabular Q-Learning.

Candidates:

- DQN
- Double DQN
- PPO
- A2C

Planned Features:

- ⬜ Neural Value Approximation
- ⬜ Large State Spaces
- ⬜ Real-world Scalability

Target Version:

```text
v0.8.0
```

---

## ⬜ Phase 9 – Manhattan Drone Navigator

Final Goal:

Create a realistic urban drone navigation simulator.

Features:

- Real Manhattan Street Network
- Building Heights
- 3D Navigation
- Deep Reinforcement Learning
- Obstacle Avoidance
- Energy Optimization
- Urban Air Mobility Simulation

Target Version:

```text
v1.0.0
```

---

# Current Status

Current Version:

```text
v0.5.8
```

Completed:

```text
✅ Phase 1 – RL Fundamentals
✅ Phase 2 – Manhattan Grid World
✅ Phase 3 – Obstacle Navigation
✅ Phase 4 – Analytics
✅ Phase 5.0 – Manhattan Street Graph
✅ Phase 5A – Mini Manhattan
✅ Phase 5B – Neighborhood Manhattan
✅ Phase 5C – Large Neighborhood Manhattan
✅ Phase 5D.1 – Full Manhattan Environment
✅ Phase 5D.2 – Random Benchmark
✅ Phase 5D.3 – Full Manhattan Q-Learning
✅ Phase 5D.3A – Reproducibility Study
✅ Phase 5D.4 – Policy Evaluation
✅ Phase 5D.5A – Random Start Generalization
```

Current Focus:

```text
🚧 Phase 5D.5B – Random Goal Generalization
```

---

# Repository Structure

```text
manhattan-drone-navigator/
│
├── agents/
│   ├── random_agent.py
│   ├── q_learning_agent.py
│   └── manhattan_drone_agent.py
│
├── environments/
│   ├── grid_world.py
│   ├── manhattan_graph_env.py
│   ├── mini_manhattan_env.py
│   └── neighborhood_manhattan_env.py
│
├── experiments/
│   ├── analytics.py
│   ├── train_mini_manhattan.py
│   ├── train_neighborhood_manhattan.py
│   ├── test_full_manhattan_env.py
│   ├── random_agent_full_manhattan.py
│   ├── train_full_manhattan.py
│   ├── random_agent_benchmark.py
│   ├── policy_evaluation.py
│   ├── generalization_evaluation.py
│   └── evaluation.py
│
├── maps/
│   ├── manhattan.graphml
│   └── manhattan_graph.py
│
├── docs/
│   ├── roadmap.md
│   ├── development_log.md
│   └── architecture.md
│
├── notebooks/
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

# Technologies

- Python
- Reinforcement Learning
- Q-Learning
- OpenStreetMap
- OSMnx
- NetworkX
- NumPy
- Matplotlib

---

# Documentation

Additional project documentation is available in:

- `docs/roadmap.md`
- `docs/development_log.md`
- `docs/architecture.md`

---

# License

MIT License