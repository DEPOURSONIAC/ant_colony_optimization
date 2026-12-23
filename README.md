# Ant Colony Optimization (ACO)

## Project Overview

The **Ant Colony Optimization (ACO)** project is a simulation inspired by the behavior of ants.

The goal is to solve optimization problems (such as finding the shortest path between several cities or finding the best route for forwarding IP packets using RIP/OSPF in networking) by imitating nature:

- Ants deposit pheromones to guide other ants.

The project aims to find a good solution to the **Travelling Salesman Problem (TSP)**.

---

## General Idea

The algorithm works as follows:

- Each ant explores a network of points/nodes (cities).
- It chooses its paths based on:
  - Pheromones (the experience gained by other ants).
  - Distance.
- Good paths are reinforced.
- Bad paths gradually disappear over time due to pheromone evaporation.

The system gradually converges towards a good solution.

---

## How It Works

a. Graph creation (cities and distances)  
b. Ant initialization  
c. Each ant constructs a path  
d. Path quality evaluation  
e. Pheromone update  
f. Repetition over multiple iterations  
g. Retrieval of the best path  

---

## Mathematical Parameters

- **α (alpha)** -> Importance of pheromones (system memory).
- **β (beta)** -> Importance of distance.
- **Evaporation rate** -> Pheromone decay over time.
- **Number of ants** -> Exploration intensity.
- **Number of iterations** -> Convergence duration / computation time.

---

## ACO Project Structure

### main.py (Entry Point)

- Starts the entire simulation.
- Calls the different modules.
- Displays the final results.

---

### moduleAco.py (ACO Logic)

- Calculates path probabilities.
- Updates pheromone levels.
- Constructs paths.

This is the brain/core of the algorithm.

---

### tools.py (Utilities)

- Calculates distances between cities.
- Handles matrices.
- Provides utility functions.

It helps simplify the main code.

---

### csvGestion.py (CSV Management)

- Creates the CSV file.
- Appends experiment results.
- Reads stored data.

It allows simulation results to be stored and reused.

---

### statistiques.py (Statistics)

- Runs multiple automated tests.
- Varies parameters (number of ants, iterations, etc.).
- Calls the ACO algorithm in a loop.
- Generates data for analysis.

---

### visualisation.py (Visualization)

- Reads data from the CSV file.
- Generates charts using Matplotlib.
- Displays performance metrics (distance / execution time / parameters).

It helps interpret the results.

---

### README.md

- Project overview.
- Brief explanation of how it works.
- Overall architecture.
- Instructions for running the program.

Its purpose is to explain the project and how it is structured.

---

## Technologies Used

- **Python** -> Main programming language.
- **NumPy** -> Fast matrix computations.
- **Matplotlib** -> Path and results visualization.
- **CSV** -> Experiment data storage.
- **Optional:** Graphical interface using Tkinter or Pygame (if time permits).

---

## Objectives

- Simulate an intelligent system inspired by nature.
- Understand an optimization algorithm.
- Solve a complex problem (such as the TSP / Travelling Salesman Problem).

---

## Real-World Applications

- Path optimization (GPS, delivery services).
- Telecommunications networks (routing).
  > I am including routing here because I am studying Networks and Telecommunications (R&T) XD.
- Logistics.
- Artificial intelligence (global optimization of LLMs).

---

## Project Directory Structure

```text
AntColonyOptimization-ACO/
│
├── main.py
├── acoData.csv
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── moduleAco.py
│   ├── statistiques.py
│   ├── visualisation.py
│   ├── csvGestion.py
│   └── tools.py
│
├── assets/
│   ├── logo.ico
│   └── logo.png
│
├── releases/
│   ├── linux/
│   │   ├── ACO
│   │   └── install.sh
│   │
│   └── windows/
│       ├── ACO.exe
│       └── note.txt
│
└── docs/
    ├── formuleACO.pdf
    └── documentationProjet.pdf
```

### Directory Explanation

- Executables -> `releases/`
- Source code -> `modules/`
- Entry point -> `main.py`
- Data -> `acoData.csv`
- Resources -> `assets/`
- Theory and documentation -> `docs/`
- Project documentation -> `README.md`

---

## Requirements

### Python

- Python 3.x
- NumPy
- Matplotlib

Dependencies can be installed using:

```bash
pip install <dependency_name>
```

### Running with Python

After installing Python, navigate to the project directory and run:

```bash
cd <directory_name>

python main.py
```

---

## IN A NUTSHELL

Ants explore paths between several cities.

They leave pheromone trails.

Good solutions are reinforced.

The system eventually finds a good path without being explicitly programmed with that solution.

---

## Additional Notes

### GitHub Repository

To retrieve the project:

```bash
git clone https://github.com/DEPOURSONIAC/ant_colony_optimization.git
```

---

### Execution / Download

#### Case 1: Linux / macOS

A compiled Linux version is available in the project.

**Building the executable:**

```bash
cd releases/linux
chmod +x install.sh && ./install.sh
```

**Running the executable:**

```bash
cd releases/linux
./ACO
```

#### Case 2: Windows

A compiled Windows version is available in the project.

**Building the executable:**

```powershell
pip3 install pyinstaller
pyinstaller --onefile --icon="assets/logo.ico" --name ACO main.py
# or
pyinstaller --onefile --icon="assets/logo.ico" --name ACO --distpath releases/windows main.py
```

**After downloading:**

Simply run the executable:

```powershell
.\ACO.exe
```

---

### Authors

- **Louis LE CAILL** — Preparatory class student.
- **DEPOURSONIAC** — Networks and Telecommunications (R&T) student, Cybersecurity track.