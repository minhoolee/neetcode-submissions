class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Brute force: DFS from each cell
        # T: O(mn * mn), S: O(mn)

        # Optimized DFS with two sets:
        # T: O(mn), S: O(mn)
        # Maintain two sets
        # seen set
        # reach_ocean set
        # DFS populates seen
        # if neighboring cell in reach_ocean or ocean then add to reach_ocean
        # Two passes find set union of both reach_ocean sets

        m, n = len(heights), len(heights[0])

        DIRECTIONS = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        def dfs(r, c, seen, prev_height):
            if (r, c) in seen:
                return
            if not (0 <= r < m and 0 <= c < n):
                return
            if heights[r][c] < prev_height:
                return
            seen.add((r, c))
            for d_r, d_c in DIRECTIONS:
                new_r, new_c = r + d_r, c + d_c
                dfs(new_r, new_c, seen, heights[r][c])

        pacific, atlantic = set(), set()
        for r in range(m):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, n - 1, atlantic, heights[r][n - 1])
        for c in range(n):
            dfs(0, c, pacific, heights[0][c])
            dfs(m - 1, c, atlantic, heights[m - 1][c])
        
        return list(pacific & atlantic)
                