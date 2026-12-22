# coding: utf-8

"""
Module containing data visualization functions and experiment results.
"""

# Modules
import matplotlib.pyplot as plt

from .csv_management import read_column
from . import statistic


# Functions
def display_history(distance_history: list[float]) -> None:
    """
    Displays the ACO convergence curve.

    Parameters:
        distance_history (list[float]): Best distance found at each iteration.
    """

    iterations = range(1, len(distance_history) + 1)

    plt.figure("ACO Convergence")

    plt.plot(iterations, distance_history, marker="o")

    plt.title("ACO Algorithm Convergence")
    plt.xlabel("Iterations")
    plt.ylabel("Best Distance")

    plt.grid(True)
    plt.show()


def display_distance() -> None:
    """
    Displays the final distance obtained in each experiment
    according to the configured number of iterations.
    """

    iterations = read_column("iterations")
    distances = read_column("best_distance")

    plt.figure("Distance / Iterations")

    plt.plot(iterations, distances, marker="o")

    plt.xlabel("Number of Iterations")
    plt.ylabel("Distance")
    plt.title("Final Distance According to Number of Iterations")

    plt.grid(True)
    plt.show()


def display_execution_time() -> None:
    """
    Displays execution time according to the configured
    number of iterations.
    """

    iterations = read_column("iterations")
    execution_times = read_column("execution_time")

    plt.figure("Execution Time")

    plt.plot(iterations, execution_times, marker="o")

    plt.title("Execution Time")
    plt.xlabel("Number of Iterations")
    plt.ylabel("Time (s)")

    plt.grid(True)
    plt.show()


def display_ants() -> None:
    """
    Displays the final distance according to the number of ants.
    """

    ants = read_column("ants")
    distances = read_column("best_distance")

    plt.figure("Influence of Number of Ants")

    plt.scatter(ants, distances)

    plt.title("Influence of Number of Ants")
    plt.xlabel("Number of Ants")
    plt.ylabel("Distance")

    plt.grid(True)
    plt.show()


def display_alpha() -> None:
    """
    Displays the final distance according to the alpha parameter.
    """

    alpha = read_column("alpha")
    distances = read_column("best_distance")

    plt.figure("Influence of Alpha")

    plt.scatter(alpha, distances)

    plt.title("Influence of Alpha")
    plt.xlabel("Alpha")
    plt.ylabel("Distance")

    plt.grid(True)
    plt.show()


def display_beta() -> None:
    """
    Displays the final distance according to the beta parameter.
    """

    beta = read_column("beta")
    distances = read_column("best_distance")

    plt.figure("Influence of Beta")

    plt.scatter(beta, distances)

    plt.title("Influence of Beta")
    plt.xlabel("Beta")
    plt.ylabel("Distance")

    plt.grid(True)
    plt.show()


def display_evaporation() -> None:
    """
    Displays the final distance according to the evaporation rate.
    """

    evaporation = read_column("evaporation")
    distances = read_column("best_distance")

    plt.figure("Influence of Evaporation")

    plt.scatter(evaporation, distances)

    plt.title("Influence of Evaporation")
    plt.xlabel("Evaporation Rate")
    plt.ylabel("Distance")

    plt.grid(True)
    plt.show()


def display_graph(cities: dict[int, tuple[int, int]], best_path: list[int]) -> None:
    """
    Displays the cities and the best path found by the ACO algorithm.

    Parameters:
        cities (dict[int, tuple[int, int]]): City coordinates in the format
            {city_id: (x, y)}.
        best_path (list[int]): Best path found by the ACO algorithm.
    """

    plt.figure("Best Path")

    plt.title("Best Path Found by ACO")
    plt.xlabel("X")
    plt.ylabel("Y")

    # Display cities.
    for city_id, coordinates in cities.items():

        x, y = coordinates

        plt.scatter(x, y, s=15)

        # Display city identifiers only when there are not too many cities.
        if len(cities) <= 25:
            plt.text(x + 1, y + 1, str(city_id))

    # Display the path.
    for i in range(len(best_path) - 1):

        current_city = best_path[i]
        next_city = best_path[i + 1]

        x1, y1 = cities[current_city]
        x2, y2 = cities[next_city]

        plt.plot([x1, x2], [y1, y2], linewidth=1, color="red")

    plt.grid(False)
    plt.show()


if __name__ == "__main__":
    # python3 -m modules.visualization

    print("------------------------------")
    print("       ACO VISUALIZATION")
    print("------------------------------")

    configuration = statistic.ACO_configuration()

    try:

        # Validate the default configuration.
        statistic.validate_configuration(configuration)

        # Display the configuration.
        statistic.display_configuration(configuration)

        print("\nWhich parameter would you like to vary?")
        print("1 - Number of ants")
        print("2 - Number of iterations")
        print("3 - Alpha")
        print("4 - Beta")
        print("5 - Evaporation")
        print("6 - Q")

        parameter_choice = int(input("\nYour choice: "))

        minimum = float(input("Minimum value: "))
        maximum = float(input("Maximum value: "))
        step = float(input("Step: "))

        # Run the experiments.
        result = statistic.run_statistics(configuration, parameter_choice, minimum, maximum, step)

        if result is not None:

            best_path, best_distance, cities, best_history = result

            print("\n------------------------------")
            print("     SIMULATIONS COMPLETE")
            print("------------------------------")

            print(f"Distance : {best_distance}")
            print(f"Path     : {best_path}")

            print("\nWhat would you like to display?")
            print("1 - Convergence history")
            print("2 - Statistics")
            print("3 - Best path")
            print("4 - Everything")

            display_choice = int(input("\nYour choice: "))

            if display_choice == 1:

                display_history(best_history)

            elif display_choice == 2:

                display_distance()
                display_execution_time()
                display_ants()
                display_alpha()
                display_beta()
                display_evaporation()

            elif display_choice == 3:

                display_graph(cities, best_path)

            elif display_choice == 4:

                display_history(best_history)

                display_distance()
                display_execution_time()
                display_ants()
                display_alpha()
                display_beta()
                display_evaporation()

                display_graph(cities, best_path)

            else:
                print("Error: Invalid choice.")

    except ValueError as error:

        print(f"Error: {error}")