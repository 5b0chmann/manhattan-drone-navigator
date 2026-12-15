# Project Roadmap

This document outlines the planned evolution of the Manhattan Drone Navigator project.

---

# Vision

Build an autonomous drone navigation system that learns how to navigate through Manhattan using Reinforcement Learning and real-world geographic data.

```text
OpenStreetMap
        +
Street Network
        +
Graph Theory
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

# Current Status

Current Version:

```text
v0.6.x
```

Current Research Phase:

```text
Phase 5D.7
Graph-Based Diagnostics
```

---

# ✅ Phase 1 – Reinforcement Learning Fundamentals

Completed Topics:

- ✅ Markov Decision Process (MDP)
- ✅ Reward Functions
- ✅ Q-Learning
- ✅ Deep Q-Network (DQN) Fundamentals
- ✅ PPO Fundamentals
- ✅ Exploration vs Exploitation

Status:

```text
Completed
```

---

# ✅ Phase 2 – Manhattan Grid World

Implemented:

- ✅ Manhattan Grid Environment
- ✅ Manhattan Distance Reward
- ✅ ASCII Rendering
- ✅ Random Agent
- ✅ Q-Learning Agent
- ✅ Q-Table
- ✅ Training Loop
- ✅ Learned Navigation Policy

Environment:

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

Status:

```text
Completed
```

---

# ✅ Phase 3 – Obstacle Navigation

Implemented:

- ✅ Static Obstacles
- ✅ Collision Detection
- ✅ Collision Penalties
- ✅ Obstacle-aware Q-Learning

Status:

```text
Completed
```

---

# ✅ Phase 4 – Analytics & Evaluation

Implemented:

- ✅ Success Rate Analysis
- ✅ Reward Analysis
- ✅ Step Analysis
- ✅ Performance Evaluation

Status:

```text
Completed
```

---

# ✅ Phase 5.0 – Real Manhattan Street Graph

Goal:

Replace the artificial Grid World with a real Manhattan street network.

Implemented:

- ✅ OpenStreetMap Integration
- ✅ OSMnx Graph Download
- ✅ GraphML Persistence
- ✅ Graph Loading
- ✅ Node Inspection
- ✅ Neighbor Inspection
- ✅ Shortest Path Calculation
- ✅ Route Visualization
- ✅ Graph Visualization
- ✅ A* Baseline

Graph Statistics:

```text
Nodes : 4630
Edges : 9915
```

Status:

```text
Completed
```

---

# ✅ Phase 5A – Mini Manhattan

Goal:

Validate Reinforcement Learning on a small real-world graph.

Implemented:

- ✅ MiniManhattanEnv
- ✅ Graph-Based Action Space
- ✅ Graph-Based State Space
- ✅ Q-Learning Pipeline

Results:

```text
Nodes          : 9
Shortest Route : 3 Nodes
Success Rate   : 95.8 %
```

Status:

```text
Completed
```

---

# ✅ Phase 5B – Neighborhood Manhattan

Goal:

Scale Reinforcement Learning to a larger graph environment.

Implemented:

- ✅ NeighborhoodManhattanEnv
- ✅ Training Pipeline
- ✅ Performance Evaluation
- ✅ Graph-Based Navigation

Results:

```text
Nodes          : 24
Shortest Route : 9 Nodes
Success Rate   : 97.9 %
```

Status:

```text
Completed
```

---

# ✅ Phase 5C – Large Neighborhood Manhattan

Goal:

Investigate the scalability limits of tabular Q-Learning.

Results:

```text
Nodes          : 127
Shortest Route : 11 Nodes
Success Rate   : ~4 %
Random Agent   : ~2 %
```

Key Finding:

```text
Tabular Q-Learning does not scale
effectively to larger graph environments.
```

Status:

```text
Completed
```

---

# ✅ Phase 5D – Full Manhattan Deep Reinforcement Learning

Goal:

Train a Deep Reinforcement Learning agent on the complete Manhattan street graph.

Implemented:

- ✅ Full Manhattan RL Environment
- ✅ ManhattanGraphEnv
- ✅ Deep Q-Network Training Pipeline
- ✅ Model Persistence
- ✅ Episode Logging
- ✅ Evaluation Framework

Environment:

```text
Full Manhattan
Nodes : 4630
Edges : 9915
```

Status:

```text
Completed
```

---

# ✅ Phase 5D.5 – Goal-Conditioned Navigation

Goal:

Teach an agent to navigate between arbitrary start-goal pairs rather than a single fixed destination.

Implemented:

- ✅ Goal-Conditioned State Representation
- ✅ Dynamic Start/Goal Sampling
- ✅ DQN Training Pipeline
- ✅ Evaluation Framework

Relative State Features:

```python
goal_dx
goal_dy

candidate_dx
candidate_dy

current_goal_distance
candidate_goal_distance
```

Key Result:

```text
< 1 %
↓
65.7 %

