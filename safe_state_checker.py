"""
Safe State Checker Module

Author: OS Mini Project
Description: Provides detailed safe state verification and analysis
"""


class SafeStateChecker:
    """
    Provides comprehensive safe state checking and verification.
    
    This module analyzes the system state in detail and determines whether
    it is safe or unsafe, providing detailed information about why.
    """
    
    @staticmethod
    def is_safe(available, maximum, allocated):
        """
        Check if the current system state is safe.
        
        Args:
            available (list): Available resources of each type
            maximum (list): Maximum resources needed by each process
            allocated (list): Currently allocated resources to each process
        
        Returns:
            tuple: (is_safe: bool, safe_sequence: list, analysis: dict)
        """
        num_processes = len(maximum)
        num_resources = len(available)
        
        # Calculate need matrix
        need = [[maximum[i][j] - allocated[i][j] for j in range(num_resources)]
                for i in range(num_processes)]
        
        work = available.copy()
        finish = [False] * num_processes
        safe_sequence = []
        process_history = []
        
        step = 0
        while len(safe_sequence) < num_processes:
            found = False
            step += 1
            
            for i in range(num_processes):
                if not finish[i]:
                    # Check if process i can complete
                    can_complete = all(need[i][j] <= work[j] for j in range(num_resources))
                    
                    if can_complete:
                        # Process can complete - allocate its resources back
                        work = [work[j] + allocated[i][j] for j in range(num_resources)]
                        finish[i] = True
                        safe_sequence.append(i)
                        
                        history_entry = {
                            'step': step,
                            'process': i,
                            'action': f'Process {i} can complete',
                            'work_after': work.copy(),
                            'finish': finish.copy()
                        }
                        process_history.append(history_entry)
                        found = True
                        break
            
            if not found:
                break
        
        is_safe = len(safe_sequence) == num_processes
        
        analysis = {
            'is_safe': is_safe,
            'safe_sequence': safe_sequence if is_safe else None,
            'process_history': process_history,
            'finished_processes': sum(finish),
            'total_processes': num_processes,
            'final_work': work.copy(),
            'final_finish': finish.copy()
        }
        
        return is_safe, safe_sequence if is_safe else None, analysis
    
    @staticmethod
    def get_deadlock_info(available, maximum, allocated):
        """
        Get detailed information about potential deadlock.
        
        Args:
            available (list): Available resources
            maximum (list): Maximum resources needed
            allocated (list): Allocated resources
        
        Returns:
            dict: Detailed deadlock analysis
        """
        num_processes = len(maximum)
        num_resources = len(available)
        need = [[maximum[i][j] - allocated[i][j] for j in range(num_resources)]
                for i in range(num_processes)]
        
        work = available.copy()
        finish = [False] * num_processes
        
        # Find which processes cannot complete immediately
        cannot_complete = []
        can_complete = []
        
        for i in range(num_processes):
            if all(need[i][j] <= work[j] for j in range(num_resources)):
                can_complete.append(i)
            else:
                cannot_complete.append({
                    'process': i,
                    'need': need[i].copy(),
                    'available': work.copy(),
                    'missing': [max(0, need[i][j] - work[j]) for j in range(num_resources)]
                })
        
        return {
            'can_complete': can_complete,
            'cannot_complete': cannot_complete,
            'blocked_processes': len(cannot_complete),
            'potential_deadlock': len(cannot_complete) > 0
        }
    
    @staticmethod
    def simulate_allocation(available, maximum, allocated, process_id, request):
        """
        Simulate resource allocation and check if it leads to safe state.
        
        Args:
            available (list): Available resources
            maximum (list): Maximum resources needed
            allocated (list): Allocated resources
            process_id (int): Process requesting resources
            request (list): Resources being requested
        
        Returns:
            dict: Simulation results
        """
        num_processes = len(maximum)
        num_resources = len(available)
        
        # Check if request is valid
        if not all(request[j] <= available[j] for j in range(num_resources)):
            return {
                'valid': False,
                'reason': 'Request exceeds available resources',
                'requested': request,
                'available': available.copy()
            }
        
        # Simulate allocation
        sim_available = [available[j] - request[j] for j in range(num_resources)]
        sim_allocated = [row.copy() for row in allocated]
        for j in range(num_resources):
            sim_allocated[process_id][j] += request[j]
        
        # Check safety after allocation
        is_safe, safe_seq, analysis = SafeStateChecker.is_safe(sim_available, maximum, sim_allocated)
        
        return {
            'valid': True,
            'safe_after_allocation': is_safe,
            'safe_sequence': safe_seq,
            'simulation_data': {
                'process_id': process_id,
                'requested': request,
                'available_before': available.copy(),
                'available_after': sim_available,
                'allocated_before': [row.copy() for row in allocated],
                'allocated_after': [row.copy() for row in sim_allocated]
            },
            'analysis': analysis
        }
    
    @staticmethod
    def print_safe_sequence_details(analysis):
        """
        Print detailed safe sequence analysis.
        
        Args:
            analysis (dict): Analysis dictionary from is_safe()
        """
        print("\n" + "="*70)
        print("  SAFE STATE ANALYSIS")
        print("="*70)
        
        if analysis['is_safe']:
            print(f"\n✓ System is in a SAFE state!")
            print(f"  Safe Sequence: {analysis['safe_sequence']}")
        else:
            print(f"\n✗ System is in an UNSAFE state - DEADLOCK DETECTED!")
            print(f"  Processes completed: {analysis['finished_processes']}/{analysis['total_processes']}")
        
        print(f"\n{'Step':<5} {'Action':<50} {'Work Vector':<20}")
        print("-"*70)
        
        for entry in analysis['process_history']:
            print(f"{entry['step']:<5} {entry['action']:<50} {entry['work_after']}")
        
        print(f"\nFinal State:")
        print(f"  Processes Finished: {analysis['finished_processes']}/{analysis['total_processes']}")
        print(f"  Final Work Vector: {analysis['final_work']}")
    
    @staticmethod
    def print_deadlock_info(deadlock_info):
        """
        Print detailed deadlock information.
        
        Args:
            deadlock_info (dict): Deadlock analysis dictionary
        """
        print("\n" + "="*70)
        print("  DEADLOCK ANALYSIS")
        print("="*70)
        
        if deadlock_info['potential_deadlock']:
            print(f"\n⚠ POTENTIAL DEADLOCK DETECTED!")
            print(f"  Blocked Processes: {deadlock_info['blocked_processes']}")
            
            if deadlock_info['cannot_complete']:
                print(f"\n  Processes that cannot complete immediately:")
                for info in deadlock_info['cannot_complete']:
                    print(f"    Process {info['process']}: Need {info['need']}")
                    print(f"                 Available {info['available']}")
                    print(f"                 Missing  {info['missing']}")
        else:
            print(f"\n✓ No potential deadlock detected")
            print(f"  Can Complete: {deadlock_info['can_complete']}")
    
    @staticmethod
    def print_allocation_simulation(sim_result):
        """
        Print allocation simulation results.
        
        Args:
            sim_result (dict): Simulation result dictionary
        """
        print("\n" + "="*70)
        print("  ALLOCATION SIMULATION")
        print("="*70)
        
        if not sim_result['valid']:
            print(f"\n✗ Request is INVALID: {sim_result['reason']}")
            print(f"  Requested: {sim_result['requested']}")
            print(f"  Available: {sim_result['available']}")
            return
        
        sim_data = sim_result['simulation_data']
        print(f"\nRequest Details:")
        print(f"  Process: {sim_data['process_id']}")
        print(f"  Requested: {sim_data['requested']}")
        
        print(f"\nBefore Allocation:")
        print(f"  Available: {sim_data['available_before']}")
        print(f"  Allocated[{sim_data['process_id']}]: {sim_data['allocated_before'][sim_data['process_id']]}")
        
        print(f"\nAfter Allocation:")
        print(f"  Available: {sim_data['available_after']}")
        print(f"  Allocated[{sim_data['process_id']}]: {sim_data['allocated_after'][sim_data['process_id']]}")
        
        if sim_result['safe_after_allocation']:
            print(f"\n✓ Allocation results in SAFE state!")
            print(f"  Safe Sequence: {sim_result['safe_sequence']}")
        else:
            print(f"\n✗ Allocation results in UNSAFE state!")
            print(f"  Request would be DENIED!")
