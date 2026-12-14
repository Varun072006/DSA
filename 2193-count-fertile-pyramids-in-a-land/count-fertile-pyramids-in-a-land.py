class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        row, col = len(grid), len(grid[0])
        ans = 0

        @cache
        def dfs(r, c):
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] == 0:
                return 0
            if r == row-1 or grid[r+1][c] == 0:
                return 1

            return 1 + min(dfs(r+1, c-1), dfs(r+1, c+1))
            
        for i in range(0, row, 1):
            for j in range(0, col, 1):
                h = dfs(i, j)
                ans += max(0, h-1)
        
        grid.reverse()
        dfs.cache_clear()

        for i in range(0, row, 1):
            for j in range(0, col, 1):
                h = dfs(i, j)
                ans += max(0, h-1)
        
        return ans