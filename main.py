"""
Banker's Algorithm Operating System Mini Project
Main Entry Point

Author: OS Mini Project Team
Date: May 16, 2026
Description: Educational implementation of Banker's Algorithm for deadlock avoidance

This is the main entry point for the Banker's Algorithm project.
It provides access to all major components and features.
"""

import os
import sys


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print project header"""
    print("\n" + "="*70)
    print(" "*15 + "BANKER'S ALGORITHM FOR DEADLOCK AVOIDANCE")
    print(" "*20 + "Operating System Mini Project")
    print("="*70)


def print_main_menu():
    """Print main menu"""
    print("\n📋 MAIN MENU\n")
    print("1. 📚 VIEW DOCUMENTATION")
    print("   - README (Project Overview)")
    print("   - GETTING_STARTED (Usage Guide)")
    print("   - ALGORITHM_DOCUMENTATION (Detailed Explanation)")
    print("   - QUICK_REFERENCE (Cheat Sheet)")
    print("   - PROJECT_SUMMARY (File Structure)")
    print("\n2. 🎮 INTERACTIVE DEMO & SIMULATOR")
    print("   - Run interactive demonstrations")
    print("   - Explore different scenarios")
    print("   - Experiment with resource allocation")
    print("\n3. 🧪 TEST & VERIFY")
    print("   - Run comprehensive test suite")
    print("   - Validate implementation")
    print("   - Check functionality")
    print("\n4. 💡 EXAMPLES & SCENARIOS")
    print("   - View predefined scenarios")
    print("   - List available configurations")
    print("   - Run scenario demonstrations")
    print("\n5. ⚙️  CUSTOM SIMULATION")
    print("   - Create custom system configuration")
    print("   - Run custom scenarios")
    print("   - Define your own test cases")
    print("\n6. ℹ️  PROJECT INFORMATION")
    print("   - About this project")
    print("   - Features and capabilities")
    print("   - Learning outcomes")
    print("\n0. ❌ EXIT")
    print("\n" + "-"*70)


def show_documentation_menu():
    """Show documentation menu"""
    docs = {
        '1': ('README.md', 'Project Overview'),
        '2': ('GETTING_STARTED.md', 'Getting Started Guide'),
        '3': ('ALGORITHM_DOCUMENTATION.md', 'Algorithm Documentation'),
        '4': ('QUICK_REFERENCE.md', 'Quick Reference'),
        '5': ('PROJECT_SUMMARY.md', 'Project Summary'),
    }
    
    print("\n📚 DOCUMENTATION\n")
    for key, (file, desc) in docs.items():
        print(f"{key}. {desc} ({file})")
    print("0. Back to Main Menu")
    print("-"*70)
    
    choice = input("\nSelect documentation (0-5): ").strip()
    
    if choice in docs:
        file, desc = docs[choice]
        try:
            with open(file, 'r') as f:
                content = f.read()
            clear_screen()
            print(f"\n📄 {desc}\n")
            print(content)
            input("\n\nPress Enter to return to menu...")
        except FileNotFoundError:
            print(f"❌ Error: {file} not found")
    elif choice != '0':
        print("❌ Invalid choice")


def show_about():
    """Show project information"""
    about_text = """
╔════════════════════════════════════════════════════════════════════════════╗
║                          ABOUT THIS PROJECT                                ║
╚════════════════════════════════════════════════════════════════════════════╝

PROJECT: Banker's Algorithm for Deadlock Avoidance
TOPICS: 1) Resource Allocation Simulation
        2) Safe State Checking

📌 KEY FEATURES:
   ✓ Complete implementation of Banker's Algorithm
   ✓ Resource allocation simulation with multiple processes
   ✓ Safe state detection and verification
   ✓ Deadlock avoidance mechanisms
   ✓ Interactive demonstrations
   ✓ Comprehensive test suite
   ✓ 10 predefined scenarios
   ✓ Educational documentation

🎓 LEARNING OUTCOMES:
   • Understand deadlock conditions and prevention
   • Learn resource allocation strategies
   • Understand safe vs unsafe states
   • Implement safety checking algorithms
   • Practice process synchronization concepts

🛠️  TECHNICAL DETAILS:
   • Language: Python 3.7+
   • No external dependencies
   • ~2500+ lines of code
   • 9 comprehensive test cases
   • 7 interactive demos

📊 ALGORITHM COMPLEXITY:
   • Time: O(n²m) per operation
   • Space: O(nm)
   • Suitable for: Small to medium systems

