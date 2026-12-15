# System Architecture

## Project Evolution

```text
Manhattan Distance
        ↓
Grid World
        ↓
Random Agent
        ↓
Tabular Q-Learning
        ↓
Obstacle Navigation
        ↓
Analytics & Evaluation
        ↓
OpenStreetMap Integration
        ↓
Real Manhattan Graph
        ↓
Mini Manhattan
        ↓
Neighborhood Manhattan
        ↓
Large Neighborhood Manhattan
        ↓
Full Manhattan Graph
        ↓
Deep Q-Network (DQN)
        ↓
Goal-Conditioned Navigation
        ↓
Relative State Representation
        ↓
Graph-Based Diagnostics
        ↓
Building Data Integration
        ↓
3D Urban Airspace
        ↓
Manhattan Drone Navigator
```

---

## Current Architecture

```text
OpenStreetMap
        ↓
OSMnx
        ↓
NetworkX MultiDiGraph
        ↓
GraphML Persistence
        ↓
ManhattanGraphEnv
        ↓
Random Start / Goal Sampling
        ↓
Goal-Conditioned State Representation
        ↓
Deep Q-Network
        ↓
Episode Diagnostics
        ↓
Graph-Based Diagnostics
        ↓
Evaluation Pipeline
```

---

## Current State Representation

```python
goal_dx
goal_dy

candidate_dx
candidate_dy

current_goal_distance
candidate_goal_distance
```

Purpose:

```text
Generalize navigation across
arbitrary start-goal pairs.
```

---

## Current DQN Architecture

### DQN v3

```text
6 → 128 → 128 → 1
```

Parameters:

```text
17,537
```

Training Success Rate:

```text
65.7 %
```

---

### DQN v4

```text
6 → 256 → 256 → 1
```

Parameters:

```text
67,841
```

Training Success Rate:

```text
60.9 %
```

Result:

```text
Increasing model capacity did
not improve navigation performance.
```

---

## Current Findings

---

## Graph-Based Diagnostics

### Random Agent Baseline

A graph-aware diagnostic pipeline was introduced to analyze failure behavior on the full Manhattan street network.

Metrics:

```text
Success Rate
Graph Distance
Failure Distribution
No Path Analysis
```

Random Agent Results:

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
terminates in a small number
of graph regions.
```

Frequently observed terminal nodes:

```text
171245253
3276524465
374470740
277481765
42423514
486819531
42433881
```

The graph-diagnostic pipeline now provides a baseline for comparing future DQN policies.

---

## Baseline Architecture

### Random Agent Diagnostics

```text
Random Start
        ↓
Random Goal
        ↓
Random Policy
        ↓
Graph Diagnostics
        ↓
CSV Logging
```

Results:

```text
Success Rate : 1 %

Average Graph Distance : 34.82

No Path Episodes : 61
```

Purpose:

```text
Provide a graph-based baseline
for comparison with DQN agents.
```

---

## Next Architecture

```text
OpenStreetMap
        ↓
OSMnx
        ↓
NetworkX Graph
        ↓
ManhattanGraphEnv
        ↓
Goal-Conditioned RL
        ↓
Graph-Based Diagnostics
        ✅
        ↓
DQN v3 Diagnostics
        ↓
Structure Learning Experiments
        ↓
Building Integration
        ↓
3D Navigation
        ↓
Advanced Deep RL
```

---

## Long-Term Architecture

```text
OpenStreetMap
        ↓
Street Network
        ↓
Building Data
        ↓
Building Heights
        ↓
3D Airspace Model
        ↓
Deep Reinforcement Learning
        ↓
Urban Drone Navigation
        ↓
Manhattan Drone Navigator
```

---

## Emerging Research Question

Current evidence suggests that navigation performance is limited more by representation quality than by model size.

Key observations:

```text
Relative State Representation
< 1 %
↓
65.7 %

DQN Scaling
65.7 %
↓
60.9 %
```

This raises a new research question:

```text
Does the agent learn the structure
of the Manhattan graph or only
local navigation heuristics?
```

This question motivates future structure-learning experiments and potential graph-neural-network approaches.

Future Experiment:

```text
Can an RL agent learn the
topology of the Manhattan graph,
or does it only learn local
navigation heuristics?
```