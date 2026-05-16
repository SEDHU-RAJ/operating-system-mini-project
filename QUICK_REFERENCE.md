# Banker's Algorithm - Quick Reference & Cheat Sheet

## ⚡ Quick Command Reference

### Run Interactive Demo

```bash
python demo.py
```

### Run All Tests

```bash
python test_cases.py
```

### Python Quick Usage

```python
from bankers_algorithm import BankersAlgorithm

# Initialize
banker = BankersAlgorithm(3, 2, [3, 3], [[7, 5], [3, 2], [9, 0]])

# Check safety
is_safe, seq = banker.is_safe()

# Request resources
granted, msg = banker.request_resources(0, [2, 1])

# Release resources
banker.release_resources(0, [1, 0])
```

---

## 📋 Core Algorithm Steps

### Step 1: Check Resource Request

```
if request > need[process]:
    ERROR: Request exceeds need
if request > available:
    ERROR: Insufficient resources
```

### Step 2: Tentatively Allocate

```
available -= request
allocated[process] += request
need[process] -= request
```

### Step 3: Check Safety

```
if system is SAFE after allocation:
    GRANT request (keep changes)
else:
    DENY request (rollback changes)
```

### Step 4: Safety Check Algorithm

```
work = available.copy()
finish = [False] * n

while True:
    find process i where finish[i]==False and need[i]<=work
    if found:
        work += allocated[i]
        finish[i] = True
    else:
        break

if all finish[i]==True:
    SAFE
else:
    UNSAFE
```

---

## 🔑 Key Data Structures

```python
# 1D Arrays
available[m]          # Free resources of each type

# 2D Arrays (n × m)
maximum[n][m]         # Max resources needed
allocated[n][m]       # Currently allocated
need[n][m]            # Still needed (= maximum - allocated)

# Temporary
work[m]               # Used in safety check
finish[n]             # Process completion status
safe_sequence[n]      # Order of process completion
```

---

## 📊 State Examples

### Safe State Example

```
Process 0: Need [2,3] > Available [1,0]? NO - Can't complete
Process 1: Need [1,2] > Available [1,0]? NO - Can't complete
Process 2: Need [3,0] > Available [1,0]? YES - Can't complete

... but if we find one that CAN complete and release resources,
eventually all can complete → SAFE
```

### Unsafe State Example

```
Process 0: Need [2,0], Allocated [3,2]
Process 1: Need [1,0], Allocated [2,2]
Process 2: Need [3,2], Allocated [0,0]
Available: [0,0]

No process can complete - DEADLOCK POSSIBLE → UNSAFE
```

---

## 🎯 Decision Matrix

| Condition               | Action        |
| ----------------------- | ------------- |
| request > need[i]       | ❌ ERROR      |
| request > available     | ⏳ WAIT/QUEUE |
| Safe after allocation   | ✅ GRANT      |
| Unsafe after allocation | ❌ DENY       |

---

## 💻 Common Code Patterns

### Pattern 1: Initialize System

```python
from bankers_algorithm import BankersAlgorithm

num_processes = 5
num_resources = 3
available = [10, 5, 7]
maximum = [[7,5,3], [3,2,2], [9,0,2], [2,2,2], [4,3,3]]

banker = BankersAlgorithm(num_processes, num_resources,
                          available, maximum)
```

### Pattern 2: Use Resource Manager

```python
from resource_manager import ResourceManager

manager = ResourceManager(num_processes, num_resources,
                         available, maximum)
manager.initialize_processes()

granted, msg = manager.request_resources(process_id, request)
manager.print_system_status()
```

### Pattern 3: Run Scenario

```python
from process_simulator import ProcessSimulator

simulator = ProcessSimulator(np, nr, available, maximum)

events = [
    {'type': 'request', 'process_id': 0, 'resources': [1,0,0]},
    {'type': 'release', 'process_id': 0},
]

simulator.run_scenario("My Test", events)
```

### Pattern 4: Analyze Safety

```python
from safe_state_checker import SafeStateChecker

is_safe, seq, analysis = SafeStateChecker.is_safe(
    available, maximum, allocated
)
SafeStateChecker.print_safe_sequence_details(analysis)
```

---

## 🐛 Debugging Tips

### Tip 1: Check System State

```python
banker.print_state("Current State")
# Shows: Available, Process allocations, Needs
```

### Tip 2: Verify Safety Manually

```python
is_safe, safe_seq = banker.is_safe()
print(f"Safe: {is_safe}, Sequence: {safe_seq}")
```

### Tip 3: Simulate Before Allocating

```python
result = SafeStateChecker.simulate_allocation(
    available, maximum, allocated, process_id, request
)
# Shows what would happen
```

### Tip 4: Check Request Details

```python
process_info = banker.get_process_info(process_id)
print(f"Process {process_id}:")
print(f"  Allocated: {process_info['allocated']}")
print(f"  Need: {process_info['need']}")
print(f"  Maximum: {process_info['maximum']}")
```

---

## ⚠️ Common Mistakes

