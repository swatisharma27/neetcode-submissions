class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        from collections import deque

        rows = len(grid)
        cols = len(grid[0])
        max_count = 0

        for r in range(rows):
            for c in range(cols):
                count = 0

                if grid[r][c] == 1:
                    grid[r][c] = 0
                    q = deque()
                    q.append((r, c))

                    while q:
                        r, c = q.popleft()
                        count += 1

                        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                        for dr, dc in dirs:
                            nr = dr + r
                            nc = dc + c

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                grid[nr][nc] = 0
                                q.append((nr, nc))

                max_count = max(max_count, count)

        return max_count





