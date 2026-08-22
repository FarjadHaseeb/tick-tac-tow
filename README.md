# tick-tac-tow
a simple game in python for 2 players

## Features

* Two-player gameplay
* Player `X` and Player `O`
* 3×3 game board
* Detects winning combinations
* Detects draws
* Prevents players from selecting an occupied position

## Requirements

* Python 3.x

No external libraries are required.

## How to Run

Save the Python code as:

```text
tic_tac_toe.py
```

Then run:

```bash
python tic_tac_toe.py
```

## How to Play

The board positions are numbered from **1 to 9**:

```text
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
```

Player `X` starts the game.

When prompted, enter a number from `1` to `9` to place your mark.

Example:

```text
Player X, enter position (1-9): 5
```

Players take turns until one player wins or the game ends in a draw.

## Winning Conditions

A player wins by getting three of their marks in a row:

* Horizontal
* Vertical
* Diagonal

For example:

```text
X | X | X
--+---+--
O |   | O
--+---+--
  | O |
```

## Concepts Used

This project demonstrates basic Python concepts:

* Lists
* Functions
* `if` statements
* `for` loops
* `input()`
* Type conversion with `int()`
* List indexing
* Conditional expressions
* Basic game logic

## Project Structure

```text
tic-tac-toe/
│
├── tic_tac_toe.py
└── README.md
```

## Future Improvements

Possible improvements include:

* Add input validation
* Add a restart option
* Add a single-player mode
* Add an AI opponent
* Add score tracking
* Create a graphical interface

