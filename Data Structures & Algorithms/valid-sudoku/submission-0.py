class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # once you have checked one element - you dont need to check its entire
        # row or column. all we need to check is 9 diagonal elements + the 9
        # 9 sub-matricices. 
        # to do this with just 9 checks we will pick i,j at increments of 3
        # this will lead to one element in each sub-matrix and also in each row and 
        # column combination exhaustively

        invalid_board = False

        for i in range(0, len(board), 3):
            
            invalid_element = False
            for j in range(0, len(board), 3):
                # check i,j element for its row, column, sub-matrix


                # check row i
                invalid_row = False
                row_hash_map = {}
                for k in range(len(board[i])):   
                    if board[i][k] == ".":
                        continue
                    else :
                        if row_hash_map.get(board[i][k], []) == []:
                            # key does not exist - lets create it
                            row_hash_map[board[i][k]] = "exists"
                        else :
                            # key already exist, invalid board
                            invalid_row = True
                            break
                
                if invalid_row == True:
                    invalid_element = True
                    break


                # check column j
                invalid_column = False
                column_hash_map = {}
                for l in range(len(board[j])):
                    # iterate over element j in each row
                    if board[l][j] == ".":
                        continue
                    else :
                        if column_hash_map.get(board[l][j], []) == []:
                            # key does not exist - lets create it
                            column_hash_map[board[l][j]] = "exists"
                        else :
                            # key already exist, invalid board
                            invalid_column = True
                            break
                
                if invalid_column == True:
                    invalid_element = True
                    break
                
                # check the sub-matrix
                # get the 9 elements of the matrix
                sub_matrix = [board[i][i], board[i][i+1],board[i][i+2], 
                board[i+1][i], board[i+1][i+1], board[i+1][i+2],
                board[i+2][i], board[i+2][i+1], board[i+2][i+2]]

                sub_matrix_hash={}
                invalid_sub_matrix= False 
                for m in range(len(sub_matrix)):
                    if sub_matrix[m] == ".":
                        continue
                    else :
                        if sub_matrix_hash.get(sub_matrix[m], []) == []:
                            # does not exist, lets add it
                            sub_matrix_hash[sub_matrix[m]] = "exists"
                        else : 
                            # already exists
                            invalid_sub_matrix = True
                            break
                
                if invalid_sub_matrix == True:
                    invalid_element = True
                    break
                                  
            if invalid_element == True:
                invalid_board = True
                break
        
        if invalid_board == True:
            return False
        else :
            return True
        
                
                






