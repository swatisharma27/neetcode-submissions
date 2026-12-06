class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    self.dfs(grid, r, c, rows, cols)
        return count
        

    def dfs(self, grid, i, j, rows, cols):

        # base
        if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] == "0":
            return 

        # action - mark it visited
        grid[i][j] = "0"

        # logic
        dirs = [(0,1), (1,0), (-1,0), (0,-1)]
        for dr, dc in dirs:
            nr = i + dr
            nc = j + dc
            self.dfs(grid, nr, nc, rows, cols)






    
        

    