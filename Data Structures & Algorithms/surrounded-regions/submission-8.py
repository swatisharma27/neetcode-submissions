from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows = len(board)
        cols = len(board[0])

        # left, right
        for r in range(rows):
            self.dfs(r, 0, rows, cols, board)
            self.dfs(r, cols-1, rows, cols, board)

        # top, bottom
        for c in range(cols):
            self.dfs(0, c, rows, cols, board)
            self.dfs(rows-1, c, rows, cols, board)

        # entire grid traversal
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"


    def dfs(self, r, c, rows, cols, board):

        # base
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 
        if board[r][c] != "O":
            return 


        # action
        board[r][c] = "S"


        # logic
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        for dr, dc in dirs:
            nr = dr + r
            nc = dc + c

            self.dfs(nr, nc, rows, cols, board)