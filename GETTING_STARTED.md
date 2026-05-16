# Getting Started with Banker's Algorithm Project

## Quick Start

### Running the Interactive Demo

```bash
python demo.py
```

### Running Test Cases

```bash
python test_cases.py
```

## Project Files Overview

### Core Implementation Files

#### 1. **bankers_algorithm.py**

The core implementation of the Banker's Algorithm.

**Key Classes:**

- `BankersAlgorithm`: Main implementation

**Key Methods:**

- `is_safe()`: Check if system is in safe state
- `request_resources()`: Handle resource requests
- `release_resources()`: Handle resource release
- `get_system_state()`: Get current state
- `print_state()`: Display system state

**Example Usage:**

```python
from bankers_algorithm import BankersAlgorithm

num_processes = 3
num_resources = 2
available = [3, 3]
maximum = [
    [9, 3],
    [2, 2],
    [8, 5]
]

banker = BankersAlgorithm(num_processes, num_resources, available, maximum)

# Check if safe
is_safe, safe_sequence = banker.is_safe()
print(f"Safe: {is_safe}, Sequence: {safe_sequence}")

# Request resources
granted, message = banker.request_resources(0, [0, 1])
print(message)

# Release resources
banker.release_resources(0, [1, 2])
```

#### 2. **resource_manager.py**

High-level resource management interface.

**Key Classes:**

- `ResourceManager`: Manages processes and resources
- `ProcessState`: Enumeration for process states

**Key Methods:**

- `initialize_processes()`: Set up processes
- `request_resources()`: Request allocation
- `release_resources()`: Release all resources
- `process_waiting_queue()`: Process queued requests
- `check_system_safety()`: Check safety
- `get_performance_metrics()`: Get system metrics

**Example Usage:**

```python
from resource_manager import ResourceManager

manager = ResourceManager(3, 2, [5, 5], [[7, 5], [3, 3], [9, 2]])
manager.initialize_processes()

granted, msg = manager.request_resources(0, [1, 0])
print(msg)

manager.print_system_status()
```

#### 3. **safe_state_checker.py**

Detailed safe state verification and analysis.

**Key Classes:**

- `SafeStateChecker`: Static utility class for safety checks

**Key Methods:**

- `is_safe()`: Check safety and get sequence
- `get_deadlock_info()`: Get deadlock information
- `simulate_allocation()`: Simulate allocations
- `print_safe_sequence_details()`: Print detailed analysis
- `print_deadlock_info()`: Print deadlock info
- `print_allocation_simulation()`: Print simulation results

**Example Usage:**

```python
from safe_state_checker import SafeStateChecker

available = [3, 3, 2]
maximum = [[7, 5, 3], [3, 2, 2], [9, 0, 2]]
allocated = [[0, 1, 0], [2, 0, 0], [3, 0, 2]]

is_safe, seq, analysis = SafeStateChecker.is_safe(available, maximum, allocated)
SafeStateChecker.print_safe_sequence_details(analysis)
```

#### 4. **process_simulator.py**

Process execution simulation.

**Key Classes:**

- `ProcessSimulator`: Simulates process execution

**Key Methods:**

- `run_scenario()`: Run predefined scenario
- `interactive_scenario()`: Run interactive scenario

**Example Usage:**

```python
from process_simulator import ProcessSimulator

simulator = ProcessSimulator(3, 2, [5, 5], [[7, 5], [3, 3], [9, 2]])

events = [
    {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
    {'type': 'release', 'process_id': 0},
]

simulator.run_scenario("Test Scenario", events)
```

### Testing & Demo Files

#### 5. **test_cases.py**

Comprehensive test suite with 9 tests:

1. **Simple Safe State Detection** - Basic safe state verification
2. **Unsafe State Detection** - Detecting unsafe/deadlock states
3. **Resource Request Granted** - Valid request handling
4. **Resource Request Denied** - Request rejection
5. **Resource Release** - Resource release and reallocation
6. **Safe State Checker Utility** - Testing safety checker
7. **Allocation Simulation** - Simulating allocations
8. **Deadlock Detection** - Detecting deadlocks
9. **Predefined Scenario** - Complete scenario execution