Training Success Rate
```

Status:

```text
Completed
```

---

# ✅ Phase 5D.6 – DQN Capacity Study

Goal:

Determine whether larger neural networks improve navigation performance.

---

## DQN v3

Architecture:

```text
6 → 128 → 128 → 1
```

Parameters:

```text
17,537
```

Training Result:

```text
Success Rate: 65.7 %
```

---

## DQN v4

Architecture:

```text
6 → 256 → 256 → 1
```

Parameters:

```text
67,841
```

Training Result:

```text
Success Rate: 60.9 %
```

---

### Key Finding

Increasing model capacity did not improve navigation performance.

The results suggest that state representation and generalization are currently more important than network size.

Status:

```text
Completed
```

---

# 🚧 Phase 5D.7 – Graph-Based Diagnostics

Goal:

Analyze navigation failures using graph-aware metrics.

---

## ✅ Phase 5D.7A – Random Agent Baseline

Completed:

- ✅ Graph distance logging
- ✅ Episode-level diagnostics
- ✅ CSV export
- ✅ Random-agent benchmark

Results:

```text
Episodes            : 100
Successes           : 1
Success Rate        : 1%

Average Graph Distance : 34.82
Median Graph Distance  : 33

No Path Episodes       : 61
```

Key Finding:

```text
Random exploration repeatedly
terminates in a small number of
graph regions.
```

Status:

```text
Completed
```

---

## 🚧 Phase 5D.7B – DQN v3 Graph Diagnostics

Goal:

Apply the same graph-based diagnostics pipeline to the trained DQN v3 agent.

Research Questions:

```text
Does the DQN learn meaningful
graph navigation behavior?
```

```text
How much closer does DQN v3
finish relative to a random agent?
```

Planned Metrics:

- Success Rate
- Graph Distance
- Failure Distribution
- No-Path Analysis
- Route Efficiency

Status:

```text
In Progress
```

---

# ⬜ Phase 6 – Urban Environment Modeling

Goal:

Introduce realistic urban constraints.

Planned Features:

- ⬜ Building Footprints
- ⬜ Building Heights
- ⬜ No-Fly Zones
- ⬜ Restricted Areas
- ⬜ Urban Obstacles

Status:

```text
Planned
```

---

# ⬜ Phase 7 – 3D Navigation

Goal:

Extend navigation from a 2D street graph to 3D urban airspace.

State:

```python
(node, altitude)
```

Actions:

```text
NORTH
SOUTH
EAST
WEST
UP
DOWN
```

Planned Features:

- ⬜ Altitude Control
- ⬜ Building Avoidance
- ⬜ Energy-Aware Routing
- ⬜ Wind Simulation

Status:

```text
Planned
```

---

# ⬜ Phase 8 – Advanced Deep Reinforcement Learning

Goal:

Move beyond the current DQN baseline.

Candidates:

- ⬜ Double DQN
- ⬜ Dueling DQN
- ⬜ PPO
- ⬜ A2C
- ⬜ Policy Gradient Methods

Research Questions:

```text
Can advanced RL algorithms
improve generalization on
large urban graphs?
```

Status:

```text
Planned
```

---

# ⬜ Phase 9 – Manhattan Drone Navigator

Final Goal:

Create a realistic urban drone navigation simulator.

Features:

- ⬜ Real Manhattan Graph
- ⬜ Building Data
- ⬜ Building Heights
- ⬜ 3D Navigation
- ⬜ Advanced Deep RL
- ⬜ Obstacle Avoidance
- ⬜ Energy Optimization
- ⬜ Urban Air Mobility Simulation

Status:

```text
Future Vision
```

---

# Stretch Goals

Potential future extensions:

- Multi-Agent Systems
- Multiple Drones
- Dynamic Weather
- Air Traffic Management
- Delivery Optimization
- Graph Neural Networks (GNNs)
- GIS Data Fusion
- Real-Time Navigation Experiments

---

# Current Project Status

```text
✅ Phase 1 – RL Fundamentals
✅ Phase 2 – Manhattan Grid World
✅ Phase 3 – Obstacle Navigation
✅ Phase 4 – Analytics

✅ Phase 5.0 – Manhattan Graph
✅ Phase 5A – Mini Manhattan
✅ Phase 5B – Neighborhood Manhattan
✅ Phase 5C – Large Neighborhood Manhattan

✅ Phase 5D – Full Manhattan Deep RL
✅ Phase 5D.5 – Goal-Conditioned Navigation
✅ Phase 5D.6 – DQN Capacity Study

🚧 Phase 5D.7 – Graph-Based Diagnostics

⬜ Phase 6 – Urban Environment Modeling
⬜ Phase 7 – 3D Navigation
⬜ Phase 8 – Advanced Deep RL
⬜ Phase 9 – Manhattan Drone Navigator
```