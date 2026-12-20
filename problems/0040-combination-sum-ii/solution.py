class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        ans = []
        def partition(target, index, curAns):
            if target == 0:
                ans.append(curAns)
                return
            if index < 0:
                return

            if candidates[index] > target:
                partition(target, index - 1, curAns)
                return

            ansTwo = curAns + [candidates[index]]
            partition(target-candidates[index], index - 1, ansTwo)

            while index > 0 and candidates[index - 1] == candidates[index]:
                index -= 1

            partition(target, index - 1, curAns)

        partition(target, len(candidates) - 1, [])
        return ans
