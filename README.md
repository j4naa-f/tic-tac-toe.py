# tic-tac-toe.py
CSE 211 python programming final project
# Tic-Tac-Toe with Scoreboard and Rule-Based CPU

A console-based 3×3 Tic-Tac-Toe game built in Python (standard library only) as the final project for **CSE 211: Computer Programming** at the **Egypt-Japan University of Science and Technology (EJUST) — Faculty of Engineering, CSE Department**.

## Overview
The game supports two play modes across multiple rounds, tracks session statistics on a scoreboard, and implements a deterministic, rule-based AI opponent that evaluates hypothetical moves on a copied board without mutating the live game state.

## Game Modes
1. **Player vs. Player (PvP):** Two players alternate turns on the same console (`X` and `O`). The scoreboard tracks Player 1 wins, Player 2 wins, and draws.
2. **Player vs. Computer (PvC):** The human plays `X` and the CPU plays `O`. The scoreboard tracks wins, losses, and draws from the human player's perspective.

## Rule-Based CPU Priority Order
On each turn in PvC mode, the computer evaluates options strictly in the following order and plays the first applicable move:
1. **Win:** Complete a winning line of three if available immediately.
2. **Block:** Block the human player if they could win on their next turn.
3. **Center:** Take the center cell `(2, 2)` if it is free.
4. **Corner:** Take any available corner cell.
5. **Fallback:** Take any remaining open cell.

## Key Features & Edge-Case Handling
- **Formatted Board Display:** Prints a clean 3×3 grid with row and column numbers (`1–3`) after every move.
- **Dynamic Win & Draw Detection:** Checks all rows, columns, and diagonals iteratively using loops (no hardcoded winning-line checks).
- **Multi-Round Scoreboard & Replay Loop:** Updates and displays wins, losses, and draws after every round, then prompts to play again.
- **Comprehensive Input Validation:** Safely handles bad input without crashing and re-prompts the user:
  - Non-integer input (letters or symbols)
  - Empty input (pressing Enter)
  - Wrong number of arguments (fewer or more than two numbers)
  - Out-of-range coordinates (outside `1–3`)
  - Already occupied cells
  - Invalid mode selection or replay responses (`y`/`n`)

## Technical Implementation
- **Board Representation:** 3×3 nested list.
- **Control Flow & Loops:** `for` loops with `enumerate()` for board rendering and win checking; flag-controlled `while` loops with `break` for game and replay flow.
- **Error Handling:** `try`/`except ValueError` blocks for safe integer parsing.
- **Modular Functions:**
  - `create_board()` — Builds and returns an empty 3×3 board.
  - `display_board(board)` — Prints the formatted grid with coordinates.
  - `get_lines(board)` & `check_winner(board, mark)` — Iteratively checks rows, columns, and diagonals for a win.
  - `is_board_full(board)` — Detects draw conditions.
  - `get_move(board, question)` — Reads, validates, and converts 1-based user input to 0-based indices.
  - `copy_board(board)` & `find_winning_move(board, mark)` — Evaluates hypothetical moves on a copied board.
  - `cpu_move(board, cpu_mark, human_mark)` — Selects the CPU's move following the 5-step priority order.
  - `play_round(mode)` — Runs a single round and returns the result.
  - `create_scores()`, `update_scores()`, `show_result()`, `show_scoreboard()` — Manages and displays session statistics.
  - `choose_mode()`, `ask_yes_no()`, `main()` — Coordinates mode selection, rounds, and replay logic.
- **Dependencies:** Python 3 standard library only (no third-party packages).

## Sample Output
```text
Select mode:
1. Player vs. Player
2. Player vs. Computer
Choice: 2

   1   2   3
1  X | O |  
  ---+---+---
2    | X |  
  ---+---+---
3  O |   |  

Your move (row column): 3 1
That cell is already taken. Try again.
Your move (row column): a b
Please enter two whole numbers between 1 and 3.
Your move (row column): 3 3

You win this round!

--- Scoreboard ---
Wins: 2   Losses: 1   Draws: 1

Play again? (y/n): n
