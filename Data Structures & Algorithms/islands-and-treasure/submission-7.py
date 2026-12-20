class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        TC: O(m*n)
        SC: O(m*n)
        """

        rows = len(grid)
        cols = len(grid[0])

        from collections import deque

        q = deque()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))

        while q:
            size = len(q)
            for _ in range(size):
                r, c = q.popleft()

                dirs = [(0,1),(0,-1),(1,0),(-1,0)]
                for dr, dc in dirs:
                    nr = dr + r
                    nc = dc + c

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647:
                        q.append((nr, nc))
                        grid[nr][nc] = grid[r][c] + 1
