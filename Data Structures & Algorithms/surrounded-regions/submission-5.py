from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows = len(board)
        cols = len(board[0])

        for r in range(rows):
            self.dfs(r, 0, rows, cols, board)
            self.dfs(r, cols-1, rows, cols, board)

        for c in range(cols):
            self.dfs(0, c, rows, cols, board)
            self.dfs(rows-1, c, rows, cols, board)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                if board[r][c] == "S":
                    board[r][c] = "O"


    def dfs(self, r, c, rows, cols, board):

        # base
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 
        if board[r][c] != "O":
            return 


        # mark it visited
        board[r][c] = "S"


        # logic
        # dirs
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in dirs:
            nr = dr + r
            nc = dc + c
            # boundary conditions
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                self.dfs(nr, nc, rows, cols, board)