| Mistake                 | ❌ Wrong                 | ✅ Correct             |
| ----------------------- | ------------------------ | ---------------------- |
| Forgetting bounds check | Grant any request        | Check request ≤ need   |
| Not checking safety     | Allocate immediately     | Run safety check first |
| Wrong vector size       | [1, 2] for 3 resources   | [1, 2, 0]              |
| Invalid process ID      | Use any number           | Use 0 to n-1           |
| Not releasing           | Processes keep resources | Release when done      |

---

## 📈 Performance Indicators

| Metric               | Good   | Bad            |
| -------------------- | ------ | -------------- |
| Completion Rate      | > 80%  | < 50%          |
| Waiting Requests     | < 10%  | > 30%          |
| Resource Utilization | 70-90% | < 20% or > 95% |
| Safe States          | Always | Rarely         |
| Denied Requests      | < 20%  | > 50%          |

---

## 🎓 Study Questions

1. What makes a state "safe"?
   - Answer: When a sequence exists where all processes can complete

2. When is a request denied?
   - Answer: When it would make the system unsafe

3. What's the time complexity?
   - Answer: O(n²m) for safety check

4. Can Banker's work without knowing maximum needs?
   - Answer: No, maximum must be known in advance

5. Is preemption required?
   - Answer: No, resources aren't forcefully taken

6. What happens if request > available?
   - Answer: Request is queued/denied until resources free up

7. How many safe sequences can exist?
   - Answer: One or more (multiple if valid orderings possible)

8. Can the algorithm prevent all deadlocks?
   - Answer: Yes, if used correctly for known fixed resources

---

## 🔗 Import Quick Reference

```python
# Core Algorithm
from bankers_algorithm import BankersAlgorithm

# Resource Management
from resource_manager import ResourceManager, ProcessState

# Safety Analysis
from safe_state_checker import SafeStateChecker

# Simulation
from process_simulator import ProcessSimulator

# Scenarios
from examples_scenarios import (
    SCENARIO_2_CLASSIC,
    SCENARIO_4_CONTENTION,
    ALL_SCENARIOS
)
```

---

## 📊 Matrix Operations Cheat Sheet

### Vector Comparison

```python
# Check if vector X <= vector Y
all(x <= y for x, y in zip(X, Y))

# In code
X = [2, 1, 0]
Y = [3, 3, 2]
result = all(X[i] <= Y[i] for i in range(len(X)))  # True
```

### Vector Addition

```python
# X + Y
X = [2, 1, 0]
Y = [3, 3, 2]
result = [X[i] + Y[i] for i in range(len(X))]  # [5, 4, 2]
```

### Vector Subtraction

```python
# X - Y
X = [5, 4, 2]
Y = [3, 3, 2]
result = [X[i] - Y[i] for i in range(len(X))]  # [2, 1, 0]
```

---

## 🎬 Demo Quick Navigation

| Demo # | Name                | Focus               | Use When             |
| ------ | ------------------- | ------------------- | -------------------- |
| 1      | Simple Allocation   | Basics              | Learning concepts    |
| 2      | Safe Scenario       | Safe states         | Understanding safety |
| 3      | Unsafe Scenario     | Deadlock prevention | Seeing denials       |
| 4      | Safety Analysis     | Detailed analysis   | Deep dive            |
| 5      | Allocation Decision | Request logic       | Decision making      |
| 6      | Deadlock Detection  | Unsafe states       | Deadlock study       |
| 7      | Interactive         | Custom scenarios    | Experimentation      |

---

## ✅ Verification Checklist

- [ ] All processes initialized to READY
- [ ] System is in safe state initially
- [ ] Each request checked against need
- [ ] Each request checked against available
- [ ] Safety check run before allocation
- [ ] Request rollback on unsafe state
- [ ] Waiting queue processed on release
- [ ] Process marked TERMINATED on completion
- [ ] Resources released correctly
- [ ] System remains safe after each operation

---

## 📞 Quick Help

### I want to...

**Run the demo**

```bash
python demo.py
```

**Run tests**

```bash
python test_cases.py
```

**Check if state is safe**

```python
is_safe, seq = banker.is_safe()
```

**Request resources**

```python
granted, msg = banker.request_resources(process_id, request)
```

**Release resources**

```python
banker.release_resources(process_id, resources)
```

**Print current state**

```python
banker.print_state("Title")
```

**Analyze scenario**

```python
from process_simulator import ProcessSimulator
sim = ProcessSimulator(n, m, avail, max_mat)
sim.run_scenario("Name", events)
```

---

## 📚 Additional Resources

- **README.md** - Project overview
- **GETTING_STARTED.md** - Detailed usage guide
- **ALGORITHM_DOCUMENTATION.md** - Full algorithm documentation
- **PROJECT_SUMMARY.md** - File structure and integration
- **test_cases.py** - Working examples
- **demo.py** - Interactive demonstrations

---

**Last Updated**: May 16, 2026
**Version**: 1.0
**Quick Reference Version**: 1.0
