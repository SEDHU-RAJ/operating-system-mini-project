"""
Test Cases for Banker's Algorithm

Author: OS Mini Project
Description: Comprehensive test cases for validating Banker's Algorithm implementation
"""

from bankers_algorithm import BankersAlgorithm
from safe_state_checker import SafeStateChecker
from process_simulator import ProcessSimulator


def test_safe_state_simple():
    """Test 1: Simple safe state detection"""
    print("\n" + "="*70)
    print("TEST 1: Simple Safe State Detection")
    print("="*70)
    
    num_processes = 3
    num_resources = 3
    available = [10, 5, 7]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    
    print("\nInitial State:")
    banker.print_state()
    
    is_safe, safe_seq = banker.is_safe()
    print(f"\nIs Safe: {is_safe}")
    print(f"Safe Sequence: {safe_seq}")
    
    assert is_safe, "Test 1 Failed: Expected safe state"
    print("✓ Test 1 Passed")


def test_unsafe_state():
    """Test 2: Unsafe state detection"""
    print("\n" + "="*70)
    print("TEST 2: Unsafe State Detection")
    print("="*70)
    
    num_processes = 3
    num_resources = 2
    available = [0, 0]
    maximum = [
        [6, 4],
        [3, 2],
        [9, 1]
    ]
    allocated = [
        [5, 4],
        [2, 2],
        [2, 1]
    ]
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    # Manually set allocated state to create unsafe condition
    banker.allocated = allocated
    banker.need = [[maximum[i][j] - allocated[i][j] for j in range(num_resources)]
                   for i in range(num_processes)]
    
    print("\nSystem State:")
    banker.print_state()
    
    is_safe, safe_seq = banker.is_safe()
    print(f"\nIs Safe: {is_safe}")
    
    assert not is_safe, "Test 2 Failed: Expected unsafe state"
    print("✓ Test 2 Passed")


def test_resource_request_granted():
    """Test 3: Request granted in safe state"""
    print("\n" + "="*70)
    print("TEST 3: Resource Request Granted")
    print("="*70)
    
    num_processes = 2
    num_resources = 2
    available = [3, 3]
    maximum = [
        [10, 5],
        [6, 3]
    ]
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    
    print("\nInitial State:")
    banker.print_state()
    
    # Request that should be granted
    granted, message = banker.request_resources(0, [2, 1])
    print(f"\nProcess 0 requests [2, 1]")
    print(f"Result: {message}")
    
    assert granted, "Test 3 Failed: Request should be granted"
    print("✓ Test 3 Passed")


def test_resource_request_denied():
    """Test 4: Request denied - would cause unsafe state"""
    print("\n" + "="*70)
    print("TEST 4: Resource Request Denied")
    print("="*70)
    
    num_processes = 3
    num_resources = 3
    available = [2, 1, 2]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    allocated = [
        [5, 3, 1],
        [2, 1, 1],
        [0, 0, 0]
    ]
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    banker.allocated = allocated
    banker.need = [[maximum[i][j] - allocated[i][j] for j in range(num_resources)]
                   for i in range(num_processes)]
    
    print("\nInitial State:")
    banker.print_state()
    
    # Request that exceeds available
    granted, message = banker.request_resources(2, [2, 0, 2])
    print(f"\nProcess 2 requests [2, 0, 2]")
    print(f"Result: {message}")
    
    assert not granted, "Test 4 Failed: Request should be denied"
    print("✓ Test 4 Passed")


