def print_board(board):
    print("=" * 25)
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- " * 12)
        row = ""
        for j in range(9):
            if j % 3 == 0 and j != 0:
                row += "| "
            
            val = board[i][j]
            if val == 0:
                row += ". "
            else:
                row += str(val) + " "
        print(row)
    print("=" * 25)

def solve(board):
    import copy
    my_board = copy.deepcopy(board)
    
    while True:
        print_board(my_board)

        remaining = sum(row.count(0) for row in my_board)
        if remaining == 0:
            print("Board is full!")
            break
            
        print(f"Remaining cells: {remaining}")
        print("Enter 'submit' to finish, or enter row, col, and value (1-9).")
        print("Example: '1 5 9' sets row 1, column 5 to 9. (1-indexed)")
        
        cmd = input("> ").strip().lower()
        if cmd == 'submit' or cmd == 'quit':
            break
            
        parts = cmd.split()
        if len(parts) == 3:
            try:
                r = int(parts[0]) - 1
                c = int(parts[1]) - 1
                v = int(parts[2])
                
                if 0 <= r < 9 and 0 <= c < 9 and 0 <= v <= 9:
                    if board[r][c] != 0 and v != board[r][c]:
                        print("Cannot overwrite original clues!")
                    else:
                        my_board[r][c] = v
                else:
                    print("Invalid coordinates or value. Keep between 1-9.")
            except ValueError:
                print("Please enter integers.")
        else:
            print("Invalid format. Use 'row col val'.")
            
    return my_board
