class Solution:
    DIRECTIONS = [
        (-1, 0),
        (1, 0),
        (0, 1),
        (0, -1),
    ]
    def numIslands(self, grid: List[List[str]]) -> int:
        # Number of connected components in a graph
        # Each element is a vertex, edges are horizontal and vertical
        # Loop over each element, check if in visited, if not call DFS and islands++
        # T: O(mn), m = rows, c = cols
        # S: O(mn)
        seen = set()

        m = len(grid)
        n = len(grid[0])

        def dfs(r, c):
            if not (0 <= r < m and 0 <= c < n) \
                or (r, c) in seen \
                or grid[r][c] != '1':
                return
            seen.add((r, c))

            for d_r, d_c in self.DIRECTIONS:
                dfs(r + d_r, c + d_c)
            
        num_islands = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == '0' or (r, c) in seen:
                    continue
                
                dfs(r, c)
                num_islands += 1
        
        return num_islands

