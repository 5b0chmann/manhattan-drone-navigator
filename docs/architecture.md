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

### Effective Improvements

```text
Absolute Coordinates
        ↓
Relative State Representation
        ↓
Major Performance Increase
```

Result:

```text
< 1 %
↓
65.7 %
```

---

### Ineffective Improvements

```text
17,537 Parameters
        ↓
67,841 Parameters
```

Result:

```text
65.7 %
↓
60.9 %
```

Conclusion:

```text
Feature engineering currently
has a larger impact than
network scaling.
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