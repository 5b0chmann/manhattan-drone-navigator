# Development Log

This document records the major development milestones of the Manhattan Drone Navigator project.

---

# Project Overview

Manhattan Drone Navigator is a Reinforcement Learning project focused on autonomous drone navigation in urban environments.

The long-term vision is to teach a drone how to navigate through Manhattan using:

- OpenStreetMap
- Graph Theory
- Reinforcement Learning
- Building Data
- Building Heights
- 3D Airspace Simulation

The project started as a simple Grid World and has evolved into a graph-based navigation system operating on a real Manhattan street network. 

---

# v0.1.0 – Initial Grid World Environment

Release Date: November 2026

## Objective

Build the first navigation environment and establish the Reinforcement Learning foundation.

## Completed Features

### Manhattan Grid World

State:

```python
(x, y)
```

Goal:

```python
(width - 1, height - 1)
```

Actions:

```text
NORTH
SOUTH
EAST
WEST
```

### Manhattan Distance Reward

```python
reward = old_distance - new_distance
```

### Goal State

```python
done = self.agent_position == self.goal
reward += 100
```

### Environment Rendering

ASCII visualization implemented.

## Lessons Learned

- Environment design is the foundation of Reinforcement Learning.
- Reward shaping strongly influences agent behavior.
- Simple environments are effective learning platforms.

---

# v0.2.0 – Tabular Q-Learning

Release Date: November 2026

## Objective

Replace random navigation with a learning-based agent.

## Completed Features

### Random Agent

Baseline implementation:

```python
random.choice(actions)
```

### Q-Learning Agent

Implemented:

- Q-table
- Learning rate
- Discount factor
- Epsilon-greedy exploration

### Training Pipeline

```python
episodes = 1000
max_steps = 100
```

## Results

The agent successfully learned the optimal Manhattan path.

## Lessons Learned

- Q-Learning converges rapidly in deterministic environments.
- Exploration is essential for discovering optimal policies.
- Reward engineering is as important as the learning algorithm.

---

# v0.3.0 – Obstacle Navigation

Release Date: November 2026

## Objective

Introduce environmental constraints and route planning.

## Completed Features

- Static obstacles
- Collision detection
- Collision penalties
- Obstacle-aware Q-Learning

## Results

✅ Agent learned obstacle avoidance.

✅ Agent still converged to optimal routes.

## Lessons Learned

- Environmental constraints alter learned policies.
- Penalty-based rewards effectively discourage unwanted behavior.
- Q-Learning adapts well to moderate environment complexity.

---

# v0.4.0 – Environment Analytics

Release Date: November 2026

## Objective

Introduce quantitative performance evaluation.

## Implemented Analytics

- Success Rate
- Average Reward
- Average Steps
- Best/Worst Reward
- Best/Worst Step Count

## Results

```text
Success Rate  : 100.00%
Average Reward: 117.72
Average Steps : 20.42

Best Reward   : 118
Worst Reward  : 78

Best Steps    : 18
Worst Steps   : 74
```

## Lessons Learned

- Success Rate alone is insufficient.
- Average Reward reveals policy quality.
- Step counts measure route efficiency.
- Quantitative evaluation is essential before scaling.

---

# v0.5.0 – Real Manhattan Street Network

Release Date: November 2026

## Objective

Transition from artificial Grid Worlds to a real-world street network.

## Completed Features

### OpenStreetMap Integration

Downloaded Manhattan using OSMnx.

Graph Statistics:

```text
Nodes : 4630
Edges : 9915
```

### GraphML Persistence

```text
maps/manhattan.graphml
```

### Graph Analysis

Implemented:

- Node inspection
- Neighbor inspection
- Shortest-path analysis
- Graph visualization
- Route visualization
- A* baseline

### A* Reference Route

```text
Path Length  : 134 Nodes
Route Length : 10332.86 meters
Goal Reached : True
```

## Results

✅ Real Manhattan street network successfully integrated. 

---

# v0.5.1 – Full Manhattan Q-Learning

Release Date: November 2026

## Objective

Scale tabular Q-Learning to the complete Manhattan graph.

## Environment

