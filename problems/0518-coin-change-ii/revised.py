class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        memo = {}
        i = len(coins) - 1

        def helper(amount, i):
            if amount == 0:
                return 1
            if i < 0 or amount < 0:
                return 0
            key = (amount, i)
            if key in memo:
                return memo[key]

            last = coins[i]

            with_last = helper(amount - last, i)
            without_last = helper(amount, i - 1)

            memo[key] = with_last + without_last

            return memo[key]

        return helper(amount, i)
