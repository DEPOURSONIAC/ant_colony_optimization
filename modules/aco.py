# coding: utf-8

"""
Ant Colony Optimization (ACO) module.

This module implements the Ant Colony Optimization algorithm.
It searches for the shortest path between cities by managing:
    - probabilities based on pheromone levels
    - distances between cities
    - pheromone evaporation and deposition
"""

# Modules
from . import tools
import random
import numpy as np
import time


# Functions
def ACO(cities: dict, number_ants: int = 100, number_iterations: int = 50, ALPHA: float = 1.0, BETA: float = 1.0, EVAPORATION: float = 0.5, Q: float = 100) -> tuple:
    """
    ACO (Ant Colony Optimization)

    Parameters:
        - cities (dict): dictionary containing cities in the following format:
                         {0: (x, y), 1: (x', y'), ...}
        - number_ants (int): number of ants used in each iteration
        - number_iterations (int): number of algorithm execution cycles
        - ALPHA (float): importance of pheromone levels
        - BETA (float): importance of heuristic visibility
        - EVAPORATION (float): pheromone evaporation rate
        - Q (float): amount of pheromone deposited

    Description:
        - Implements the ACO algorithm.
        - Each ant builds a complete path between all cities.
        - City selection is influenced by pheromone levels and distances.
        - Better solutions reinforce paths through pheromone deposition.
        - Pheromone evaporation gradually reduces the influence of
          previously explored paths.

    Returns:
        - tuple:
            - best_path: best path found
            - best_distance: corresponding minimum distance
            - delta_time: execution time
            - distance_history: best distance recorded at each iteration
    """

    # Parameter validation
    if len(cities) < 2:
        raise ValueError("There must be at least 2 cities.")

    if number_ants < 1:
        raise ValueError("The number of ants must be greater than 0.")

    if number_iterations < 1:
        raise ValueError("The number of iterations must be greater than 0.")

    if ALPHA < 0:
        raise ValueError("ALPHA must be greater than or equal to 0.")

    if BETA < 0:
        raise ValueError("BETA must be greater than or equal to 0.")

    if not 0 <= EVAPORATION <= 1:
        raise ValueError("EVAPORATION must be between 0 and 1.")

    if Q <= 0:
        raise ValueError("Q must be greater than 0.")

    # Variable declarations
    start_time: float = time.perf_counter()

    best_path: list[int] | None = None
    best_distance: float = np.inf

    # History of the best distance at each iteration
    distance_history: list[float] = []

    number_cities = len(cities)

    distances = tools.distance_matrix(cities)

    # Pheromone matrix: all values are initialized to 1.
    # It helps ants select which paths to explore.
    pheromone_matrix: np.ndarray = np.ones((number_cities, number_cities))

    # ACO algorithm
    for iteration in range(number_iterations):

        # List of paths found by the ants
        paths_found_by_ants: list = []

        # List of corresponding path distances
        distance_list: list = []

        for ant in range(number_ants):

            start_city = random.randint(0, number_cities - 1)

            ant_path: list = [start_city]
            visited_cities: set = {start_city}

            while len(ant_path) < number_cities:

                current_city = ant_path[-1]

                probabilities = []
                available_cities = []

                for next_city in range(number_cities):

                    if next_city not in visited_cities:

                        pheromone = (pheromone_matrix[current_city][next_city] ** ALPHA)

                        visibility = (1.0 / (distances[current_city][next_city] + 1e-9)) ** BETA

                        score = pheromone * visibility

                        probabilities.append(score)
                        available_cities.append(next_city)

                if len(available_cities) == 0:
                    # This is a rare case, but we check whether
                    # there are still available cities.
                    # Otherwise, we stop because the path cannot continue.
                    break

                total_score = sum(probabilities)

                if total_score == 0:
                    # If the total score is zero, every available city
                    # has the same probability of being selected.
                    probabilities = [1 / len(probabilities)] * len(probabilities)

                else:
                    # Convert raw scores into normalized probabilities.
                    #
                    # Example:
                    # Raw scores: [10, 20, 70]
                    # Probabilities: [0.1, 0.2, 0.7]
                    #
                    # Each probability is now between 0 and 1,
                    # and the sum of all probabilities equals 1.

                    probabilities = [p / total_score for p in probabilities]

                # Use weighted random selection to choose the next city.
                next_city = random.choices( available_cities, weights=probabilities, k=1)[0]

                ant_path.append(next_city)
                visited_cities.add(next_city)

            # Return to the starting city to complete the cycle.
            ant_path.append(ant_path[0])

            paths_found_by_ants.append(ant_path)

            # Calculate the total distance of the ant's path.
            total_distance: float = 0.0

            for i in range(len(ant_path) - 1):
                total_distance += float(distances[ant_path[i]][ant_path[i + 1]])

            distance_list.append(total_distance)

            # Update the global best solution if a shorter path is found.
            if total_distance < best_distance:
                best_distance = total_distance
                best_path = ant_path.copy()

        # Store the best distance found so far at this iteration.
        distance_history.append(float(best_distance))

        # Pheromone evaporation
        pheromone_matrix *= (1 - EVAPORATION)

        # Pheromone deposition
        for ant in range(number_ants):

            ant_path = paths_found_by_ants[ant]
            ant_distance = distance_list[ant]

            pheromone_deposit: float = Q / ant_distance

            for i in range(len(ant_path) - 1):

                current_city = ant_path[i]
                next_city = ant_path[i + 1]

                # Update pheromone levels in both directions
                # because the distance matrix is symmetric.
                pheromone_matrix[current_city][next_city] += pheromone_deposit
                pheromone_matrix[next_city][current_city] += pheromone_deposit

    # Measure execution time
    end_time: float = time.perf_counter()
    delta_time: float = end_time - start_time

    return (best_path, float(best_distance), delta_time, distance_history)


if __name__ == "__main__":
    # python3 -m modules.aco

    # Constant declarations (uppercase naming convention)

    ALPHA: float = 1.0
    BETA: float = 1.0
    EVAPORATION: float = 0.5
    Q: float = 100.0  # Pheromone deposition constant

    cities = tools.generate_cities(100)

    best_path, best_distance, execution_time, distance_history = ACO(cities, 10, 50, ALPHA, BETA, EVAPORATION, Q)

    print("Best distance:", best_distance)
    print("Execution time:", execution_time)
    print("Distance history:", distance_history)