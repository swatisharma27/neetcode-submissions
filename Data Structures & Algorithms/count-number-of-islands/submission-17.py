class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1
                    self.dfs(r, c, visited, rows, cols, grid)

        return count




    def dfs(self, r, c, visited, rows, cols, grid):

        dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        # base
        if (r, c) in visited:
            return
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 
        if grid[r][c] != "1":
            return

        # mark visited
        visited.add((r, c))


        # logic
        # dirs
        for dr, dc in dirs:
            # boundary
            nr = dr + r
            nc = dc + c

            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                self.dfs(nr, nc, visited, rows, cols, grid)










