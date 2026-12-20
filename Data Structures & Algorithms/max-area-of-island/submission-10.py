class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        from collections import deque

        rows = len(grid)
        cols = len(grid[0])

        max_area = 0

        for r in range(rows):
            for c in range(cols):
                count = 0
                if grid[r][c] == 1:
                    q = deque()
                    q.append((r, c))
                    grid[r][c] = 0

                    while q:
                        i, j = q.popleft()
                        count += 1

                        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
                        for dr, dc in dirs:
                            nr = dr + i
                            nc = dc + j

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                q.append((nr, nc))
                                grid[nr][nc] = 0

                    max_area = max(max_area, count)

        return max_area
