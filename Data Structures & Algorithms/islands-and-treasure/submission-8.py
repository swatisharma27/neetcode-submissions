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
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        
        while q:
            size = len(q)
            for _ in range(size):
                i, j = q.popleft()

                dirs = [(0,1),(0,-1),(1,0),(-1,0)]
                for dr, dc in dirs:
                    nr = dr + i
                    nc = dc + j

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647:
                        grid[nr][nc] = grid[i][j] + 1
                        q.append((nr, nc))

        