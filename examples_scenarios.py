"""
Example Scenarios and Configurations for Banker's Algorithm

This file contains various predefined scenarios and configurations
that can be used for testing and learning purposes.
"""

# Scenario 1: Simple 3-Process, 2-Resource System
SCENARIO_1_SIMPLE = {
    'name': 'Simple Safe Scenario',
    'num_processes': 3,
    'num_resources': 2,
    'available': [2, 1],
    'maximum': [
        [6, 3],
        [4, 2],
        [3, 3]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [2, 0]},
        {'type': 'request', 'process_id': 2, 'resources': [0, 1]},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 2},
    ]
}

# Scenario 2: Classic 5-Process Example (from textbooks)
SCENARIO_2_CLASSIC = {
    'name': 'Classic 5-Process System',
    'num_processes': 5,
    'num_resources': 3,
    'available': [10, 5, 7],
    'maximum': [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [0, 1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [2, 0, 0]},
        {'type': 'request', 'process_id': 2, 'resources': [3, 0, 2]},
        {'type': 'request', 'process_id': 3, 'resources': [2, 1, 1]},
        {'type': 'request', 'process_id': 4, 'resources': [0, 0, 2]},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 3},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 4},
        {'type': 'release', 'process_id': 2},
    ]
}

# Scenario 3: Unsafe State Demonstration
SCENARIO_3_UNSAFE = {
    'name': 'Unsafe State Scenario',
    'num_processes': 3,
    'num_resources': 2,
    'available': [2, 1],
    'maximum': [
        [3, 3],
        [2, 2],
        [3, 2]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 1]},
        {'type': 'request', 'process_id': 2, 'resources': [0, 1]},  # This will be queued/denied
        {'type': 'release', 'process_id': 0},
    ]
}

# Scenario 4: High Resource Contention
SCENARIO_4_CONTENTION = {
    'name': 'High Contention Scenario',
    'num_processes': 4,
    'num_resources': 3,
    'available': [3, 3, 2],
    'maximum': [
        [8, 7, 5],
        [6, 6, 4],
        [7, 5, 6],
        [5, 6, 5]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [2, 2, 1]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 1, 1]},
        {'type': 'request', 'process_id': 2, 'resources': [1, 1, 0]},
        {'type': 'request', 'process_id': 3, 'resources': [2, 1, 1]},  # Likely queued
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 3},
    ]
}

# Scenario 5: Gradual Resource Exhaustion
SCENARIO_5_EXHAUSTION = {
    'name': 'Gradual Resource Exhaustion',
    'num_processes': 5,
    'num_resources': 2,
    'available': [4, 3],
    'maximum': [
        [5, 3],
        [4, 4],
        [4, 3],
        [3, 4],
        [4, 3]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [2, 1]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 2]},
        {'type': 'request', 'process_id': 2, 'resources': [1, 1]},
        {'type': 'request', 'process_id': 3, 'resources': [1, 1]},
        {'type': 'request', 'process_id': 4, 'resources': [1, 0]},  # May be queued
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 3},
        {'type': 'release', 'process_id': 4},
    ]
}

# Scenario 6: Single Resource Type
SCENARIO_6_SINGLE_RESOURCE = {
    'name': 'Single Resource Type',
    'num_processes': 4,
    'num_resources': 1,
    'available': [5],
    'maximum': [
        [4],
        [3],
        [2],
        [3]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [2]},
        {'type': 'request', 'process_id': 1, 'resources': [2]},
        {'type': 'request', 'process_id': 2, 'resources': [1]},
        {'type': 'request', 'process_id': 3, 'resources': [2]},  # May be queued
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 3},
    ]
}

# Scenario 7: Many Resource Types
SCENARIO_7_MANY_RESOURCES = {
    'name': 'Many Resource Types',
    'num_processes': 2,
    'num_resources': 5,
    'available': [3, 2, 1, 2, 3],
    'maximum': [
        [5, 4, 3, 3, 4],
        [4, 3, 2, 3, 3]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [1, 1, 0, 1, 1]},
        {'type': 'request', 'process_id': 1, 'resources': [2, 1, 1, 1, 2]},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 1},
    ]
}

# Scenario 8: Potential Deadlock Avoidance
SCENARIO_8_DEADLOCK_AVOIDANCE = {
    'name': 'Deadlock Avoidance Test',
    'num_processes': 3,
    'num_resources': 2,
    'available': [1, 1],
    'maximum': [
        [3, 3],
        [2, 2],
        [3, 2]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [1, 0]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 0]},
        # Requesting [0, 1] would cause deadlock, so it's queued/denied
        {'type': 'request', 'process_id': 2, 'resources': [0, 1]},
        {'type': 'release', 'process_id': 0},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 2},
    ]
}

