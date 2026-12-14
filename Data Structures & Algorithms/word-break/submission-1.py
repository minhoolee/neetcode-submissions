class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i] = true if s[0..i) can be split into words with wordDict
        # dp[i] = true if dp[j] is true for any j < i and s[j..i) in wordDict
        # T:O(n^2), S:O(n+m), n = len(s), m = len(wordDict)
        # Test cases:
        # Input: s = "applepen", wordDict = ["apple","pen","ape"]
        # Expected: true
        # s    [a, p, p, l, e, p, e, n]
        # i    [0, 1, 2, 3, 4, 5, 6, 7, 8]
        # dp = [T, F, F, F, F, T, F, F, T]
        # words = {"apple", "pen", "ape"}
        # s[5:8] = pen
        words = set(wordDict)
        n = len(s)
        dp = [False for _ in range(n + 1)]
        dp[n] = True
        for i in range(n - 1, -1, -1):
            for word in words:
                if s[i:i + len(word)] == word and dp[i + len(word)]:
                    dp[i] = True
                    break
        return dp[0]