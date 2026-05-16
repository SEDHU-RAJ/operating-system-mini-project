"""
Resource Manager Module for Banker's Algorithm

Author: OS Mini Project
Description: Manages resource allocation operations and process states
"""

from bankers_algorithm import BankersAlgorithm


class ProcessState:
    """Enumeration for process states"""
    NEW = "NEW"
    READY = "READY"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    TERMINATED = "TERMINATED"


class ResourceManager:
    """
    Manages resources and processes using Banker's Algorithm.
    
    This class provides higher-level operations for resource management,
    including process creation, request handling, and system monitoring.
    
    Attributes:
        banker: BankersAlgorithm instance
        process_states: Dictionary tracking state of each process
        request_queue: Queue of pending resource requests
    """
    
    def __init__(self, num_processes, num_resources, available, maximum):
        """
        Initialize the Resource Manager.
        
        Args:
            num_processes (int): Number of processes
            num_resources (int): Number of resource types
            available (list): Available instances of each resource
            maximum (list): Maximum resources needed by each process
        """
        self.banker = BankersAlgorithm(num_processes, num_resources, available, maximum)
        self.num_processes = num_processes
        self.num_resources = num_resources
        self.process_states = {i: ProcessState.NEW for i in range(num_processes)}
        self.request_queue = []
        self.completion_order = []
    
    def initialize_processes(self):
        """Initialize all processes to READY state."""
        for i in range(self.num_processes):
            self.process_states[i] = ProcessState.READY
        print("All processes initialized to READY state.")
    
    def request_resources(self, process_id, request):
        """
        Request resources for a process.
        
        Args:
            process_id (int): ID of requesting process
            request (list): Resources requested
        
        Returns:
            tuple: (granted: bool, message: str)
        """
        if not self._is_valid_process(process_id):
            return False, f"Invalid process ID: {process_id}"
        
        if self.process_states[process_id] == ProcessState.TERMINATED:
            return False, f"Process {process_id} has already terminated!"
        
        # Use Banker's Algorithm to handle request
        granted, message = self.banker.request_resources(process_id, request)
        
        if granted:
            self.process_states[process_id] = ProcessState.RUNNING
        else:
            self.process_states[process_id] = ProcessState.WAITING
            self.request_queue.append({
                'process_id': process_id,
                'request': request,
                'timestamp': len(self.request_queue)
            })
        
        return granted, message
    
    def release_resources(self, process_id):
        """
        Release all resources held by a process (process completion).
        
        Args:
            process_id (int): ID of completing process
        
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self._is_valid_process(process_id):
            return False, f"Invalid process ID: {process_id}"
        
        # Get current allocated resources
        allocated = self.banker.allocated[process_id].copy()
        
        # Release all allocated resources
        success, message = self.banker.release_resources(process_id, allocated)
        
        if success:
            self.process_states[process_id] = ProcessState.TERMINATED
            self.completion_order.append(process_id)
        
        return success, message
    
    def process_waiting_queue(self):
        """
        Try to process pending requests in the waiting queue.
        
        Returns:
            int: Number of requests processed successfully
        """
        processed = 0
        remaining_queue = []
        
        for request_info in self.request_queue:
            process_id = request_info['process_id']
            request = request_info['request']
            
            granted, _ = self.banker.request_resources(process_id, request)
            
            if granted:
                self.process_states[process_id] = ProcessState.RUNNING
                processed += 1
            else:
                remaining_queue.append(request_info)
        
        self.request_queue = remaining_queue
        return processed
    
    def get_system_state(self):
        """Get current system state."""
        return self.banker.get_system_state()
    
    def print_system_status(self):
        """Print comprehensive system status."""
        self.banker.print_state("System Status - Resource Allocation")
        
        print("\n" + "="*60)
        print("  Process States")
        print("="*60)
        for i in range(self.num_processes):
            state = self.process_states[i]
            info = self.banker.get_process_info(i)
            print(f"Process {i}: {state:12s} | Allocated: {info['allocated']} | Need: {info['need']}")
        
        if self.completion_order:
            print(f"\nCompletion Order: {self.completion_order}")
        
        if self.request_queue:
            print(f"\nWaiting Queue ({len(self.request_queue)} requests):")
            for req in self.request_queue:
                print(f"  Process {req['process_id']}: {req['request']}")
    
    def check_system_safety(self):
        """
        Check if the system is in a safe state.
        
        Returns:
            tuple: (is_safe: bool, safe_sequence: list or None)
        """
        return self.banker.is_safe()
    
    def detect_deadlock(self):
        """
        Detect if system is in potential deadlock.
        
        Returns:
            bool: True if deadlock detected
        """
        is_safe, _ = self.check_system_safety()
        return not is_safe
    
    def get_deadlocked_processes(self):
        """
        Get list of processes that could cause deadlock.
        
        Returns:
            list: List of process IDs in unsafe state
        """
        if not self.detect_deadlock():
            return []
        
        # Find which processes are waiting and cannot be satisfied
        unsafe_processes = []
        work = self.banker.available.copy()
        finish = [False] * self.num_processes
        
        for i in range(self.num_processes):
            if not all(self.banker.need[i][j] <= work[j] for j in range(self.num_resources)):
                unsafe_processes.append(i)
        
        return unsafe_processes
    
    def _is_valid_process(self, process_id):
        """Check if process ID is valid."""
        return 0 <= process_id < self.num_processes
    
    def get_performance_metrics(self):
        """
        Get performance metrics.
        
        Returns:
            dict: Performance statistics
        """
        total_resources = sum(self.banker.available)
        for row in self.banker.allocated:
            total_resources += sum(row)
        
        utilized = total_resources - sum(self.banker.available)
        
        return {
            'total_resources': total_resources,
            'available_resources': sum(self.banker.available),
            'utilized_resources': utilized,
            'utilization_percent': (utilized / total_resources * 100) if total_resources > 0 else 0,
            'completed_processes': len(self.completion_order),
            'waiting_requests': len(self.request_queue),
            'total_processes': self.num_processes
        }
