class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Top Down dynamic programming ; Time - O(coin * amount) ; Space - O (amount)
        coins.sort()
        memo = {0:0}
        def dp(amt):
            if amt in memo:
                return memo[amt]
            minn = float("inf")
            for coin in coins:
                diff = amt - coin
                if diff<0:
                    break
                minn = min ( minn,1 + dp(diff))
            memo[amt] = minn
            return minn
        if dp(amount) < float("inf"):
            return dp(amount)
        else:
            return -1