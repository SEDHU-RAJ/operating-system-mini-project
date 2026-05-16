"""
Interactive Demo for Banker's Algorithm

Author: OS Mini Project
Description: Interactive demonstration of the Banker's Algorithm
"""

from process_simulator import ProcessSimulator
from safe_state_checker import SafeStateChecker
from bankers_algorithm import BankersAlgorithm


def demo_simple_example():
    """Demo 1: Simple resource allocation example"""
    print("\n" + "="*70)
    print("  DEMO 1: SIMPLE RESOURCE ALLOCATION")
    print("="*70)
    
    num_processes = 5
    num_resources = 3
    available = [10, 5, 7]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]
    
    print("\n📋 System Configuration:")
    print(f"  Number of Processes: {num_processes}")
    print(f"  Number of Resource Types: {num_resources}")
    print(f"  Available Resources: {available}")
    
    banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
    
    print("\n📊 Initial System State:")
    banker.print_state("Initial State")
    
    is_safe, safe_seq = banker.is_safe()
    print(f"\n✓ System Safety: {'SAFE' if is_safe else 'UNSAFE'}")
    if is_safe:
        print(f"  Safe Sequence: {safe_seq}")


def demo_scenario_safe_allocation():
    """Demo 2: Safe resource allocation scenario"""
    print("\n" + "="*70)
    print("  DEMO 2: SAFE RESOURCE ALLOCATION SCENARIO")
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
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 0},
    ]
    
    simulator.run_scenario("Safe Allocation Scenario", scenario_events)


def demo_scenario_unsafe_allocation():
    """Demo 3: Unsafe resource allocation scenario"""
    print("\n" + "="*70)
    print("  DEMO 3: UNSAFE RESOURCE ALLOCATION SCENARIO")
    print("="*70)
    
    num_processes = 3
    num_resources = 2
    available = [2, 1]
    maximum = [
        [3, 3],
        [2, 2],
        [3, 2]
    ]
    
    simulator = ProcessSimulator(num_processes, num_resources, available, maximum)
    
    scenario_events = [
        {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 1]},
        {'type': 'request', 'process_id': 2, 'resources': [0, 1]},  # This will be queued
        {'type': 'release', 'process_id': 0},
    ]
    
    simulator.run_scenario("Unsafe Allocation Scenario", scenario_events)


def demo_detailed_analysis():
    """Demo 4: Detailed safety analysis"""
    print("\n" + "="*70)
    print("  DEMO 4: DETAILED SAFETY ANALYSIS")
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
    
    print("\n📊 System State:")
    print(f"  Available: {available}")
    print(f"  Maximum:  {maximum}")
    print(f"  Allocated: {allocated}")
    
    # Full analysis
    is_safe, safe_seq, analysis = SafeStateChecker.is_safe(available, maximum, allocated)
    SafeStateChecker.print_safe_sequence_details(analysis)
    
    # Deadlock info
    deadlock_info = SafeStateChecker.get_deadlock_info(available, maximum, allocated)
    SafeStateChecker.print_deadlock_info(deadlock_info)


def demo_allocation_decision():
    """Demo 5: Allocation decision making"""
    print("\n" + "="*70)
    print("  DEMO 5: ALLOCATION DECISION MAKING")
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
    
    test_requests = [
        (0, [0, 1, 0]),  # Request 1: Process 0
        (1, [1, 0, 0]),  # Request 2: Process 1
        (2, [0, 0, 0]),  # Request 3: Process 2
    ]
    
    print("\n🔍 Testing multiple allocation requests:\n")
    
    for process_id, request in test_requests:
        print(f"\n--- Request from Process {process_id}: {request} ---")
        sim_result = SafeStateChecker.simulate_allocation(
            available, maximum, allocated, process_id, request
        )
        SafeStateChecker.print_allocation_simulation(sim_result)


def demo_deadlock_example():
    """Demo 6: Deadlock example"""
    print("\n" + "="*70)
    print("  DEMO 6: DEADLOCK DETECTION")
    print("="*70)
    
    available = [0, 0]
    maximum = [
        [3, 2],
        [2, 2],
        [2, 3]
    ]
    allocated = [
        [3, 2],
        [2, 2],
        [1, 1]
    ]
    
    print("\n📊 System State (Potential Deadlock):")
    print(f"  Available: {available}")
    print(f"  Maximum:  {maximum}")
    print(f"  Allocated: {allocated}")
    
    # Check safety
    is_safe, _, _ = SafeStateChecker.is_safe(available, maximum, allocated)
    print(f"\n⚠ System Safety: {'SAFE' if is_safe else 'UNSAFE - DEADLOCK DETECTED'}")
    
    # Detailed deadlock info
    deadlock_info = SafeStateChecker.get_deadlock_info(available, maximum, allocated)
    SafeStateChecker.print_deadlock_info(deadlock_info)


def show_menu():
    """Show main menu"""
    print("\n" + "="*70)
    print("  BANKER'S ALGORITHM INTERACTIVE DEMO")
    print("="*70)
    print("\nAvailable Demos:")
    print("  1. Simple Resource Allocation Example")
    print("  2. Safe Allocation Scenario")
    print("  3. Unsafe Allocation Scenario")
    print("  4. Detailed Safety Analysis")
    print("  5. Allocation Decision Making")
    print("  6. Deadlock Detection Example")
    print("  7. Interactive Resource Manager")
    print("  8. Run All Demos")
    print("  9. Exit")
    print("\n" + "-"*70)


def run_interactive():
    """Run interactive demo"""
    num_processes = 3
    num_resources = 3
    available = [10, 5, 7]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2]
    ]
    
    simulator = ProcessSimulator(num_processes, num_resources, available, maximum)
    simulator.interactive_scenario()


def main():
    """Main demo program"""
    demos = {
        '1': ("Simple Resource Allocation Example", demo_simple_example),
        '2': ("Safe Allocation Scenario", demo_scenario_safe_allocation),
        '3': ("Unsafe Allocation Scenario", demo_scenario_unsafe_allocation),
        '4': ("Detailed Safety Analysis", demo_detailed_analysis),
        '5': ("Allocation Decision Making", demo_allocation_decision),
        '6': ("Deadlock Detection Example", demo_deadlock_example),
        '7': ("Interactive Resource Manager", run_interactive),
    }
    
    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == '9':
            print("\n👋 Thank you for using the Banker's Algorithm Demo!")
            break
        
        elif choice == '8':
            print("\n▶ Running all demos...\n")
            for key in ['1', '2', '3', '4', '5', '6']:
                if key in demos:
                    try:
                        demos[key][1]()
                    except Exception as e:
                        print(f"Error running demo: {e}")
                    input("\nPress Enter to continue to next demo...")
        
        elif choice in demos:
            try:
                demos[choice][1]()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                import traceback
                traceback.print_exc()
        
        else:
            print("❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
