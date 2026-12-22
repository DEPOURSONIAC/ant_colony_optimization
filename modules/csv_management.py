# coding: utf-8

"""
CSV file management for importing and exporting data.
"""

# Modules
from datetime import datetime
import os
import csv
import shutil


# Constants
CSV_FILE: str = "data/aco_data.csv"

CSV_HEADERS: list[str] = ["cities", "ants", "iterations", "alpha", "beta", "q", "evaporation", "best_distance", "execution_time"]


# Functions
def create_csv() -> None:
    """
    Creates the CSV file.
    Adds the header if the file does not exist.
    """

    # Create the parent directory if it does not exist.
    os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)

    if not os.path.isfile(CSV_FILE):

        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as csv_file:

            writer = csv.writer(csv_file)
            writer.writerow(CSV_HEADERS)


def append_csv(cities: int, ants: int, iterations: int, alpha: float, beta: float, q: float, evaporation: float, best_distance: float, execution_time: float) -> None:
    """
    Adds a simulation result to the CSV file.

    Parameters:
        cities (int): Number of cities.
        ants (int): Number of ants.
        iterations (int): Number of iterations.
        alpha (float): Pheromone importance parameter.
        beta (float): Heuristic information importance parameter.
        q (float): Pheromone deposit constant.
        evaporation (float): Pheromone evaporation rate.
        best_distance (float): Shortest distance found.
        execution_time (float): Execution time in seconds.
    """

    # Ensure that the CSV file exists and contains its header.
    create_csv()

    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as csv_file:

        writer = csv.writer(csv_file)

        writer.writerow([cities, ants, iterations, alpha, beta, q, evaporation, best_distance, execution_time])


def read_csv() -> list[list[str]]:
    """
    Reads all the data from the CSV file.

    Returns:
        A list containing all CSV rows.
    """

    # Ensure that the CSV file exists.
    create_csv()

    data: list[list[str]] = []

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as csv_file:

        reader = csv.reader(csv_file)

        for row in reader:
            data.append(row)

    return data


def read_column(column_name: str) -> list[float]:
    """
    Retrieves all values from the requested CSV column.

    Parameters:
        column_name (str): Name of the column to read.

    Returns:
        A list containing the values of the selected column.
    """

    data = read_csv()

    headers = data[0]

    if column_name not in headers:
        raise ValueError(f"Column '{column_name}' does not exist in the CSV file.")

    column_index = headers.index(column_name)

    column: list[float] = []

    for row in data[1:]:
        column.append(float(row[column_index]))

    return column


def backup_csv(file_path: str) -> None:
    """
    Creates a timestamped backup of a CSV file.

    Parameters:
        file_path (str): Path to the file to back up.
    """

    # Create the backup directory if it does not exist.
    os.makedirs("data/backups", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    backup_file = os.path.join("data/backups", f"{timestamp}.csv")

    shutil.copy(file_path, backup_file)


def clear_csv(file_path: str) -> None:
    """
    Clears a CSV file while keeping its header.

    Parameters:
        file_path (str): Path to the file to clear.
    """

    with open(file_path, mode="w", newline="", encoding="utf-8") as csv_file:

        writer = csv.writer(csv_file)
        writer.writerow(CSV_HEADERS)


if __name__ == "__main__":
    # python3 -m modules.csv_management

    create_csv()

    append_csv(100, 100, 50, 1, 1, 1, 1, 100, 10)

    data = read_csv()

    for row in data:
        print(row)

    print("Best distance:", read_column("best_distance"))

    backup_csv(CSV_FILE)
    clear_csv(CSV_FILE)