# Scenario 9: Sequential Resource Allocation
SCENARIO_9_SEQUENTIAL = {
    'name': 'Sequential Allocation',
    'num_processes': 4,
    'num_resources': 2,
    'available': [2, 2],
    'maximum': [
        [2, 2],
        [2, 2],
        [2, 2],
        [2, 2]
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [1, 1]},
        {'type': 'request', 'process_id': 1, 'resources': [1, 1]},
        {'type': 'release', 'process_id': 0},
        {'type': 'request', 'process_id': 2, 'resources': [1, 1]},
        {'type': 'release', 'process_id': 1},
        {'type': 'request', 'process_id': 3, 'resources': [1, 1]},
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 3},
    ]
}

# Scenario 10: Real-World Database System Simulation
SCENARIO_10_DATABASE = {
    'name': 'Database System Simulation',
    'num_processes': 5,
    'num_resources': 4,  # CPU, Memory, Disk, Network
    'available': [8, 12, 6, 4],
    'maximum': [
        [10, 16, 8, 5],    # Read-Heavy Process
        [8, 12, 7, 4],     # Write-Heavy Process
        [6, 10, 5, 3],     # Cache Process
        [5, 8, 4, 3],      # Log Process
        [4, 6, 3, 2]       # Monitor Process
    ],
    'events': [
        {'type': 'request', 'process_id': 0, 'resources': [2, 4, 2, 1]},  # Read
        {'type': 'request', 'process_id': 1, 'resources': [2, 3, 2, 1]},  # Write
        {'type': 'request', 'process_id': 2, 'resources': [1, 2, 1, 1]},  # Cache
        {'type': 'request', 'process_id': 3, 'resources': [1, 1, 1, 0]},  # Log
        {'type': 'request', 'process_id': 4, 'resources': [1, 2, 0, 1]},  # Monitor
        {'type': 'release', 'process_id': 2},
        {'type': 'release', 'process_id': 3},
        {'type': 'release', 'process_id': 4},
        {'type': 'release', 'process_id': 1},
        {'type': 'release', 'process_id': 0},
    ]
}

# Collection of all scenarios
ALL_SCENARIOS = [
    SCENARIO_1_SIMPLE,
    SCENARIO_2_CLASSIC,
    SCENARIO_3_UNSAFE,
    SCENARIO_4_CONTENTION,
    SCENARIO_5_EXHAUSTION,
    SCENARIO_6_SINGLE_RESOURCE,
    SCENARIO_7_MANY_RESOURCES,
    SCENARIO_8_DEADLOCK_AVOIDANCE,
    SCENARIO_9_SEQUENTIAL,
    SCENARIO_10_DATABASE,
]

# Configuration profiles for different use cases
PROFILES = {
    'small_system': {
        'description': 'Small system with few processes',
        'processes': 3,
        'resources': 2,
        'available': [5, 5],
        'scenarios': [SCENARIO_1_SIMPLE, SCENARIO_6_SINGLE_RESOURCE]
    },
    'medium_system': {
        'description': 'Medium system - classic textbook example',
        'processes': 5,
        'resources': 3,
        'available': [10, 5, 7],
        'scenarios': [SCENARIO_2_CLASSIC, SCENARIO_4_CONTENTION]
    },
    'large_system': {
        'description': 'Larger system with multiple resources',
        'processes': 5,
        'resources': 4,
        'available': [8, 12, 6, 4],
        'scenarios': [SCENARIO_10_DATABASE]
    },
    'stress_test': {
        'description': 'High contention stress test',
        'processes': 4,
        'resources': 3,
        'available': [3, 3, 2],
        'scenarios': [SCENARIO_4_CONTENTION, SCENARIO_5_EXHAUSTION]
    },
}

def get_scenario(name):
    """Get a scenario by name"""
    for scenario in ALL_SCENARIOS:
        if scenario['name'].lower() == name.lower():
            return scenario
    return None

def list_scenarios():
    """List all available scenarios"""
    return [scenario['name'] for scenario in ALL_SCENARIOS]

def list_profiles():
    """List all available profiles"""
    return list(PROFILES.keys())

def get_profile(profile_name):
    """Get a profile configuration"""
    return PROFILES.get(profile_name)

if __name__ == "__main__":
    print("Available Scenarios:")
    for i, scenario in enumerate(ALL_SCENARIOS, 1):
        print(f"{i}. {scenario['name']}")
        print(f"   Processes: {scenario['num_processes']}, Resources: {scenario['num_resources']}")
    
    print("\n\nAvailable Profiles:")
    for profile_name, profile in PROFILES.items():
        print(f"- {profile_name}: {profile['description']}")
