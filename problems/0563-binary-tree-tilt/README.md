# Binary Tree Tilt

[LeetCode problem](https://leetcode.com/problems/binary-tree-tilt/) · December 3, 2026 (date of this journal entry)

## My original reasoning

```text
the basic idea is to find the sum of left, sum of right, substract, abs. and then sum all the differences
I noticed that the "tilt" of a child node does not necesarrily tell us about the tilt of the parent node
I also don't want to use a nested recursion, which would be O(n^2). So at each node, i would compare the left sum and right sum, also return a sum, which is currNode + leftsum + rightsum, and this would be one of the branch sum for the parent
```

## My original code

[Original solution](original.py.txt), with paste formatting normalized. The reasoning and implementation are my original entry. LeetCode supplies TreeNode and Optional. I haven't recorded a submission result here.

## Review with assistance

My helper returns the sum of every value in the current subtree. Once both children return their sums, I have everything I need to calculate this node's tilt. I add that tilt to `self.ans`, then return `sumLeft + sumRight + root.val` for the parent to use.

This is bottom-up recursion. I visit each node once, so the algorithm takes O(n) time and O(h) auxiliary space for the call stack. Recomputing subtree sums separately at every node could take O(n²) time in the worst case. Defining a helper inside another function wouldn't itself cause that cost; repeating the same work would.

The code is already correct. One small cleanup is to replace the conditional block with:

```python
self.ans += abs(sumLeft - sumRight)
```

When the sums are equal, that adds zero. The condition and temporary `tilt` variable aren't needed. This changes neither the algorithm nor its complexity.

I reset `self.ans` at the beginning of each `findTilt` call, so reusing the same Solution instance doesn't carry over the previous total.
