# Assisted cleanup of my stack approach; O(n) auxiliary space remains.
# LeetCode supplies ListNode.
class Solution:
    def reorderList(self, head) -> None:
        stack = []
        current = head
        while current is not None:
            stack.append(current)
            current = current.next

        left = head
        while left is not None:
            back = stack.pop()
            next_left = left.next

            if back is left or back is next_left:
                back.next = None
                break

            left.next = back
            back.next = next_left
            left = next_left