def test_resource_release():
    """Test 5: Resource release and reallocation"""
    print("\n" + "="*70)
    print("TEST 5: Resource Release")
    print("="*70)
    
    num_processes = 2
    num_resources = 2
    available = [2, 2]
    maximum = [
        [5, 4],
        [4, 3]
    ]
    allocated = [
        [3, 2],
        [1, 0]
    ]
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    banker.allocated = allocated
    banker.need = [[maximum[i][j] - allocated[i][j] for j in range(num_resources)]
                   for i in range(num_processes)]
    
    print("\nBefore Release:")
    banker.print_state()
    
    # Release resources
    success, message = banker.release_resources(0, [2, 1])
    print(f"\nProcess 0 releases [2, 1]")
    print(f"Result: {message}")
    
    print("\nAfter Release:")
    banker.print_state()
    
    assert success, "Test 5 Failed: Release should succeed"
    assert banker.available == [4, 3], "Test 5 Failed: Available should be updated"
    print("✓ Test 5 Passed")


def test_safe_state_checker():
    """Test 6: SafeStateChecker utility"""
    print("\n" + "="*70)
    print("TEST 6: Safe State Checker Utility")
    print("="*70)
    
    available = [3, 3, 2]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    allocated = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2]
    ]
    
    is_safe, safe_seq, analysis = SafeStateChecker.is_safe(available, maximum, allocated)
    
    print(f"\nIs Safe: {is_safe}")
    print(f"Safe Sequence: {safe_seq}")
    
    SafeStateChecker.print_safe_sequence_details(analysis)
    
    assert is_safe, "Test 6 Failed: Expected safe state"
    print("\n✓ Test 6 Passed")


def test_allocation_simulation():
    """Test 7: Allocation simulation"""
    print("\n" + "="*70)
    print("TEST 7: Allocation Simulation")
    print("="*70)
    
    available = [1, 0, 2]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    allocated = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2]
    ]
    
    # Simulate allocation that maintains safe state
    sim_result = SafeStateChecker.simulate_allocation(
        available, maximum, allocated, 0, [0, 1, 0]
    )
    
    print(f"\nSimulating allocation for Process 0: [0, 1, 0]")
    SafeStateChecker.print_allocation_simulation(sim_result)
    
    assert sim_result['valid'], "Test 7 Failed: Simulation should be valid"
    print("\n✓ Test 7 Passed")


def test_deadlock_detection():
    """Test 8: Deadlock detection"""
    print("\n" + "="*70)
    print("TEST 8: Deadlock Detection")
    print("="*70)
    
    available = [0, 0]
    maximum = [
        [3, 2],
        [2, 2]
    ]
    allocated = [
        [3, 2],
        [2, 2]
    ]
    
    deadlock_info = SafeStateChecker.get_deadlock_info(available, maximum, allocated)
    
    SafeStateChecker.print_deadlock_info(deadlock_info)
    
    assert deadlock_info['potential_deadlock'], "Test 8 Failed: Should detect potential deadlock"
    print("\n✓ Test 8 Passed")


def test_predefined_scenario():
    """Test 9: Predefined scenario simulation"""
    print("\n" + "="*70)
    print("TEST 9: Predefined Scenario")
    print("="*70)
    
    num_processes = 3
    num_resources = 3
    available = [10, 5, 7]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    
    simulator = ProcessSimulator(num_processes, num_resources, available, maximum)
    
    scenario_events = [
        {'type': 'request', 'process_id': 0, 'resources': [0, 1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [2, 0, 0]},
        {'type': 'request', 'process_id': 2, 'resources': [3, 0, 2]},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 2},
    ]
    
    simulator.run_scenario("Basic Scenario", scenario_events)
    
    print("✓ Test 9 Passed")


def run_all_tests():
    """Run all test cases"""
    print("\n" + "="*70)
    print("  BANKER'S ALGORITHM TEST SUITE")
    print("="*70)
    
    tests = [
        test_safe_state_simple,
        test_unsafe_state,
        test_resource_request_granted,
        test_resource_request_denied,
        test_resource_release,
        test_safe_state_checker,
        test_allocation_simulation,
        test_deadlock_detection,
        test_predefined_scenario
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} ERROR: {e}")
            failed += 1
    
    print("\n" + "="*70)
    print(f"  TEST RESULTS: {passed} Passed, {failed} Failed")
    print("="*70)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
