
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        fresh = 0
        minutes = 0

        from collections import deque
        q = deque()
        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == 1:
                    fresh += 1

                elif grid[i][j] == 2:
                    q.append((i, j))

        if fresh == 0:
            return minutes

        while q and fresh != 0: 
            size = len(q)

            for _ in range(size):
                r, c = q.popleft()

                dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
                for dr, dc in dirs:
                    nr = dr + r
                    nc = dc + c


                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
            minutes += 1

        if fresh != 0:
            return -1

        return minutes

        







