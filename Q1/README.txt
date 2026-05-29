README.txt

AI SEARCH ALGORITHMS USING THE NIM GAME

------------------------------------------------------------
1. INTRODUCTION
------------------------------------------------------------

This project demonstrates the implementation of four important Artificial Intelligence game-search algorithms using the Nim Game.

Implemented Algorithms:

1. Minimax Search
2. Alpha-Beta Pruning
3. Heuristic Alpha-Beta Search
4. Monte-Carlo Tree Search (MCTS)

Programming Language Used:

- Python 3

------------------------------------------------------------
2. ABOUT THE NIM GAME
------------------------------------------------------------

The Nim Game is a classic mathematical and strategic game commonly used in Artificial Intelligence and Game Theory.

Game Rules:

- A pile contains a fixed number of stones.
- Two players take turns removing stones.
- A player can remove:
  - 1 stone
  - 2 stones
  - 3 stones
- The player who removes the last stone wins.

Example:

Initial stones = 10

Player 1 removes 2 stones.
Remaining = 8

Player 2 removes 3 stones.
Remaining = 5

The game continues until all stones are removed.

------------------------------------------------------------
3. WHY THE NIM GAME IS USED IN AI
------------------------------------------------------------

The Nim Game is widely used for teaching AI search algorithms because:

- It is simple to understand.
- It has deterministic rules.
- It supports adversarial search.
- The game tree is easy to generate.
- It demonstrates decision-making clearly.

The game provides an excellent environment for understanding:

- Optimal move selection
- Recursive game-tree exploration
- Search optimization
- Probabilistic simulations

------------------------------------------------------------
4. PROJECT STRUCTURE
------------------------------------------------------------

The Python program contains:

1. Nim game implementation
2. Minimax algorithm
3. Alpha-Beta pruning algorithm
4. Heuristic Alpha-Beta search
5. Monte-Carlo Tree Search
6. Test cases
7. Main execution block

------------------------------------------------------------
5. ALGORITHM OVERVIEW
------------------------------------------------------------

A. MINIMAX SEARCH

Minimax recursively explores all possible future game states.

- Maximizing player attempts to maximize score.
- Minimizing player attempts to minimize score.

Advantages:

- Guarantees optimal move.

Disadvantages:

- Computationally expensive.

------------------------------------------------------------

B. ALPHA-BETA PRUNING

Alpha-Beta pruning improves Minimax efficiency by removing unnecessary branches.

Advantages:

- Faster execution.
- Produces same result as Minimax.

------------------------------------------------------------

C. HEURISTIC ALPHA-BETA SEARCH

Heuristic search limits the search depth and estimates board quality using an evaluation function.

In this project:

- Positions where stones are multiples of 4 are considered weak positions.

Advantages:

- Faster for larger problems.
- Reduces computational cost.

------------------------------------------------------------

D. MONTE-CARLO TREE SEARCH (MCTS)

MCTS uses random simulations to estimate the best move.

Main Phases:

1. Selection
2. Expansion
3. Simulation
4. Backpropagation

Advantages:

- Handles large search spaces efficiently.
- Used in modern game AI.

------------------------------------------------------------
6. SYSTEM REQUIREMENTS
------------------------------------------------------------

Software Requirements:

- Ubuntu Linux
- Python 3.x

------------------------------------------------------------
7. HOW TO RUN THE PROGRAM
------------------------------------------------------------

Step 1: Open Terminal

Step 2: Navigate to the project directory

Example:

cd ~/Desktop

Step 3: Run the Python program

python3 game_search.py

------------------------------------------------------------
8. EXPECTED OUTPUT
------------------------------------------------------------

===== TESTING MINIMAX =====
Best move: 3

===== TESTING ALPHA-BETA =====
Best move: 2

===== TESTING HEURISTIC SEARCH =====
Heuristic move: 3

===== TESTING MCTS =====
MCTS move: 2

All test cases executed successfully.

------------------------------------------------------------
9. TEST CASES
------------------------------------------------------------

The program includes separate test cases for:

- Minimax
- Alpha-Beta Pruning
- Heuristic Search
- MCTS

Assertions are used to verify correctness.

------------------------------------------------------------
10. APPLICATIONS OF THESE ALGORITHMS
------------------------------------------------------------

These algorithms are widely used in:

- Chess engines
- Robotics
- Strategic planning
- Reinforcement learning
- Decision-making systems
- Game AI

------------------------------------------------------------
11. CONCLUSION
------------------------------------------------------------

This project demonstrates the implementation and working of important AI game-search algorithms using the Nim Game.

The project successfully shows:

- Recursive game-tree exploration
- Search optimization
- Heuristic evaluation
- Simulation-based search

The implementations are tested and verified using multiple test cases.

------------------------------------------------------------
END OF README
------------------------------------------------------------
