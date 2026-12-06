# Reorder List

[LeetCode problem](https://leetcode.com/problems/reorder-list/) · December 6, 2026 (date of this journal entry)

## My original reasoning

```text
Looking at the problem, I think one way to do it is to have a reversed copy, and then insert the nodes into the original linked list every other one, stop when the length equals to the original list. But the problem asks for modify the head in-place, meaning we can't just create a new list in the reverse order. But it's fine. I think we need to first get a pointer all the way to the end. The left pointer moves to the right, and the right pointer moves left. But how do we move the right pointer backwards? A way to do it is by using stack, when the right pointer moves through the list for the first time, we can add it to a stack. Then pop them in order. Then the end condition could be that when left is not in the stack anymore. meaning it has already been popped.
This algorithm should work, but there is a memory limit exceeded error, which means there is probably a loop somewhere. After reviewing the cases in more detail, my termination condition needs to get more specific. If the linked list is even numbered, then eventually, the back pointer and the temp pointer would reference the same node, and we should just end it there; if the list is odd numbered, then the back pointer and the left pointer would reference the same node, and we should end it there.
```

## My original code

[Original attempt](original.py.txt), with paste formatting normalized. My notes describe a memory limit exceeded error in an earlier attempt. I haven't recorded a LeetCode submission result for this version.

## Review with assistance

The stack lets me access nodes from the back without walking backward through a singly linked list. It stores references to the existing nodes, so I can change their links without making a second copy of the list. Modifying the list in place doesn't by itself mean I used O(1) extra space: this stack still uses O(n) space.

My two stopping cases handle the meeting point correctly. With an odd number of nodes, `back` and `left` are the same node. With an even number, `back` is the node immediately after `left`, which I saved as `temp`. In either case, setting `back.next = None` makes the final node the tail. Without that cut, old links can leave a cycle.

For example, `[1, 2, 3, 4, 5]` becomes `[1, 5, 2, 4, 3]` and stops when both pointers reach node 3. With `[1, 2, 3, 4]`, it becomes `[1, 4, 2, 3]` and stops when `back` and `temp` both refer to node 3. These are comparisons of node identity, so `is` expresses the intent more directly than `==`. Equal node values alone wouldn't mean the pointers had met.

The original implementation reorders the nodes correctly. Its return value needs a small cleanup: the method asks for `None`, but `return dummy.next` returns the head. I can remove the dummy node and that return statement because the original head remains the first node and the links already carry the result.

## Assisted cleanup

[Cleaned-up stack version](revised.py) keeps my algorithm, removes the dummy, uses identity checks, and returns None implicitly. The variable `next_left` names the forward link I need to save before changing `left.next`.

## Complexity and a possible next step

Both versions take O(n) time and O(n) auxiliary space. Each node enters the stack once, and the rewiring loop processes about half of them.

To reduce extra space to O(1), I could find the midpoint with slow and fast pointers, split the list, reverse the second half, and merge the two halves alternately. That would reuse the linked-list techniques from my earlier entries. I haven't included that approach as my original solution.
