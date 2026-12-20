class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        for r in range(rows):
            self.dfs(r, 0, rows, cols, heights, pacific)
            self.dfs(r, cols-1, rows, cols, heights, atlantic)

        for c in range(cols):
            self.dfs(0, c, rows, cols, heights, pacific)
            self.dfs(rows-1, c, rows, cols, heights, atlantic)

        return list(pacific & atlantic)
    

    def dfs(self, r, c, rows, cols, heights, visited):

        # base
        if (r,c) in visited:
            return 
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return

        # mark it visited
        visited.add((r, c))

        # logic
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        for dr, dc in dirs:
            nr = dr + r
            nc = dc + c
            
            if 0 <= nr < rows and 0 <= nc < cols and heights[r][c] <= heights[nr][nc]:
                self.dfs(nr, nc, rows, cols, heights, visited)
                




        
