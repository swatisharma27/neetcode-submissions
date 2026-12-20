class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
       
        rows = len(grid)
        cols = len(grid[0])

        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    self.dfs(r, c, rows, cols, grid)

        return count

    def dfs(self, r, c, rows, cols, grid):

        # base
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return

        # action - mark it visited
        grid[r][c] = "0"

        # logic
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        for dr, dc in dirs:
            nr = dr + r
            nc = dc + c
            
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                self.dfs(nr, nc, rows, cols, grid)


