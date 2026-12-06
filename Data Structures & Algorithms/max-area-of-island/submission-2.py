class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        
        max_count = 0

        for i in range(rows):
            for j in range(cols):
                count = 0

                if grid[i][j] == 1:
                    grid[i][j] = 0
                    q = deque()
                    q.append((i, j))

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

                    max_count = max(count, max_count)
        return max_count
                    