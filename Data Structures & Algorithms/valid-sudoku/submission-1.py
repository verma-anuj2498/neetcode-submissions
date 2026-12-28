class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [[] for i in range(9)]
        column = [[] for i in range(9)]
        box = [[] for i in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] != '.':
                    if board[i][j] not in row[i]:
                        row[i].append(board[i][j])
                    else:
                        return False
                    b_num = ((i//3)*3)+(j//3)
                    if board[i][j] not in box[b_num]:
                        box[b_num].append(board[i][j])
                    else:
                        return False
                if board[j][i] != '.':
                    if board[j][i] not in column[i]:
                        column[i].append(board[j][i])
                    else:
                        return False
        return True

                
                


        