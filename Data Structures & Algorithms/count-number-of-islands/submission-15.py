class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        from collections import deque

        rows = len(grid)
        cols = len(grid[0])
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        count = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == "1":
                    q = deque()
                    q.append((r, c))
                    count += 1
                    grid[r][c] = "0"

                    while q:
                        i, j = q.popleft()

                        for dr, dc in dirs:
                            nr = dr + i
                            nc = dc + j

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                q.append((nr, nc))
                                grid[nr][nc] = "0"


        return count



