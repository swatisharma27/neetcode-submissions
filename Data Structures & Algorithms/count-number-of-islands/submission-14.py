class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        count = 0
        self.visited = set()

        self.dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i, j) not in self.visited:
                    self.dfs(i, j, rows, cols, grid)
                    count += 1
        return count



    def dfs(self, r, c, rows, cols, grid):

        # base
        if (r, c) in self.visited:
            return 
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] != "1":
            return

        self.visited.add((r, c))

        for dr, dc in self.dirs:
            nr = dr + r
            nc = dc + c
            self.dfs(nr, nc, rows, cols, grid)