**Run all tests:**

```bash
python test_cases.py
```

#### 6. **demo.py**

Interactive demonstration with 7 demos:

1. **Simple Resource Allocation Example** - Basic example
2. **Safe Allocation Scenario** - Safe scenario demo
3. **Unsafe Allocation Scenario** - Unsafe scenario demo
4. **Detailed Safety Analysis** - Deep analysis demo
5. **Allocation Decision Making** - Request decision demo
6. **Deadlock Detection Example** - Deadlock demo
7. **Interactive Resource Manager** - Interactive mode

**Run interactive demo:**

```bash
python demo.py
```

## Algorithm Explanation

### How Banker's Algorithm Works

1. **Resource Representation**
   - Available: Resources available for allocation
   - Maximum: Max resources each process needs
   - Allocated: Currently allocated to each process
   - Need: Still needed by each process (Max - Allocated)

2. **Request Handling**
   - Check if request ≤ need
   - Check if request ≤ available
   - Tentatively allocate
   - Check if resulting state is safe
   - Grant if safe, deny otherwise

3. **Safety Check**
   - Create work vector = available
   - Create finish vector (all false)
   - Find process where need ≤ work
   - If found, update work and mark finish
   - If all can finish, state is safe

### Safe State Definition

A state is **SAFE** if there exists a sequence of processes that can complete execution without causing deadlock.

### Unsafe State Definition

A state is **UNSAFE** if no such sequence exists - deadlock is possible.

## Example Output

### Safe State

```
Is Safe: True
Safe Sequence: [1, 3, 4, 2, 0]
```

### Unsafe State

```
Is Safe: False
⚠ System in UNSAFE state - DEADLOCK DETECTED!
```

## Common Use Cases

### 1. Verify Initial System Safety

```python
banker = BankersAlgorithm(3, 2, [5, 5], [[7, 5], [3, 3], [9, 2]])
is_safe, seq = banker.is_safe()
if is_safe:
    print(f"System is safe! Safe sequence: {seq}")
```

### 2. Handle Resource Request

```python
granted, message = banker.request_resources(0, [1, 0])
if granted:
    print("Request granted and allocated")
else:
    print("Request denied - would cause unsafe state")
```

### 3. Simulate Complete Scenario

```python
simulator = ProcessSimulator(3, 2, [5, 5], [[7, 5], [3, 3], [9, 2]])
events = [
    {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
    {'type': 'release', 'process_id': 0},
]
simulator.run_scenario("My Scenario", events)
```

## Performance Considerations

- **Time Complexity**: O(n² × m) where n is processes, m is resource types
- **Space Complexity**: O(n × m) for matrices
- **Suitable for**: Small to medium systems (typically n < 100, m < 10)

## Limitations

1. Requires knowing maximum needs in advance
2. Not preemptive (doesn't forcefully take back resources)
3. Can be conservative (may deny safe requests)
4. Suitable for systems with static or near-static resource needs

## References

- Dijkstra, E. W. (1965). "Solution of a problem in concurrent programming control"
- Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). "Operating System Concepts"

## Troubleshooting

### Common Issues

**Q: My request keeps getting denied**

- A: The system would become unsafe. Try smaller requests or wait for resources to be released.

**Q: How do I know which processes are blocked?**

- A: Use `resource_manager.get_deadlocked_processes()` or check the waiting queue.

**Q: Can I run this on large systems?**

- A: Banker's Algorithm is designed for small to medium systems. For large systems, consider other approaches.

## Tips for Learning

1. Start with Demo 1 to understand basic concepts
2. Progress to Demo 2-3 to see safe vs unsafe scenarios
3. Use Demo 4 for detailed analysis of decision making
4. Run test cases to verify implementation
5. Try Demo 7 interactive mode to experiment
6. Modify parameters in code and re-run to see effects

## Contact & Support

For questions about the implementation, refer to the code comments and docstrings.

---

Happy Learning! 🎓
