class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
       
        from collections import deque

        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == "1":
                    count += 1
                    q = deque()
                    q.append((i, j))
                    grid[i][j] = "0"

                    while q:
                        r, c = q.popleft()

                        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                        for dr, dc in dirs:
                            nr = dr + r
                            nc = dc + c

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                q.append((nr, nc))
                                grid[nr][nc] = "0"


        return count 


                    
