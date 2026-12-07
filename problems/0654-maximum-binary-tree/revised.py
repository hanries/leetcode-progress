# Assisted alternative: preserve my recursive approach without copying subarrays.
# LeetCode supplies TreeNode.
class Solution:
    def constructMaximumBinaryTree(self, nums):
        def build(left, right):
            # The interval includes left and excludes right.
            if left >= right:
                return None

            max_index = left
            for i in range(left + 1, right):
                if nums[i] > nums[max_index]:
                    max_index = i

            return TreeNode(
                nums[max_index],
                build(left, max_index),
                build(max_index + 1, right),
            )

        return build(0, len(nums))
