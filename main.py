# coding: utf-8

"""
Main module of the ACO project.

This file allows the user to:
    - Run an ACO simulation.
    - Perform a statistical study.
    - Visualize results.
    - Manage the CSV file.
    - Exit the program.

Other modules contain the program logic.
The main.py file is mainly responsible for managing
the user interface.
"""

# Modules
import time

from modules import aco
from modules import statistic
from modules import visualization
from modules import csv_management

from modules.tools import generate_cities
from modules.statistic import ACO_configuration


# Functions
def display_greek_pattern(number: int) -> str:
    """
    Displays an ASCII decoration based on the given number of elements.
    """

    pattern = ""

    for _ in range(number):
        pattern += "┌───┐ "

    pattern += "\n"

    for _ in range(number):
        pattern += "│ ┌─┘ "

    pattern += "\n"

    for _ in range(number):
        pattern += "┘ └───"

    pattern += "\n"

    return pattern


def display_large_ant() -> None:
    """
    Displays a large ASCII ant.
    """

    print(r"""
                      ,
       _,-'\   /|   .    .    /`.
   _,-'     \_/_|_  |\   |`. /   `._,--===--.__
  ^       _/"/  " \ : \__|_ /.   ,'    :.  :. .`-._
         // ^   /7 t'""    "`-._/ ,'\   :   :  :  .`.
         Y      L/ )\         ]],'   \  :   :  :   : `.
         |        /  `.n_n_n,','\_    \ ;   ;  ;   ;  _>
         |__    ,'     |  \`-'    `-.__\_______.==---'
        //  `""\\      |   \            \
        \|     |/      /    \            \
                      /     |             `.
                     /      |               ^
                    ^       |
                           ^
    """)


def display_small_ant() -> None:
    """
    Displays a small ASCII ant.
    """

    print(r"""
 \       /
  \     /
   \.-./
   (o\^/o)  _   _   _     __
    ./ \.\ ( )-( )-( ) .-'  '-.
     {-} \(//  ||   \\/ (   )) '-.
          //-__||__.-\\.       .-'
         (/    ()     \)'-._.-'
         ||    ||      \\
        ('    ('       ')
    """)


def display_startup_animation() -> None:
    """
    Displays the startup screen with a small animation.
    """

    display_large_ant()

    print(display_greek_pattern(9))

    print("Initializing the ant colony", end="", flush=True)

    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)

    print("\n")

    time.sleep(0.5)

    print("_" * 32)
    print("ANT COLONY OPTIMIZATION".center(32))
    print("_" * 32)

    time.sleep(0.5)


def display_main_menu() -> None:
    """
    Displays the main menu.
    """

    print("\n")
    print(display_greek_pattern(5))

    print("┌────────────────────────────────────────────┐")
    print("│                 MAIN MENU                  │")
    print("├────────────────────────────────────────────┤")
    print("│                                            │")
    print("│  [1]  Run an ACO simulation                │")
    print("│  [2]  Perform a statistical study          │")
    print("│  [3]  Visualize results                    │")
    print("│  [4]  Manage the CSV file                  │")
    print("│  [8]  About the project                    │")
    print("│  [9]  Help                                 │")
    print("│  [0]  Exit                                 │")
    print("│                                            │")
    print("└────────────────────────────────────────────┘")


