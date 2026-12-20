
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        TC: O(m*n)
        SC: O(m*n)
        """

        fresh = 0
        minutes = 0

        rows = len(grid)
        cols = len(grid[0])

        from collections import deque
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r,c))

        if fresh == 0:
            return minutes

        while q and fresh != 0:
            size = len(q)
            minutes += 1
            for _ in range(size):
                i, j = q.popleft()

                dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for dr, dc in dirs:
                    nr = dr + i
                    nc = dc + j

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1

        if fresh != 0:
            return -1

        return minutes
