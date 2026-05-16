"""
Process Simulator Module

Author: OS Mini Project
Description: Simulates process execution and resource allocation scenarios
"""

from resource_manager import ResourceManager
from safe_state_checker import SafeStateChecker


class ProcessSimulator:
    """
    Simulates process execution with resource allocation.
    
    Provides predefined and custom scenarios for testing the Banker's Algorithm
    in various situations.
    """
    
    def __init__(self, num_processes, num_resources, available, maximum):
        """
        Initialize the process simulator.
        
        Args:
            num_processes (int): Number of processes
            num_resources (int): Number of resource types
            available (list): Available resources
            maximum (list): Maximum resources needed by each process
        """
        self.resource_manager = ResourceManager(
            num_processes, num_resources, available, maximum
        )
        self.num_processes = num_processes
        self.num_resources = num_resources
        self.event_log = []
    
    def run_scenario(self, scenario_name, events):
        """
        Run a predefined scenario.
        
        Args:
            scenario_name (str): Name of the scenario
            events (list): List of events to execute
                Each event is a dict with keys:
                - 'type': 'request' or 'release'
                - 'process_id': Process ID
                - 'resources': Resources involved
        """
        print(f"\n{'='*70}")
        print(f"  SCENARIO: {scenario_name}")
        print(f"{'='*70}")
        
        self.resource_manager.initialize_processes()
        self.event_log = []
        
        for event_num, event in enumerate(events, 1):
            print(f"\n--- Event {event_num} ---")
            
            if event['type'] == 'request':
                process_id = event['process_id']
                request = event['resources']
                
                print(f"Process {process_id} requests: {request}")
                
                # Check if safe before request
                is_safe_before = self.resource_manager.check_system_safety()[0]
                
                # Make request
                granted, message = self.resource_manager.request_resources(
                    process_id, request
                )
                
                print(message)
                
                is_safe_after = self.resource_manager.check_system_safety()[0]
                
                self.event_log.append({
                    'type': 'request',
                    'process_id': process_id,
                    'resources': request,
                    'granted': granted,
                    'safe_before': is_safe_before,
                    'safe_after': is_safe_after
                })
                
                # Try to process waiting queue
                processed = self.resource_manager.process_waiting_queue()
                if processed > 0:
                    print(f"Processed {processed} waiting requests")
            
            elif event['type'] == 'release':
                process_id = event['process_id']
                
                print(f"Process {process_id} completes and releases all resources")
                
                success, message = self.resource_manager.release_resources(process_id)
                print(message)
                
                # Try to process waiting queue after release
                processed = self.resource_manager.process_waiting_queue()
                if processed > 0:
                    print(f"Processed {processed} waiting requests")
                
                self.event_log.append({
                    'type': 'release',
                    'process_id': process_id,
                    'success': success
                })
            
            # Display current state
            self.resource_manager.print_system_status()
            
            # Check for deadlock
            if self.resource_manager.detect_deadlock():
                unsafe_procs = self.resource_manager.get_deadlocked_processes()
                print(f"\n⚠ WARNING: System in UNSAFE state! Processes: {unsafe_procs}")
            else:
                print(f"\n✓ System is SAFE")
        
        print(f"\n{'='*70}")
        print(f"  SCENARIO COMPLETE")
        print(f"{'='*70}")
        
        metrics = self.resource_manager.get_performance_metrics()
        print(f"\nPerformance Metrics:")
        print(f"  Completed Processes: {metrics['completed_processes']}/{metrics['total_processes']}")
        print(f"  Waiting Requests: {metrics['waiting_requests']}")
        print(f"  Resource Utilization: {metrics['utilization_percent']:.2f}%")
    
    def interactive_scenario(self):
        """Run an interactive scenario where user inputs events."""
        print(f"\n{'='*70}")
        print(f"  INTERACTIVE SCENARIO")
        print(f"{'='*70}")
        
        self.resource_manager.initialize_processes()
        
        while True:
            print(f"\n--- Event ---")
            print("Options:")
            print("  1. Request resources")
            print("  2. Release resources (process completion)")
            print("  3. Check system state")
            print("  4. Check deadlock status")
            print("  5. Show waiting queue")
            print("  6. Exit")
            
            choice = input("\nEnter choice (1-6): ").strip()
            
            if choice == '1':
                try:
                    process_id = int(input("Enter process ID: "))
                    request = list(map(int, input(f"Enter request for {self.num_resources} resources (space-separated): ").split()))
                    
                    if len(request) != self.num_resources:
                        print(f"Error: Expected {self.num_resources} resources")
                        continue
                    
                    granted, message = self.resource_manager.request_resources(process_id, request)
                    print(f"\n{message}")
                    
                    # Try waiting queue
                    processed = self.resource_manager.process_waiting_queue()
                    if processed > 0:
                        print(f"Processed {processed} waiting requests")
                    
                except ValueError:
                    print("Invalid input")
            
            elif choice == '2':
                try:
                    process_id = int(input("Enter process ID: "))
                    success, message = self.resource_manager.release_resources(process_id)
                    print(f"\n{message}")
                    
                    # Try waiting queue
                    processed = self.resource_manager.process_waiting_queue()
                    if processed > 0:
                        print(f"Processed {processed} waiting requests")
                    
                except ValueError:
                    print("Invalid input")
            
            elif choice == '3':
                self.resource_manager.print_system_status()
            
            elif choice == '4':
                is_safe, safe_seq = self.resource_manager.check_system_safety()
                if is_safe:
                    print(f"\n✓ System is SAFE")
                    print(f"  Safe sequence: {safe_seq}")
                else:
                    print(f"\n✗ System is UNSAFE - Deadlock possible!")
                    unsafe_procs = self.resource_manager.get_deadlocked_processes()
                    print(f"  Affected processes: {unsafe_procs}")
            
            elif choice == '5':
                if self.resource_manager.request_queue:
                    print(f"\nWaiting Queue ({len(self.resource_manager.request_queue)} requests):")
                    for req in self.resource_manager.request_queue:
                        print(f"  Process {req['process_id']}: {req['request']}")
                else:
                    print("\nWaiting queue is empty")
            
            elif choice == '6':
                print("Exiting interactive scenario...")
                break
            
            else:
                print("Invalid choice")
