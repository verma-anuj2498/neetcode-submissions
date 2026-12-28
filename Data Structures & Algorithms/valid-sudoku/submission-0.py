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
                        print(f'duplicate in row {board[i][j]}, {row[i]}')
                        return False
                    b_num = ((i//3)*3)+(j//3)
                    if board[i][j] not in box[b_num]:
                        box[b_num].append(board[i][j])
                    else:
                        print(f'duplicate in box {board[i][j]}, {box[b_num]}')
                        return False
                if board[j][i] != '.':
                    if board[j][i] not in column[i]:
                        column[i].append(board[j][i])
                    else:
                        print(f'duplicate in column {board[j][i]}, rw: {j}, cl: {i} {column[i]}')
                        return False
                    # b_num = ((j//3)*3)+(i//3)
                    # box[b_num].append(board[j][i])
        print('r: ',row)
        print('c: ',column)
        print('bx: ', box)
        return True

                
                


        