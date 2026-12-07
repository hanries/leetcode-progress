# Maximum Binary Tree

[LeetCode problem](https://leetcode.com/problems/maximum-binary-tree/) · December 7, 2026 (date of this journal entry)

## My original reasoning

```text
This problem requires some recursive thinking. Given the nums array, we first need to find the largest number. And call the recursive method on the left and the right, passing in the left subarray and the right subarray respectively. The base cases are just when the list has a length of 1, which returns the node, and if the list is empty, then attach None
```

## My original code

[Original solution](original.py.txt), with paste formatting normalized. LeetCode supplies TreeNode. I haven't recorded a LeetCode submission result here.

## Review with assistance

My recursive function returns the maximum binary tree for the subarray it receives. I find its largest value, build a tree from each side, and attach those trees to a new node containing that value. Each call gets a smaller subarray, so the recursion eventually reaches an empty list.

I described a separate base case for a single element, but my implementation doesn't need one. With one element, both slices are empty. Both calls return None, and the final line creates the leaf. The comment about the recursive case being for lists longer than one could therefore say "nonempty lists."

I could also start the maximum search at index 1 because index 0 is already the candidate. That avoids one comparison per nonempty call without changing the algorithm's complexity.

## Complexity

The repeated maximum search takes O(n²) time in the worst case. For sorted input, the maximum is always at an end, so the scans have lengths n, n - 1, and so on. If the maximum splits every subarray roughly in half, time is O(n log n). List slicing also copies references and has a cost proportional to the slice length.

The recursion stack uses O(h) space, where h is the tree height. My implementation also keeps sliced lists alive in active calls. On a sorted input, their lengths can add up to O(n²), so worst-case auxiliary space is O(n²), excluding the O(n) nodes in the returned tree. With roughly balanced splits, peak auxiliary space for the slices is O(n).

## Assisted alternative without slices

[Index-based revision](revised.py) keeps the same recursive idea and passes the interval boundaries instead of copying lists. The left boundary is included and the right boundary is excluded, so an empty interval has `left >= right`.

This reduces auxiliary space to O(h) for the call stack, at most O(n), but the repeated scans still take O(n²) time in the worst case. A decreasing monotonic stack can build the tree in O(n) time; that would be a different algorithm to study separately.
