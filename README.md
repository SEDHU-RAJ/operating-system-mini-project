# Banker's Algorithm for Deadlock Avoidance

## Overview

This project implements the **Banker's Algorithm**, a resource allocation and deadlock avoidance algorithm for operating systems. It demonstrates how an operating system can safely allocate resources to processes while preventing deadlock situations.

## Topics Covered

1. **Resource Allocation Simulation** - Simulates the allocation of resources to multiple processes
2. **Safe State Checking** - Validates whether the system is in a safe state after each resource request

## Project Structure

```
operating-system-mini-project/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── bankers_algorithm.py               # Core Banker's Algorithm implementation
├── resource_manager.py                # Resource allocation management
├── safe_state_checker.py              # Safe state detection and verification
├── process_simulator.py               # Process simulation and demonstration
├── test_cases.py                      # Test cases and validation
└── demo.py                            # Interactive demo
```

## Key Concepts

### Banker's Algorithm

The Banker's Algorithm is a resource allocation and deadlock-avoidance algorithm. It works by:

1. **Tracking** available and allocated resources
2. **Simulating** resource allocations
3. **Checking** if the new state is safe
4. **Allowing** or denying the request based on safety

### Safe State

A system state is considered SAFE if there exists a sequence of processes that can complete execution without causing a deadlock.

### Components

- **Available**: Vector representing free resources
- **Maximum**: Maximum resources needed by each process
- **Allocated**: Currently allocated resources to each process
- **Need**: Remaining resources needed by each process (Maximum - Allocated)

## How to Run

### Basic Usage

```bash
python demo.py
```

### Run Test Cases

```bash
python test_cases.py
```

### Run Process Simulation

```bash
python process_simulator.py
```

## Algorithm Steps

1. **Request Processing**
   - Check if request ≤ need[i]
   - Check if request ≤ available
   - Simulate allocation
   - Check if resulting state is safe
   - If safe, grant; otherwise, deny

2. **Safety Check**
   - Create work vector = available
   - Create finish vector (all false)
   - Find process where need ≤ work
   - If found, mark finish[i] = true, update work
   - Repeat until all processes are finished or deadlock detected

## Example Output

```
Initial State:
Available: [10, 5, 7]

Process 0 requests [0, 1, 0]
Check: Need <= Requested? [4, 3, 3] <= [0, 1, 0]? No - Request denied!

Process 1 requests [2, 0, 0]
State after allocation would be Safe: Yes
Resource allocated!

Current Available: [3, 3, 2]
```

## Features

- ✓ Multi-process resource allocation
- ✓ Multiple resource types
- ✓ Real-time safe state verification
- ✓ Request grant/deny decision making
- ✓ Process completion and resource release
- ✓ Interactive demonstration
- ✓ Comprehensive test cases

## Dependencies

- Python 3.7+
- No external libraries required for core implementation

## Learning Outcomes

By studying this project, you'll understand:

- How deadlocks occur in resource allocation
- Why preemptive algorithms like Banker's Algorithm are needed
- How to verify system safety
- Process states and transitions
- Resource management in operating systems

## References

- Silberschatz, Galvin, Gagne - Operating System Concepts
- Banker's Algorithm - Dijkstra, 1965
