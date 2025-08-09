# Harvard Introduction to AI - Search Algorithms

This repository contains Python implementations of classical and adversarial search algorithms, including maze solvers and Tic-Tac-Toe.

## Structure

- `classical-search/`  
  Classical search algorithms and maze solvers.
  - `A_star.py` - A* search algorithm
  - `Djkstra.py` - Dijkstra's algorithm
  - `GBFS.py` - Greedy Best-First Search
  - `maze.py`, `maze1.py` - Maze environment and basic search
  - `main.py`, `mainAstar.py`, `mainGBFS.py` - Entry points for running algorithms
  - `assets/` - Maze and terrain text files

- `adversarial-search/`  
  Adversarial search algorithms.
  - `main.py` - Entry point for adversarial search
  - `tic_tac_toe.py` - Tic-Tac-Toe agent and board

## Usage

### Classical Search

Run a search algorithm on a maze or terrain file:

```sh
python classical-search/main.py maze1.txt

```

Maze and terrain files are located in `classical-search/assets/`.

### Adversarial Search

Run the Tic-Tac-Toe agent:

```sh
python adversarial-search/main.py
```

## Assets

Maze and terrain files for testing algorithms are in `classical-search/assets/`:
- `maze1.txt`, `maze2.txt`, `maze3.txt`, `maze4.txt`
- `terrain.txt`, `terrain2.txt`, `terrain3.txt`

## Requirements

- Python 3.10+
- No external dependencies required

## License

MIT License
