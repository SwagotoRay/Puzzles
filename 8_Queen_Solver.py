import sys

def get_user_input():
    """
    Gets and validates the user's starting queen position.
    Asks for 1-based input (1-8) and converts to 0-based index (0-7).
    """
    while True:
        try:
            row_str = input("Enter the starting row for the first queen (1-8): ")
            row = int(row_str) - 1  # Convert to 0-based index
            if not (0 <= row <= 7):
                print("Invalid input. Row must be between 1 and 8.")
                continue

            col_str = input("Enter the starting column for the first queen (1-8): ")
            col = int(col_str) - 1  # Convert to 0-based index
            if not (0 <= col <= 7):
                print("Invalid input. Column must be between 1 and 8.")
                continue
            
            return row, col
        except ValueError:
            print("Invalid input. Please enter numbers only.")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting program.")
            sys.exit()

def is_safe(board, row, col):
    """
    Checks if it's safe to place a queen at board[row] = col.
    We only need to check queens in rows 0 to row-1.
    """
    for r in range(row):
        # Get the column of the queen in a previous row
        prev_col = board[r]

        # Check for vertical attack (same column)
        if prev_col == col:
            return False
        
        # Check for diagonal attack
        # abs(row_diff) == abs(col_diff)
        if abs(r - row) == abs(prev_col - col):
            return False
            
    # If no conflicts, it's safe
    return True

def print_board(board):
    """
    Prints a visual representation of the board.
    'board' is an array of 8 numbers, e.g., [1, 3, 0, ...],
    where the index is the row and the value is the column.
    """
    print("\n  Visual Board:")
    print("    0 1 2 3 4 5 6 7 (col)")
    print("  +-----------------+")
    
    for row in range(8):
        line = f"{row} | "
        queen_col = board[row]
        for col in range(8):
            if col == queen_col:
                line += "Q "
            else:
                line += ". "
        line += "|"
        print(line)
        
    print("  +-----------------+")

def solve(row, board, solutions_list, start_row, start_col):
    """
    The main recursive backtracking function.
    - row: The current row we are trying to place a queen in.
    - board: The current state of the board (list of column placements).
    - solutions_list: A list to append valid solutions to.
    - start_row, start_col: The user's fixed starting position.
    """
    
    # Base Case: We successfully placed queens in all 8 rows.
    if row == 8:
        # We found a valid solution, add a *copy* to the list.
        solutions_list.append(list(board))
        return

    # Recursive Step:
    
    # Check if the current row is the one specified by the user
    if row == start_row:
        # We *must* place the queen at start_col.
        # Check if this placement is safe given previous rows.
        if is_safe(board, row, start_col):
            board[row] = start_col
            # Recurse to the next row
            solve(row + 1, board, solutions_list, start_row, start_col)
        # If it's not safe, this branch is invalid. We just return,
        # which prunes this entire path from the search.
    else:
        # This is a "normal" row, so we try all 8 columns.
        for col in range(8):
            # Check if placing a queen at (row, col) is safe
            if is_safe(board, row, col):
                # Place the queen
                board[row] = col
                # Recurse to the next row
                solve(row + 1, board, solutions_list, start_row, start_col)
                # We don't need to "un-place" the queen (e.g., board[row] = -1)
                # because the next iteration of the loop (col + 1)
                # will simply overwrite the value. This is backtracking.

def main():
    """
    Main function to run the 8-Queens solver.
    """
    print("--- 8-Queens Problem Solver ---")
    print("This program finds all solutions given a fixed starting queen.")
    
    # Get the user's fixed starting position
    start_row, start_col = get_user_input()
    print(f"\nSearching for solutions with a queen at (Row {start_row+1}, Col {start_col+1})...")

    # Initialize an empty list to store solutions
    solutions = []
    
    # Initialize the board state. -1 means no queen placed yet.
    board_state = [-1] * 8

    # Start the recursive solver from the first row (row 0)
    solve(0, board_state, solutions, start_row, start_col)

    # --- Display Results ---
    if not solutions:
        print("\n=============================================")
        print(f"No solution found for the starting position (Row {start_row+1}, Col {start_col+1}).")
        print("=============================================")
    else:
        print(f"\n=============================================")
        print(f"Found {len(solutions)} solution(s)!")
        print("=============================================")
        
        for i, solution in enumerate(solutions):
            print(f"\n--- Solution {i + 1} of {len(solutions)} ---")
            
            # 1. Numeric Representation
            # Convert [c0, c1, ...] to [(0, c0), (1, c1), ...]
            coords = [(r, c+1) for r, c in enumerate(solution, 1)]
            print(f"Numeric (Row, Col): {coords}")
            
            # 2. Visual Representation
            print_board(solution)

if __name__ == "__main__":
    main()