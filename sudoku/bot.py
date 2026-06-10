def solve(board):
    """
    This is where you must implement your bot
    
    Args:
        board: 9x9 2D list representing the Sudoku board. 
               0 represents an empty cell.
               
    Returns:
        A 9x9 2D list where empty cells are filled appropriately.
    """

    # you might want to copy the board to avoid modifying the input directly if you do trial and error
    import copy
    my_board = copy.deepcopy(board)
    print("solving started")


    def insquare(r, c, num):
        boxr=(r//3)*3
        boxc=(c//3)*3
        for i in range(3):
            for j in range(3):
                if my_board[boxr+i][boxc+j] == num:
                    return True
        return False


    def value_valid(r, c, num):

        for i in range(9):
            if my_board[r][i] == num:
                return False
        for i in range(9):
            if my_board[i][c] == num:
                return False
        if insquare(r, c, num):
            return False
        return True
            



    def find_val(r,c):
        val = []
        for num in range(1, 10):
            if value_valid(r,c,num):
                val.append(num)
        return val


    ''' def update_board():
        
        my_board[next_upd[0]][next_upd[1]]=next_upd[2]
        cand_list.remove(next_upd[2])'''

    def absolute_solver():  #for the OGs who get the reference, 3 cheers!! long live glich studios. i wanna write code for uzi someday <3
        cand_list=[]
        for i in range(9):
            for j in range(9):
                if my_board[i][j] == 0:
                    val = find_val(i, j)
                    cand_list.append([i,j]+ val)
                else:
                    continue

        if cand_list == []:
            return True #wait what?       
      
        next_upd = min(cand_list, key=lambda x: len(x))
        r, c = next_upd[0], next_upd[1]
        checker=next_upd[2:]

        if checker == []:
            return False    
        
        for upd_val in checker:
            my_board[r][c] = upd_val
            if absolute_solver():
                return True 
            my_board[r][c] = 0

        return False

    absolute_solver()
  
    # implement your Sudoku solving algorithm here
    
    return my_board
