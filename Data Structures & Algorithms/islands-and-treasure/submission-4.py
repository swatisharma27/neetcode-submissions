class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        rows = len(grid)
        cols = len(grid[0])

        q = deque()

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            size = len(q)
            for _ in range(size):
                i, j = q.popleft()
                dist = grid[i][j] + 1

                dirs = [(-1,0), (1, 0), (0, -1), (0, 1)]
                for dr, dc in dirs:
                    nr = dr + i
                    nc = dc + j

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647:
                        grid[nr][nc] = dist
                        q.append((nr, nc))
                        
        
