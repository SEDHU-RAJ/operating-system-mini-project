"""
Banker's Algorithm Implementation for Deadlock Avoidance

Author: OS Mini Project
Date: 2026
Description: Core implementation of the Banker's Algorithm for safe resource allocation
"""


class BankersAlgorithm:
    """
    Implements the Banker's Algorithm for deadlock avoidance.
    
    The Banker's Algorithm is a resource allocation and deadlock-avoidance algorithm.
    It allocates resources to processes safely by checking if the system remains in
    a safe state after each allocation.
    
    Attributes:
        num_processes: Number of processes in the system
        num_resources: Number of resource types in the system
        available: List of available resources of each type
        maximum: 2D list of maximum resources needed by each process
        allocated: 2D list of resources currently allocated to each process
        need: 2D list of resources still needed by each process
    """
    
    def __init__(self, num_processes, num_resources, available, maximum):
        """
        Initialize the Banker's Algorithm.
        
        Args:
            num_processes (int): Number of processes
            num_resources (int): Number of resource types
            available (list): Available instances of each resource
            maximum (list): Maximum demand of each resource by each process
        """
        self.num_processes = num_processes
        self.num_resources = num_resources
        self.available = available.copy()
        self.maximum = [row.copy() for row in maximum]
        self.allocated = [[0] * num_resources for _ in range(num_processes)]
        self.need = [
            [self.maximum[i][j] - self.allocated[i][j] 
             for j in range(num_resources)]
            for i in range(num_processes)
        ]
    
    def is_safe(self):
        """
        Check if the current system state is safe.
        
        A state is safe if there exists a sequence of processes that can complete
        execution without entering a deadlock.
        
        Algorithm:
        1. Create work vector = available
        2. Create finish vector (all false)
        3. Find process i where need[i] <= work
        4. If found, set finish[i] = true, update work = work + allocated[i]
        5. Repeat until all processes finish (safe) or no process found (unsafe)
        
        Returns:
            tuple: (is_safe: bool, safe_sequence: list or None)
        """
        work = self.available.copy()
        finish = [False] * self.num_processes
        safe_sequence = []
        
        count = 0
        while count < self.num_processes:
            found = False
            
            for i in range(self.num_processes):
                if not finish[i]:
                    # Check if process i can complete with current resources
                    if all(self.need[i][j] <= work[j] for j in range(self.num_resources)):
                        # Process i can complete
                        work = [work[j] + self.allocated[i][j] for j in range(self.num_resources)]
                        finish[i] = True
                        safe_sequence.append(i)
                        found = True
                        count += 1
                        break
            
            if not found:
                # No process found that can complete
                return False, None
        
        return True, safe_sequence
    
    def request_resources(self, process_id, request):
        """
        Handle a resource request from a process.
        
        Steps:
        1. Check if request <= need[process_id]
        2. Check if request <= available
        3. Tentatively allocate resources
        4. Check if resulting state is safe
        5. If safe, grant request; otherwise, deny
        
        Args:
            process_id (int): ID of the requesting process
            request (list): Resources requested by the process
        
        Returns:
            tuple: (granted: bool, message: str)
        """
        # Check 1: Request should not exceed need
        if not all(request[j] <= self.need[process_id][j] for j in range(self.num_resources)):
            return False, f"Process {process_id}: Request exceeds need!"
        
        # Check 2: Request should not exceed available resources
        if not all(request[j] <= self.available[j] for j in range(self.num_resources)):
            return False, f"Process {process_id}: Request exceeds available resources!"
        
        # Tentatively allocate resources
        for j in range(self.num_resources):
            self.available[j] -= request[j]
            self.allocated[process_id][j] += request[j]
            self.need[process_id][j] -= request[j]
        
        # Check 3: Is the new state safe?
        is_safe, safe_seq = self.is_safe()
        
        if is_safe:
            return True, f"Process {process_id}: Resources allocated! Safe sequence: {safe_seq}"
        else:
            # Rollback the allocation
            for j in range(self.num_resources):
                self.available[j] += request[j]
                self.allocated[process_id][j] -= request[j]
                self.need[process_id][j] += request[j]
            
            return False, f"Process {process_id}: Request denied! Allocation would cause unsafe state!"
    
    def release_resources(self, process_id, release):
        """
        Handle resource release from a process.
        
        When a process completes or explicitly releases resources, this method
        updates the system state.
        
        Args:
            process_id (int): ID of the releasing process
            release (list): Resources being released
        
        Returns:
            tuple: (success: bool, message: str)
        """
        # Check if release is valid
        if not all(release[j] <= self.allocated[process_id][j] for j in range(self.num_resources)):
            return False, f"Process {process_id}: Release exceeds allocated resources!"
        
        # Release resources
        for j in range(self.num_resources):
            self.available[j] += release[j]
            self.allocated[process_id][j] -= release[j]
            self.need[process_id][j] += release[j]
        
        return True, f"Process {process_id}: Resources released successfully!"
    
    def get_system_state(self):
        """
        Get the current system state.
        
        Returns:
            dict: Dictionary containing current state of all matrices
        """
        return {
            'available': self.available.copy(),
            'maximum': [row.copy() for row in self.maximum],
            'allocated': [row.copy() for row in self.allocated],
            'need': [row.copy() for row in self.need]
        }
    
    def print_state(self, title="System State"):
        """
        Print the current system state in a readable format.
        
        Args:
            title (str): Title for the state display
        """
        print(f"\n{'='*60}")
        print(f"  {title}")
        print(f"{'='*60}")
        
        print(f"\nAvailable Resources: {self.available}")
        
        print("\nProcess | Allocated", end="")
        for _ in range(self.num_resources - 1):
            print("  ", end="")
        print(" | Need", end="")
        for _ in range(self.num_resources - 1):
            print("  ", end="")
        print(" | Max")
        print("-" * 60)
        
        for i in range(self.num_processes):
            print(f"  {i:2d}   | {self.allocated[i]}", end="")
            print(f" | {self.need[i]}", end="")
            print(f" | {self.maximum[i]}")
    
    def get_process_info(self, process_id):
        """
        Get information about a specific process.
        
        Args:
            process_id (int): ID of the process
        
        Returns:
            dict: Process information
        """
        return {
            'process_id': process_id,
            'allocated': self.allocated[process_id].copy(),
            'need': self.need[process_id].copy(),
            'maximum': self.maximum[process_id].copy()
        }
