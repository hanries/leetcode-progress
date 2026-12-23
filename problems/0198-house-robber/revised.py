class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}

        def helper(i):
            if i < 0:
                return 0
            if i in memo:
                return memo[i]

            include = nums[i] + helper(i - 2)
            exclude = helper(i - 1)
            memo[i] = max(include, exclude)
            return memo[i]

        return helper(len(nums) - 1)
