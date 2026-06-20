# Sudoku Solver GUI

A Python-based Sudoku Solver application that automatically solves Sudoku puzzles using the Backtracking Algorithm. The project features an interactive graphical user interface built with Tkinter, allowing users to enter an unsolved puzzle and obtain the solution with a single click.

## Features

* Interactive 9×9 Sudoku grid
* Automatic Sudoku solving using the Backtracking algorithm
* Input validation for numbers between 1 and 9
* Solve button to fill the puzzle automatically
* Clear button to reset the board
* Detection of invalid or unsolvable puzzles
* User-friendly graphical interface
* Success and error popup messages

## Technologies Used

* Python 3
* Tkinter (GUI)
* Backtracking Algorithm

## Project Structure

```text
Sudoku_Solver_GUI/
│
├── sudoku_solver_gui.py
├── README.md
├── requirements.txt
└── screenshots/
    ├── input_grid.png
    └── solved_grid.png
```

## How to Run the Project

1. Clone or download the repository.
2. Open the project folder.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python sudoku_solver_gui.py
```

5. Enter the known numbers into the 9×9 grid.
6. Leave empty cells blank.
7. Click the **Solve** button to solve the puzzle.
8. Click the **Clear** button to reset the board.

## Sample Input

```text
7 8 0 4 0 0 1 2 0
6 0 0 0 7 5 0 0 9
0 0 0 6 0 1 0 7 8
0 0 7 0 4 0 2 6 0
0 0 1 0 5 0 9 3 0
9 0 4 0 6 0 0 0 5
0 7 0 3 0 0 0 1 2
1 2 0 0 0 7 4 0 0
0 4 9 2 0 6 0 0 7
```

## Sample Output

```text
7 8 5 4 3 9 1 2 6
6 1 2 8 7 5 3 4 9
4 9 3 6 2 1 5 7 8
8 5 7 9 4 3 2 6 1
2 6 1 7 5 8 9 3 4
9 3 4 1 6 2 7 8 5
5 7 8 3 9 4 6 1 2
1 2 6 5 8 7 4 9 3
3 4 9 2 1 6 8 5 7
```

## Algorithm Used

This project uses the Backtracking Algorithm to solve Sudoku puzzles. The algorithm recursively searches for empty cells and tries valid numbers until the puzzle is solved.

## Future Enhancements

* Generate random Sudoku puzzles
* Dark mode support
* Step-by-step solving visualization
* Timer functionality
* Save and load puzzles
* Export solved puzzles as images or PDF files

## Author

Bharath kumar Gatla