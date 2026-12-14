class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # DFS with visited array
        # For every node not in visited, DFS, set to X if any neighbors reached out of bounds
        # T: O(mn)
        # S: O(mn)

        m, n = len(board), len(board[0])
        def in_bounds(r, c):
            return 0 <= r < m and 0 <= c < n

        visited = set()
        DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if (r, c) in visited:
                return
            if not in_bounds(r, c):
                return
            if board[r][c] == 'X':
                return
                
            visited.add((r, c))

            for d_r, d_c in DIRECTIONS:
                new_r, new_c = r + d_r, c + d_c
                dfs(new_r, new_c)
        
        for r in range(m):
            dfs(r, 0)
            dfs(r, n - 1)
        for c in range(n):
            dfs(0, c)
            dfs(m - 1, c)
        
        for r in range(m):
            for c in range(n):
                if (r, c) not in visited:
                    board[r][c] = 'X'

            