```text
Nodes : 4630
Edges : 9915
```

## Results

```text
Episodes      : 5000
Success Rate  : 95.00%
Q-Table Entries : 4683
```

## Reproducibility Study

Independent runs achieved:

```text
Run 1 : 94.57%
Run 2 : 95.77%
```

## Policy Evaluation

Best learned policy:

```text
Success Rate        : 100%
Distance Difference : 5.78% vs A*
```

## Conclusion

Tabular Q-Learning successfully scaled to the complete Manhattan street graph.

---

# v0.5.2 – Generalization Experiments

Release Date: November 2026

## Random Start Generalization

### Setup

```text
Random Start
Fixed Goal
```

### Results

```text
Success Rate : 86%
```

### Finding

The learned policy generalized successfully across new start locations.

---

## Random Goal Generalization

### Setup

```text
Random Start
Random Goal
```

### Results

```text
Success Rate : 1%
```

### Finding

The learned policy was highly goal-dependent.

The Q-table learned:

```text
State → Action
```

instead of:

```text
(State, Goal) → Action
```

## Conclusion

Goal-conditioned learning became necessary.

---

# v0.6.0 – Goal-Conditioned Deep Q-Learning

Release Date: December 2026

## Objective

Transition from tabular methods to Deep Reinforcement Learning.

---

## ManhattanGraphEnv

Implemented a graph-based RL environment operating on the complete Manhattan street network. 

---

## Goal-Conditioned Navigation

The goal was explicitly incorporated into the state representation.

---

## Relative State Representation

Implemented:

```python
goal_dx
goal_dy

candidate_dx
candidate_dy

current_goal_distance
candidate_goal_distance
```

This replaced absolute-coordinate encoding.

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

Results:

```text
65.7%
```

The learning curve converged after approximately 600 episodes. 

---

# v0.6.1 – DQN Capacity Study

Release Date: December 2026

## Objective

Evaluate whether larger neural networks improve navigation performance.

---

## DQN v3

```text
6 → 128 → 128 → 1

17,537 Parameters

Success Rate:
65.7%
```

---

## DQN v4

```text
6 → 256 → 256 → 1

67,841 Parameters

Success Rate:
60.9%
```

---

## Key Finding

Increasing model capacity did not improve navigation performance.

### Conclusion

```text
Feature Engineering
>
Network Scaling
```

The state representation currently has a larger impact on performance than model size.

---

# v0.6.2 – Graph-Based Diagnostics

Release Date: December 2026

## Objective

Move beyond coordinate-based metrics and analyze failures directly in graph space.

---

## Random Agent Baseline

Evaluation:

```text
Episodes      : 100
Successes     : 1
Success Rate  : 1%
```

Graph Diagnostics:

```text
Mean Graph Distance : 34.82
Median Distance     : 33

No Path Episodes    : 61
```

### Successful Random Episode

```text
Steps Required : 481
```

A* Reference:

```text
134 Nodes
```

---

## Key Finding

Several terminal nodes appeared repeatedly:

```text
171245253
3276524465
374470740
277481765
42423514
486819531
42433881
```

Random exploration repeatedly converged to a small number of graph regions.

---

## Lessons Learned

- Graph-distance diagnostics are more informative than coordinate-distance metrics.
- Random exploration performs poorly on the Manhattan graph.
- Failure analysis provides valuable insight beyond success rate alone.
- The random-agent baseline establishes a control group for future DQN diagnostics.

---

## Current Research Direction

### Phase 5D.7B – DQN Graph Diagnostics

Research Question:

> Does the DQN learn meaningful graph navigation behavior on the Manhattan street network, or does it primarily learn local navigation heuristics?

Upcoming comparison:

```text
Random Agent
vs
DQN v3

Success Rate
Graph Distance
Failure Distribution
No-Path Analysis
```

---

# Long-Term Vision

Build a realistic Reinforcement Learning environment for autonomous urban drone navigation using:

```text
OpenStreetMap
        +
Street Network
        +
Building Data
        +
Building Heights
        +
3D Airspace
        +
Deep Reinforcement Learning
        =
Manhattan Drone Navigator
```