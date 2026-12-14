class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i] = 1 + min((dp[i - c] for c in coins if i - c >= 0))
        # T: O(mn), m = amount, n = len(coins)
        # S: O(m)

        n = len(coins)
        dp = [math.inf for _ in range(amount + 1)]
        dp[0] = 0

        for i in range(1, amount + 1):
            min_coins = math.inf
            for c in coins:
                if i - c >= 0 and dp[i - c] < min_coins:
                    min_coins = dp[i - c]
            dp[i] = 1 + min_coins
        
        return dp[amount] if dp[amount] != math.inf else -1