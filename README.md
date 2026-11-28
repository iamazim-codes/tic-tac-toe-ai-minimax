# Tic-Tac-Toe AI: Minimax + Alpha-Beta Pruning

An unbeatable Tic-Tac-Toe opponent. The AI searches every possible future game with the Minimax algorithm and uses Alpha-Beta pruning to skip branches that cannot change its decision. Play in the terminal or in a Tkinter window.

Built for the TechGuide AI Internship (Project 2) to learn game theory and basic search algorithms.

## Features
- **Minimax** with depth-aware scoring: AI win = `10 - depth`, human win = `depth - 10`, draw = `0`, so the AI prefers fast wins and slow losses
- **Alpha-Beta pruning** (can be switched off for comparison)
- **Move ordering:** centre and corners are tried first, which makes pruning more effective
- **Terminal game** with score tracking and a choice of who goes first
- **GUI mode** (Tkinter): clickable board, scoreboard, "AI plays first" option, winning line highlighted
- **Compare mode:** measures plain Minimax against Alpha-Beta on the empty board

## Run
```bash
python tictactoe_ai.py              # terminal game (you are X, AI is O, cells 1-9)
python tictactoe_ai.py --gui        # game window
python tictactoe_ai.py --compare    # pruning comparison
python verify_unbeatable.py         # checks the AI against every possible human play
```
No extra libraries needed (Python 3.8+).

## Results
| Search on the empty board | Positions searched | Best move |
|---|---|---|
| Plain Minimax | 549,945 | cell 5 (centre) |
| With Alpha-Beta pruning | 16,553 | cell 5 (centre) |

Alpha-Beta gives the same answer while searching about 33 times fewer positions.

`verify_unbeatable.py` plays every possible sequence of human moves:

| Who moves first | AI wins | Draws | Human wins |
|---|---|---|---|
| Human | 368 | 153 | 0 |
| AI | 82 | 10 | 0 |
<!-- Add a screenshot of the GUI: ![demo](demo.png) -->

## Concepts learned
Game trees, adversarial search, recursion, pruning, evaluation functions.

## Limitations and future improvements
- Fixed 3x3 board, human is always X and the AI is always O
- Ideas: difficulty levels (limited search depth), larger boards, a Minimax vs Minimax mode

## Author
Mohd Azim · [LinkedIn](https://www.linkedin.com/in/mohd-azim-697514378)
