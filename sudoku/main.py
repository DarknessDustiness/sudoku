import time
import copy
import sys

import os

playerfile = ['bot']

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

exec(f'import {playerfile[0]}')
exec(f'solve = {playerfile[0]}.solve')

def load_puzzles(filepath):
    puzzles = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if len(line) == 81:
                board = []
                for i in range(9):
                    row = []
                    for j in range(9):
                        char = line[i * 9 + j]
                        if char == '.' or char == '0':
                            row.append(0)
                        else:
                            row.append(int(char))
                    board.append(row)
                puzzles.append(board)
    return puzzles

def is_valid_board(original, solved):
    try:
        if len(solved) != 9 or any(len(row) != 9 for row in solved):
            return False, "Invalid board dimensions"
        for r in range(9):
            for c in range(9):
                val = solved[r][c]
                if not isinstance(val, int) or val < 0 or val > 9:
                    return False, f"Invalid value at ({r}, {c}): {val}"
                if original[r][c] != 0 and original[r][c] != solved[r][c]:
                    return False, f"Original number changed at ({r}, {c})"
        correct_spots = 0
        total_spots_needed = 0

        for r in range(9):
            for c in range(9):
                if original[r][c] == 0:
                    total_spots_needed += 1

        errors = 0
        for i in range(9):
            row_vals = [solved[i][c] for c in range(9) if solved[i][c] != 0]
            if len(row_vals) != len(set(row_vals)): errors += 1

            col_vals = [solved[r][i] for r in range(9) if solved[r][i] != 0]
            if len(col_vals) != len(set(col_vals)): errors += 1

        for br in range(3):
            for bc in range(3):
                box_vals = []
                for r in range(3):
                    for c in range(3):
                        v = solved[br*3+r][bc*3+c]
                        if v != 0: box_vals.append(v)
                if len(box_vals) != len(set(box_vals)): errors += 1

        if errors > 0:
            return False, "Board contains conflicts"

        filled = 0
        for r in range(9):
            for c in range(9):
                if original[r][c] == 0 and solved[r][c] != 0:
                    filled += 1

        return True, filled / max(1, total_spots_needed)
    except Exception as e:
        return False, str(e)

def evaluate_bot(puzzles):
    total_time = 0.0
    total_accuracy = 0.0
    
    print(f"Evaluating solver on {len(puzzles)} puzzles...")
    
    for i, puzzle in enumerate(puzzles):
        board_copy = copy.deepcopy(puzzle)
        
        start_time = time.time()
        try:
            solved_board = solve(board_copy)
        except Exception as e:
            print(f"Puzzle {i+1}: Bot crashed - {e}")
            solved_board = board_copy
            
        end_time = time.time()
        time_taken = end_time - start_time
        
        valid, accuracy_or_msg = is_valid_board(puzzle, solved_board)
        
        if valid:
            accuracy = accuracy_or_msg
            print(f"Puzzle {i+1}: Accuracy = {accuracy*100:.2f}%, Time = {time_taken:.4f}s")
        else:
            accuracy = 0.0
            print(f"Puzzle {i+1}: Invalid submission ({accuracy_or_msg}). Time = {time_taken:.4f}s")
            
        total_time += time_taken
        total_accuracy += accuracy

    avg_time = total_time / len(puzzles)
    avg_accuracy = total_accuracy / len(puzzles)
    
    print("\n" + "="*30)
    print("FINAL RESULTS")
    print("="*30)
    print(f"Average Accuracy: {avg_accuracy*100:.2f}%")
    print(f"Average Time:     {avg_time:.4f}s")
    print(f"Total Time:       {total_time:.4f}s")
    print("="*30)

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    puzzles = load_puzzles(os.path.join(base_dir, 'puzzles.txt'))
    if not puzzles:
        print("No puzzles found in puzzles.txt")
        sys.exit(1)
        
    evaluate_bot(puzzles)
