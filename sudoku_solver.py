import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Sudoku Solver")

entries = []


# Create 9x9 grid of Entry widgets
for i in range(9):
    row = []
    for j in range(9):
        e = tk.Entry(root, width=3, font=("Arial", 18), justify="center")
        e.grid(row=i, column=j, padx=2, pady=2)
        row.append(e)
    entries.append(row)


# Get board from GUI
def get_board():
    board = []

    for i in range(9):
        row = []

        for j in range(9):
            value = entries[i][j].get()

            if value == "":
                row.append(0)
            else:
                try:
                    num = int(value)

                    if num < 1 or num > 9:
                        raise ValueError

                    row.append(num)

                except ValueError:
                    messagebox.showerror(
                        "Invalid Input",
                        "Please enter numbers from 1 to 9 only."
                    )
                    return None

        board.append(row)

    return board


# Check if number placement is valid
def is_valid(board, num, pos):
    row, col = pos

    # Row
    for j in range(9):
        if board[row][j] == num and j != col:
            return False

    # Column
    for i in range(9):
        if board[i][col] == num and i != row:
            return False

    # 3x3 box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True


# Find empty cell
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j

    return None


# Backtracking solver
def solve(board):
    empty = find_empty(board)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False


# Fill solved values into GUI
def update_board(board):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].insert(0, str(board[i][j]))


# Solve button action
def solve_puzzle():
    board = get_board()

    if board is None:
        return

    if solve(board):
        update_board(board)
        messagebox.showinfo(
            "Success",
            "Sudoku solved successfully!"
        )
    else:
        messagebox.showerror(
            "No Solution",
            "Invalid puzzle or no solution exists."
        )


# Clear board
def clear_board():
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)


# Buttons
solve_button = tk.Button(
    root,
    text="Solve",
    width=15,
    command=solve_puzzle
)
solve_button.grid(row=10, column=2, columnspan=2, pady=10)

clear_button = tk.Button(
    root,
    text="Clear",
    width=15,
    command=clear_board
)
clear_button.grid(row=10, column=5, columnspan=2, pady=10)


# Start application
root.mainloop()