# Adversarial Search Algorithms

## Overview

This assignment implements four AI search algorithms using Tic-Tac-Toe as a common game environment. The main purpose is to understand how different search techniques make decisions in two-player games.

## Algorithms Implemented

### 1. Minimax Search

Explores possible game states and selects an optimal move by assuming that both players play optimally.

### 2. Alpha-Beta Search

Improves Minimax by pruning branches that do not affect the final decision, reducing unnecessary computations.

### 3. Heuristic Alpha-Beta Search

Uses alpha-beta pruning with a limited search depth and a heuristic function to estimate the strength of a board position.

### 4. Monte-Carlo Tree Search

Uses repeated random simulations and gradually builds a search tree to identify promising moves.

## Algorithm Comparison

| Algorithm | Search Method | Optimality | Main Limitation |
|---|---|---|---|
| Minimax | Complete search | Guaranteed | High computational cost |
| Alpha-Beta | Search with pruning | Guaranteed | Depends on move ordering |
| Heuristic Alpha-Beta | Depth-limited search | Not guaranteed | Depends on heuristic quality and depth |
| MCTS | Simulation-based search | Not guaranteed with finite iterations | Depends on simulation count |

## Implementation Files

- `01_Minimax.ipynb`
- `02_Alpha_Beta.ipynb`
- `03_Heuristic_Alpha_Beta.ipynb`
- `04_Monte_Carlo_Tree_Search.ipynb`

Each notebook contains the algorithm explanation, implementation, test cases, complexity analysis and conclusion.

## Testing

The algorithms are tested using different Tic-Tac-Toe board positions to verify winning moves, defensive moves, completed games and other algorithm-specific behavior.

A fixed random seed is used in MCTS to make the test results reproducible.

## Requirements

- Python 3.12
- Jupyter Notebook or VS Code with Jupyter support

The implementations use Python's built-in libraries and do not require additional algorithm-specific packages.

## How to Run

1. Open the required notebook in VS Code or Jupyter Notebook.
2. Select the Python kernel.
3. Run all cells to view the implementation and test results.

## Conclusion

Minimax and Alpha-Beta Search provide optimal decisions for Tic-Tac-Toe. Heuristic Alpha-Beta reduces computation by limiting search depth, while MCTS uses simulations to explore promising moves.

This implementation demonstrates the differences between exhaustive, heuristic and simulation-based search techniques.