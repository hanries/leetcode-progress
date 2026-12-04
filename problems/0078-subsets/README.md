# Subsets

[LeetCode problem](https://leetcode.com/problems/subsets/) · December 4, 2026 (date of this journal entry)

## My original reasoning

```text
The approach I'm thinking of is to start with a subset of size 1, so, every single element in the list
then size of 2, 3 etc, up to size of the list itself, each time we move the a sliding window, and the sliding window would be the subset. For a list of size n, the total number of possible subsets should be 1 + 2 + ... + n, which is n(n+1)/2, but this problem counts [] as a subset, so n(n+1)/2 + 1 total subsets.
Oh i just realized this is not subsets, it's sliding window, but in reality, subsets don't have to be in the same sliding window. [1,3] is a subset of [1,2,3]. So this rules out sliding window as a method. For a size n list, there are N choose 1 for size 1, N choose 2 for size 2, etc.
I think if i were given this problem pencil and paper, I would use a nested loop logic. Again, going from size 1 to size n. everytime i fix the first n-1 elements, and loop throught the remaining list to find the other element. I just realized this doesn't work. e.g. [1,2,3,4,5], we want to be able to find [1,2,4,5]
I think i found the rule. For every new element in the list, the possible subsets doubles. So there are 2^n total subsets. When constructing the subsets, we just add the new element to every existing subset. Which would create the new subsets we need.
```

## My original code

[Original solution](original.py.txt), with paste formatting normalized. I haven't recorded a LeetCode submission result here.

## Review with assistance

My doubling rule gives a complete way to build the answer. Before I process `cur`, `ans` contains all subsets of the values I've already processed. I keep those subsets, then make one new copy of each with `cur` added. The old subsets exclude `cur`; the new ones include it. With distinct input values, this produces every subset exactly once.

For `[1, 2, 3]`, the first steps are `[[]]`, then `[[], [1]]`, then `[[], [1], [2], [1, 2]]`. Adding 3 creates `[3]`, `[1, 3]`, `[2, 3]`, and `[1, 2, 3]` alongside the existing subsets.

`range(len(ans))` evaluates its limit once when that inner loop begins. Appending to `ans` doesn't extend that range, so I only copy the subsets that existed before the current element. The original comment saying the inner loop runs n times needs correcting: on outer iteration k, starting at k = 0, it runs 2^k times.

The `.copy()` matters too. Without it, appending to `subset` would change an existing subset in `ans`.

My sliding-window count describes nonempty contiguous subarrays. Subsets can skip elements, and the full count is the sum of n choose k for k = 0 through n, which is 2^n. Generating combinations separately for each size could also work with a general backtracking algorithm; a fixed number of loops wouldn't handle every size.

## Complexity

For n distinct values, the answer contains 2^n lists. Copying their contents takes O(n × 2^n) total time and the returned answer uses O(n × 2^n) space. Beyond that growing answer, this implementation uses O(n) temporary space for the subset being copied. These bounds assume ordinary constant-size integer references.

The original solution already has the right algorithm. A shorter spelling of the copy-and-append block is `ans.append(ans[i] + [cur])`, but that has the same complexity. I can keep the explicit steps if they're easier to follow.
