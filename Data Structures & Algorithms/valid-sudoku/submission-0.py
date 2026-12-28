class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        in_row = [set() for _ in range(9)]
        in_col = [set() for _ in range(9)]
        in_sq = [set() for _ in range(9)]

        #checks if in col or row
        for y in range(9):
            for x in range(9):
                if (board[y][x] in in_row[y]) or (board[y][x] in in_col[x]) or (board[y][x] in in_sq[((y // 3) * 3 + (x//3))]):
                    return False
                if board[y][x] != '.':
                    in_row[y].add(board[y][x])
                    in_col[x].add(board[y][x])
                    in_sq[((y // 3) * 3 + (x//3))].add(board[y][x])

        return True