def display_help() -> None:
    """
    Displays the program help information.
    """

    print("\n" + "*" * 64)
    print("HELP".center(64))
    print("*" * 64)

    print("""
    ANT COLONY OPTIMIZATION (ACO) is an optimization algorithm
    inspired by the behavior of ants.

    PROGRAM USAGE
    -------------

    [1] ACO Simulation
        Runs a simulation using the selected parameters:
        - Number of cities
        - Number of ants
        - Number of iterations
        - ALPHA
        - BETA
        - EVAPORATION
        - Q

    [2] Statistical Study
        Allows you to vary one parameter in order to observe
        its influence on the algorithm's performance.

    [3] Visualization
        Allows you to display results in different forms:
        - Distance
        - Execution time
        - Influence of the number of ants
        - Influence of ALPHA
        - Influence of BETA
        - Influence of evaporation
        - Best path
        - Algorithm history

    [4] CSV Management
        Allows you to:
        - Read recorded data
        - Save the CSV file
        - Clear the CSV file

    ACO PARAMETERS
    --------------

    ALPHA
        Controls the importance of pheromone trails.

    BETA
        Controls the importance of heuristic distance.

    EVAPORATION
        Determines how quickly pheromones disappear.

    Q
        Amount of pheromone deposited by ants.

    NUMBER OF ANTS
        Number of ants used at each iteration.

    NUMBER OF ITERATIONS
        Number of times the algorithm repeats its process.

    TIP
    ---
    To obtain meaningful results, avoid changing
    all parameters simultaneously during a statistical study.

    Press Enter to return to the main menu.
    """)

    input()


def display_about() -> None:
    """
    Displays general information about the project.
    """

    print("\n" + "*" * 64)
    print("ABOUT THE PROJECT".center(64))
    print("*" * 64)

    print("""
    ANT COLONY OPTIMIZATION
    -----------------------

    Project implementing an Ant Colony Optimization algorithm.

    OBJECTIVE
    ---------
    Solve an optimal path-finding problem between
    several cities using the collective behavior
    of an ant colony.

    ORGANIZATION
    ------------
    The project is organized into several modules:

    - aco              : ACO algorithm
    - statistic        : Statistical studies
    - visualization    : Graphs and visualizations
    - csv_management   : CSV data management
    - tools            : Utility functions
    - main.py          : User interface

    TECHNOLOGIES
    ------------
    Python
    CSV
    Matplotlib
    Optimization algorithms

    The main.py file is mainly responsible for
    managing user interaction.
    """)

    input("\nPress Enter to return to the menu...")


def run_simulation() -> tuple | None:
    """
    Requests simulation parameters from the user
    and then runs an ACO simulation.

    Returns:
        - ACO simulation results.
        - None if an error occurs.
    """

    print("\n" + "*" * 64)
    print("ACO SIMULATION".center(64))
    print("*" * 64)

    number_of_cities = int(input("\nNumber of cities: "))
    number_of_ants = int(input("Number of ants: "))
    number_of_iterations = int(input("Number of iterations: "))

    alpha = float(input("ALPHA: "))
    beta = float(input("BETA: "))
    evaporation = float(input("EVAPORATION: "))
    q = float(input("Q: "))

    configuration = ACO_configuration(number_of_cities=number_of_cities, number_of_ants=number_of_ants, number_of_iterations=number_of_iterations, alpha=alpha, beta=beta, evaporation=evaporation, q=q)

    statistic.validate_configuration(configuration)

    print("\nSelected parameters:")
    statistic.display_configuration(configuration)

    print("\nGenerating cities...")

    cities = generate_cities(number_of_cities)

    print("Cities generated.")

    print("\nStarting the colony", end="", flush=True)

    for _ in range(3):
        time.sleep(0.4)
        print(".", end="", flush=True)

    print("\n\t")

    path, distance, execution_time, distance_history = aco.ACO(cities, number_of_ants, number_of_iterations, alpha, beta, evaporation, q)

    print("\n" + "+" * 64)
    print("RESULT".center(64))
    print("+" * 64)

    print(f"Distance : {distance}")
    print(f"Time     : {execution_time} s")
    print(f"Path     : {path}")

    return path, distance, execution_time, distance_history, cities