📁 PROJECT STRUCTURE:
   Core Files:
   - bankers_algorithm.py        (Main implementation)
   - resource_manager.py          (Resource management)
   - safe_state_checker.py        (Safety verification)
   - process_simulator.py         (Simulation engine)

   Testing & Demo:
   - test_cases.py               (9 test cases)
   - demo.py                     (Interactive demo)
   - examples_scenarios.py       (10 scenarios)

   Documentation:
   - README.md                   (Overview)
   - GETTING_STARTED.md          (Usage guide)
   - ALGORITHM_DOCUMENTATION.md  (Algorithm details)
   - QUICK_REFERENCE.md          (Cheat sheet)
   - PROJECT_SUMMARY.md          (File structure)

🎯 USE CASES:
   • Educational learning of OS concepts
   • Understanding deadlock prevention
   • Resource management in systems
   • Banker simulation for financial systems
   • Process scheduling in OS

📚 REFERENCES:
   • Dijkstra, E. W. (1965) - Original algorithm
   • Silberschatz, Galvin, Gagne - OS Concepts
   • Operating Systems textbooks

👨‍💻 CREATED FOR:
   Operating System (OS) Mini Project
   Educational Purpose - Learning Resource

⚡ QUICK START:
   1. Run: python demo.py
   2. Select demo option
   3. Watch the algorithm in action
   4. Experiment with different scenarios
   5. Study the code

🌟 HIGHLIGHTS:
   ⭐ Complete, working implementation
   ⭐ Extensively documented
   ⭐ Multiple learning paths
   ⭐ Interactive demonstrations
   ⭐ Comprehensive test coverage
   ⭐ Real-world examples

═══════════════════════════════════════════════════════════════════════════════
Version: 1.0 | Last Updated: May 16, 2026 | Status: Complete & Ready
═══════════════════════════════════════════════════════════════════════════════
"""
    print(about_text)
    input("\nPress Enter to return to menu...")


def main():
    """Main program loop"""
    
    while True:
        clear_screen()
        print_header()
        print_main_menu()
        
        choice = input("\n👉 Enter your choice (0-6): ").strip()
        
        if choice == '0':
            print("\n👋 Thank you for using Banker's Algorithm Project!")
            print("Happy Learning! 🎓\n")
            break
        
        elif choice == '1':
            show_documentation_menu()
        
        elif choice == '2':
            try:
                print("\n🎮 Launching Interactive Demo...")
                print("Please wait...\n")
                import demo
                demo.main()
            except Exception as e:
                print(f"❌ Error launching demo: {e}")
                input("\nPress Enter to continue...")
        
        elif choice == '3':
            try:
                print("\n🧪 Running Test Suite...")
                print("Please wait...\n")
                import test_cases
                test_cases.run_all_tests()
                input("\nPress Enter to continue...")
            except Exception as e:
                print(f"❌ Error running tests: {e}")
                input("\nPress Enter to continue...")
        
        elif choice == '4':
            try:
                print("\n💡 Available Scenarios:\n")
                from examples_scenarios import list_scenarios, SCENARIO_2_CLASSIC
                scenarios = list_scenarios()
                for i, scenario in enumerate(scenarios, 1):
                    print(f"{i}. {scenario}")
                
                scenario_choice = input("\nSelect scenario (or press Enter to skip): ").strip()
                
                if scenario_choice.isdigit() and 0 < int(scenario_choice) <= len(scenarios):
                    idx = int(scenario_choice) - 1
                    from examples_scenarios import ALL_SCENARIOS
                    scenario = ALL_SCENARIOS[idx]
                    
                    from process_simulator import ProcessSimulator
                    sim = ProcessSimulator(
                        scenario['num_processes'],
                        scenario['num_resources'],
                        scenario['available'],
                        scenario['maximum']
                    )
                    sim.run_scenario(scenario['name'], scenario['events'])
                    input("\nPress Enter to continue...")
            except Exception as e:
                print(f"❌ Error: {e}")
                input("\nPress Enter to continue...")
        
        elif choice == '5':
            print("\n⚙️  CUSTOM SIMULATION\n")
            try:
                num_procs = int(input("Number of processes: "))
                num_res = int(input("Number of resource types: "))
                
                print(f"\nEnter available resources ({num_res} values, space-separated):")
                available = list(map(int, input("> ").split()))
                
                print(f"\nEnter maximum needed for each process ({num_procs} rows of {num_res} values):")
                maximum = []
                for i in range(num_procs):
                    print(f"Process {i}: ", end="")
                    row = list(map(int, input().split()))
                    maximum.append(row)
                
                from process_simulator import ProcessSimulator
                sim = ProcessSimulator(num_procs, num_res, available, maximum)
                sim.interactive_scenario()
                
            except Exception as e:
                print(f"❌ Error: {e}")
                input("\nPress Enter to continue...")
        
        elif choice == '6':
            clear_screen()
            show_about()
        
        else:
            print("❌ Invalid choice! Please try again.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
