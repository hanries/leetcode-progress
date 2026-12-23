# [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/)

December 23, 2026 · ChatGPT helped with memoization, indexing and debugging.

## Original reasoning

My intuition is to use count partition algorithm. For each amount, we can start we with the largest coin, consider an option that uses that coin and option without.
For example, for amount = 5, coins = [1,2,5] With the largest coin 5, we use that then we recurse change(0, coins). Since amount = 0, we found a valid option. The other option is change(5, [1,2]). Then we look the last element. Do it with 2, change(3,[1,2]). Do it without change(5, [1]). Now think about the base case. if amount < 0 or coin is empty, then it's not valid. return 0. if amount == 0, return 1.
The error is caused by coins is None -> this doesn't check for empty list, since [] is still a valid object. I should use if not coins instead.

## Original attempt

[Recursive solution](original.py.txt) · [Memoization attempt](intermediate.py.txt)

The optimization is called memoization, creating a memo of the answers that we already figured out. But we need another optimization, to simplify list slicing. Because python internally copy every element when we slice the list. Instead, we can just pass in the last element that we can use every time.

## Review

I passed an index to `self.change`, which tried to call `len` on an integer. Calling `helper` keeps the same dictionary across recursive calls.

## Revised solution

[Assisted fix](revised.py) · Both the original and revised solutions passed four local cases.

`helper(amount, i)` counts combinations using coins through index i. Taking a coin keeps it available. Skipping it removes it permanently. The last coin can be any denomination, so sorting is optional.

For target A and N coins, the revision takes O(AN) time and memo space, plus O(A + N) stack space. Large inputs can hit Python’s recursion limit.