def visualization_menu(result: tuple | None) -> None:
    """
    Menu allowing the user to select a visualization.

    Parameters:
        result:
            Results of an ACO simulation.
    """

    running = True

    while running:

        print("\n")
        print("┌──────────────────────────────────────────────┐")
        print("│                VISUALIZATION                 │")
        print("├──────────────────────────────────────────────┤")
        print("│ [1] Distance curve                           │")
        print("│ [2] Execution time                            │")
        print("│ [3] Influence of ants                         │")
        print("│ [4] Influence of ALPHA                        │")
        print("│ [5] Influence of BETA                         │")
        print("│ [6] Influence of evaporation                  │")
        print("│ [7] Best path                                 │")
        print("│ [8] ACO history                               │")
        print("│ [0] Return                                    │")
        print("└──────────────────────────────────────────────┘")

        choice = int(input("\nYour choice: "))

        if choice == 1:
            visualization.display_distance()

        elif choice == 2:
            visualization.display_execution_time()

        elif choice == 3:
            visualization.display_ants()

        elif choice == 4:
            visualization.display_alpha()

        elif choice == 5:
            visualization.display_beta()

        elif choice == 6:
            visualization.display_evaporation()

        elif choice == 7:

            if result is None:
                print("\nNo simulation available.")

            else:
                path, _, _, _, cities = result

                visualization.display_graph(cities, path)

        elif choice == 8:

            if result is None:
                print("\nNo simulation available.")

            else:
                _, _, _, distance_history, _ = result

                visualization.display_history(distance_history)

        elif choice == 0:
            running = False

        else:
            print("\nInvalid choice.")


def csv_menu() -> None:
    """
    Menu for managing the CSV file.
    """

    running = True

    while running:

        print("\n")
        print("┌─────────────────────────────────────────────┐")
        print("│                 CSV MANAGEMENT              │")
        print("├─────────────────────────────────────────────┤")
        print("│ [1] Read data                               │")
        print("│ [2] Back up CSV                             │")
        print("│ [3] Clear CSV                               │")
        print("│ [0] Return                                  │")
        print("└─────────────────────────────────────────────┘")

        choice = int(input("\nYour choice: "))

        if choice == 1:

            data = csv_management.read_csv()

            print("\nCSV data:")

            for row in data:
                print(row)

        elif choice == 2:

            csv_management.backup_csv(csv_management.CSV_FILE)

            print("\nBackup completed.")

        elif choice == 3:

            confirmation = input("\nClear the CSV file? [y/n]: ")

            if confirmation.lower() == "y":

                csv_management.clear_csv(csv_management.CSV_FILE)

                print("\nCSV file cleared.")

            else:
                print("\nOperation cancelled.")

        elif choice == 0:
            running = False

        else:
            print("\nInvalid choice.")


def main() -> None:
    """
    Main program function.

    The program remains in a loop until the user
    chooses to exit.
    """

    result = None

    display_startup_animation()

    csv_management.create_csv()

    running = True

    while running:

        display_main_menu()

        try:

            choice = int(input("\nYour choice: "))

            if choice == 1:

                result = run_simulation()

            elif choice == 2:

                configuration = ACO_configuration(number_of_cities=int(input("\nNumber of cities: ")))

                print("""
                    Parameter to vary:
                        [1] Number of ants
                        [2] Number of iterations
                        [3] ALPHA
                        [4] BETA
                        [5] EVAPORATION
                        [6] Q
                """)

                parameter_choice = int(input("\nParameter to vary: "))

                minimum = float(input("Minimum value: "))

                maximum = float(input("Maximum value: "))

                step = float(input("Step: "))

                statistical_result = statistic.run_statistics(configuration, parameter_choice, minimum, maximum, step)

                if statistical_result is not None:

                    best_path, best_distance, cities, best_history = statistical_result

                    result = (best_path, best_distance, None, best_history, cities)

                    print("\nBest result of the study:")
                    print(f"Distance : {best_distance}")
                    print(f"Path     : {best_path}")

            elif choice == 3:

                visualization_menu(result)

            elif choice == 4:

                csv_menu()

            elif choice == 8:

                display_about()

            elif choice == 9:

                display_help()

            elif choice == 0:

                print("\n")
                display_small_ant()

                print("Simulation OVER...")

                time.sleep(1)

                print("\nThank you for using ACO. See you soon!")
                print(display_greek_pattern(5))

                running = False

            else:

                print("\nInvalid choice.")

        except ValueError as error:

            print(f"\nError: {error}")

        except KeyboardInterrupt:

            print("\n\nProgram interrupted.")
            running = False


if __name__ == "__main__":
    # python3 main.py

    main()