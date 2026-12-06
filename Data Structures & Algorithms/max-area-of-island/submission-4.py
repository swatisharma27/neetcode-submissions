class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        self.visited = set()

        self.dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        max_count = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in self.visited:
                    self.count = 0
                    self.dfs(i, j, rows, cols, grid)
                    max_count = max(max_count, self.count)

        return max_count


    def dfs(self, r, c, rows, cols, grid):

        # base
        if (r, c) in self.visited:
            return 
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 
        if grid[r][c] != 1:
            return

        self.visited.add((r, c))
        self.count += 1


        # logic
        for dr, dc in self.dirs:
            nr = dr + r
            nc = dc + c

            self.dfs(nr, nc, rows, cols, grid)

