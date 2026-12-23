# [198. House Robber](https://leetcode.com/problems/house-robber/)

December 23, 2026 · I solved this on my first try. ChatGPT helped review it and suggested an alternative.

## Original reasoning

This is just the same count partition algorithm except with a skipping house condition.
Example. [2,7,9,3,1]. we can either start with the last or the second last. And the max of these two is the answer, since we can only choose every other house, and robbing more houses will give us more money. So these two starting points should cover all the scenarios.
So we can start with last = len(nums) - 1. second_last = len(nums) - 2.
Then at every step, we recurse max(with_last, with_second_last). The base case should just be when index out of bounds i < 0. And we use memoization to keep track of the answers

## Original attempt

[My solution](original.py.txt) passed five local cases.

## Review

In [1, 100, 1], one house beats two. My approach still works because if I skip both of the last two houses, I can safely add the last one. House values are nonnegative, so this never decreases the total.

## Revised solution

[Assisted alternative](revised.py) passed the same five cases. The helper returns the best total through index i. Taking house i leaves the best total through i − 2. Skipping it leaves the whole decision through i − 1 open.

Both versions take O(n) time and O(n) auxiliary space including the memo and recursion stack.
