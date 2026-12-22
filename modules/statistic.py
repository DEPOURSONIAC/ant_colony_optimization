# coding: utf-8

"""
Module for ACO statistics and experiments.
"""

# Modules
from dataclasses import dataclass
import numpy as np
from . import aco
from . import csv_management
from .tools import generate_cities


# Class
@dataclass
class ACOConfiguration:
    """
    Configuration for an ACO simulation.

    Groups all simulation parameters into a single object,
    making them easier to manage and pass between functions.
    """

    number_of_cities: int = 100
    number_of_ants: int = 100
    number_of_iterations: int = 50

    alpha: float = 1.0
    beta: float = 1.0
    evaporation: float = 0.5
    q: float = 100.0


def validate_configuration(configuration: ACOConfiguration) -> None:
    """
    Validates the simulation configuration.

    Raises:
        ValueError: If one or more parameters are invalid.
    """

    if configuration.number_of_cities < 2:
        raise ValueError("At least 2 cities are required.")

    if configuration.number_of_ants <= 0:
        raise ValueError("The number of ants must be greater than 0.")

    if configuration.number_of_iterations <= 0:
        raise ValueError("The number of iterations must be greater than 0.")

    if configuration.alpha < 0:
        raise ValueError("Alpha must be greater than or equal to 0.")

    if configuration.beta < 0:
        raise ValueError("Beta must be greater than or equal to 0.")

    if not 0 <= configuration.evaporation <= 1:
        raise ValueError("Evaporation must be between 0 and 1.")

    if configuration.q <= 0:
        raise ValueError("Q must be greater than 0.")


def display_configuration(configuration: ACOConfiguration) -> None:
    """
    Displays the parameters used for the simulation.
    """

    print("\n----------------------------")
    print("Simulation parameters")
    print("----------------------------")

    print(f"Number of cities       : {configuration.number_of_cities}")
    print(f"Number of ants         : {configuration.number_of_ants}")
    print(f"Number of iterations   : {configuration.number_of_iterations}")
    print(f"Alpha                  : {configuration.alpha}")
    print(f"Beta                   : {configuration.beta}")
    print(f"Evaporation            : {configuration.evaporation}")
    print(f"Q                      : {configuration.q}")


def run_statistics(
    configuration: ACOConfiguration,
    parameter_choice: int,
    minimum: float,
    maximum: float,
    step: float
) -> tuple[list[int] | None, float, dict, list[float] | None]:
    """
    Runs several ACO simulations while varying a single parameter.

    Parameters:
        configuration (ACOConfiguration): Base ACO configuration.
        parameter_choice (int): Parameter to vary.
        minimum (float): Minimum value to test.
        maximum (float): Maximum value to test.
        step (float): Increment between tested values.

    Returns:
        A tuple containing:
            - Best path found.
            - Best distance found.
            - Generated cities.
            - Distance history of the best simulation.
    """

    # Validate the base configuration.
    validate_configuration(configuration)

    if parameter_choice not in range(1, 7):
        raise ValueError("Invalid parameter choice.")

    if minimum > maximum:
        raise ValueError("The minimum must be less than or equal to the maximum.")

    if step <= 0:
        raise ValueError("The step must be greater than 0.")

    # Initialize result variables.
    best_path: list[int] | None = None
    best_distance: float = float("inf")
    best_history: list[float] | None = None

    cities = generate_cities(configuration.number_of_cities)

    value = minimum

    while value <= maximum:

        number_of_ants = configuration.number_of_ants
        number_of_iterations = configuration.number_of_iterations

        alpha = configuration.alpha
        beta = configuration.beta
        evaporation = configuration.evaporation
        q = configuration.q

        # Modify only the selected parameter.
        match parameter_choice:

            case 1:
                if value != int(value):
                    raise ValueError("The number of ants must be an integer.")

                number_of_ants = int(value)

            case 2:
                if value != int(value):
                    raise ValueError("The number of iterations must be an integer.")

                number_of_iterations = int(value)

            case 3:
                alpha = value

            case 4:
                beta = value

            case 5:
                evaporation = value

            case 6:
                q = value

        # Validate the modified configuration.
        test_configuration = ACOConfiguration(
            configuration.number_of_cities,
            number_of_ants,
            number_of_iterations,
            alpha,
            beta,
            evaporation,
            q
        )

        validate_configuration(test_configuration)

        # Run the ACO simulation.
        path, distance, execution_time, distance_history = aco.ACO(
            cities,
            number_of_ants,
            number_of_iterations,
            alpha,
            beta,
            evaporation,
            q
        )

        if distance < best_distance:
            best_path = path
            best_distance = distance
            best_history = distance_history

        print("\n----------")
        print(f"Tested value : {value}")
        print(f"Distance     : {distance}")
        print(f"Execution time: {execution_time}")

        # Save the simulation results to the CSV file.
        csv_management.append_csv(
            configuration.number_of_cities,
            number_of_ants,
            number_of_iterations,
            alpha,
            beta,
            q,
            evaporation,
            distance,
            execution_time
        )

        value += step

    return best_path, float(best_distance), cities, best_history


if __name__ == "__main__":
    # Run with: python -m modules.statistics

    print("Simulation / Test\n")

    configuration = ACOConfiguration()

    try:

        validate_configuration(configuration)

        display_configuration(configuration)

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

        result = run_statistics(
            configuration,
            parameter_choice,
            minimum,
            maximum,
            step
        )

        if result is not None:

            best_path, best_distance, cities, best_history = result

            print("\nAll simulations are complete.")
            print("\n____________________________")
            print("Best result obtained")
            print("____________________________")

            print(f"Distance        : {best_distance}")
            print(f"Path            : {best_path}")
            print(f"Distance history: {best_history}")

    except ValueError as error:
        print(f"Error: {error}")