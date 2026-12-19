class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        max_count = 0
        
        for i in range(rows):
            for j in range(cols):
                count = 0
                if grid[i][j] == 1:
                    q = deque()
                    q.append((i, j))
                    grid[i][j] = 0

                    while q:
                        r, c = q.popleft()
                        count += 1

                        dirs = [(0,1), (1,0), (0,-1), (-1,0)]
                        for dr, dc in dirs:
                            nr = dr + r
                            nc = dc + c

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                q.append((nr, nc))
                                grid[nr][nc] = 0

                    max_count = max(max_count, count)
        
        return max_count
