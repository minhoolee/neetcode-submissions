class Solution:
    DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    def exist(self, board: List[List[str]], word: str) -> bool:
        # DFS / backtracking
        # T: O(mn * 4 * w), w = len(word)
        # S: O(w)
        # helper function with r, c and word_i
        # if all the directions return false, then continue
        # call helper for every r, c in board
        m = len(board)
        n = len(board[0])
        def dfs(row: int, col: int, word_i: int, seen: set) -> bool:
            if not (0 <= row < m and 0 <= col < n) \
                or board[row][col] != word[word_i] \
                or (row, col) in seen:
                return False
            seen.add((row, col))
            if word_i == len(word) - 1:
                return True
            for d_r, d_c in self.DIRS:
                new_row, new_col = row + d_r, col + d_c
                if dfs(new_row, new_col, word_i + 1, seen):
                    return True
            seen.remove((row, col))
            return False
        for r in range(m):
            for c in range(n):
                seen = set()
                if dfs(r, c, 0, seen):
                    return True
        return False