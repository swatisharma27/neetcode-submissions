class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        from collections import deque

        rows = len(grid)
        cols = len(grid[0])
        dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        fresh = 0
        minutes = 0
        q = deque()

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1:
                    fresh += 1

                if grid[r][c] == 2:
                    q.append((r, c))
                    grid[r][c]= 0

        if fresh == 0:
            return 0

        while q and fresh != 0:
            size = len(q)
            
            for _ in range(size):
                i, j = q.popleft()

                for dr, dc in dirs:
                    nr = dr + i
                    nc = dc + j

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr, nc))
                        fresh -= 1
            minutes += 1

        if fresh != 0:
            return -1

        return minutes
