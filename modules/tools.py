# coding: utf-8

"""
Utility module for the Ant Colony Optimization (ACO) algorithm:
city generation, Euclidean distance calculation, and distance matrix generation.
"""

# Modules
import random
import numpy as np


# Functions
def generate_cities(number_cities: int = 100, seed: int | None = None) -> dict[int, tuple[int, int]]:
    """
    generate_cities(number_cities, seed):

        Parameters:
            - number_cities (int): number of cities to generate (default: 100)
            - seed (int | None): allows the random generator to be seeded (default: None)

        Process:
            - loop from 0 to number_cities - 1
            - randomly generate coordinates (x, y)
            - add each city to the dictionary

    Returns:
        - dictionary containing the cities in the following format:
            {city_id: (x, y)}
    """

    # Check the number of cities
    if number_cities < 2:
        raise ValueError("The number of cities must be at least 2.")

    # 101 * 101 = 10,201 possible coordinates
    if number_cities > 10201:
        raise ValueError("Cannot generate more than 10,201 cities with this coordinate range. (Coordinates range from 0 to 100, giving 101 x 101 = 10,201 possible positions.)")

    # Set the random seed if one is provided
    if seed is not None:
        random.seed(seed)

    # Variable declarations
    cities: dict[int, tuple[int, int]] = {}
    visited_coordinates: set = set()  # Check for duplicate coordinates using Python's built-in set()

    # Generate cities
    for city in range(number_cities):

        check_duplicate: bool = True

        while check_duplicate:

            coordinates: tuple = (random.randint(0, 100), random.randint(0, 100))

            if coordinates not in visited_coordinates:
                visited_coordinates.add(coordinates)
                cities[city] = coordinates
                check_duplicate = False

    return cities


def euclidean_distance(city_a: tuple, city_b: tuple) -> float:
    """
    euclidean_distance(city_a, city_b):

        Parameters:
            - city_a (tuple): coordinates (x, y) of the first city
            - city_b (tuple): coordinates (x, y) of the second city

        Process:
            - calculate the difference along the x-axis (delta_x)
            - calculate the difference along the y-axis (delta_y)
            - calculate the Euclidean distance between city_a and city_b

    Returns:
        - distance between the two cities (float)
    """

    delta_x: float = city_a[0] - city_b[0]
    delta_y: float = city_a[1] - city_b[1]

    return float(np.sqrt(delta_x**2 + delta_y**2))


def distance_matrix(cities: dict) -> np.ndarray:
    """
    distance_matrix(cities):

        Parameters:
            - cities (dict): dictionary containing cities and their coordinates (x, y)

        Description:
            1. Builds an NxN matrix containing all Euclidean distances.
            2. Each element [i][j] represents the distance between city i and city j.
            3. The matrix is symmetric (distance(i, j) == distance(j, i)).
            4. The diagonal contains only zeros (distance from a city to itself).

    Returns:
        - NumPy array (np.ndarray) containing the distance matrix
          (distances between all cities).
    """

    number_cities: int = len(cities)

    distances: np.ndarray = np.zeros((number_cities, number_cities), dtype=np.float64)

    for i in range(number_cities):
        for j in range(i, number_cities):

            city_a = cities[i]
            city_b = cities[j]

            distance = euclidean_distance(city_a, city_b)

            distances[i][j] = distance
            distances[j][i] = distance

    return distances


if __name__ == "__main__":
    # python3 -m modules.tools

    print("----------TEST----------")

    # Variable declarations
    cities: dict = {}
    number_cities: int

    # Ask the user to enter the number of cities
    number_cities: int = int(input("Enter the number of cities: "))

    # Generate cities (for testing purposes)
    cities = generate_cities(number_cities)

    print("\nGenerated cities:")
    print(cities)

    # Test the distance between city 0 and city 1
    print("\nDistance between city 0 and city 1:")
    print(euclidean_distance(cities[0], cities[1]))

    # Generate the distance matrix
    print("\nDistance matrix:")
    distances = distance_matrix(cities)
    print(distances)

    # Check the diagonal (all values should be 0)
    print("\nDiagonal (should contain only zeros):")

    for i in range(number_cities):
        print(f"City {i} -> {distances[i][i]}")