class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        for r in range(rows):
            # left
            self.dfs(r, 0, pacific, rows, cols, heights)
            # right
            self.dfs(r, cols-1, atlantic, rows, cols, heights)

        for c in range(cols):
            # top
            self.dfs(0, c, pacific, rows, cols, heights)
            # bottom
            self.dfs(rows-1, c, atlantic, rows, cols, heights)

        return list(pacific & atlantic)


    def dfs(self, r, c, visited, rows, cols, heights):

        # base
        if (r,c) in visited:
            return
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 

        # action - mark it visited
        visited.add((r, c))

        # logic
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        for dr, dc in dirs:
            nr = dr + r
            nc = dc + c

            if 0 <= nr < rows and 0 <= nc < cols and heights[r][c] <= heights[nr][nc]:
                self.dfs(nr, nc, visited, rows, cols, heights)