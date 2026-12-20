# Combination Sum II

[LeetCode 40](https://leetcode.com/problems/combination-sum-ii/) · December 19, 2026

## My original reasoning

To me, this problem is extremely similar to the three sum problem. To avoid duplciates, we need to sort the array first. The only difference from three sum is that it doesn't require three numbers. Again, we can loop through each number. and try to find target - cur from the list to the right. And the helper function can be recursive. Finding combination of at most two numbers from the right. We can still use the find partition idea. Exept we add a curAns to keep track of the current answers. And the end condition should be what ever number that makes target == 0. Another problem is that we can't reuse the numbers. So unlike the count coin problem, we can't just hold a index position. Index has to move every time. Another problem is we need to make sure the two branches are operating on two separate copies of curAns. This is the hardest part, deciding how to write the recursive case. Think about what this function does. it takes in a target, and find the number in the remaining array that matches the target. And it's recursive because we have an answer with and an answer without this currentnumber.

## My attempts

[My first attempt](original.py.txt) stopped as soon as the current candidate equaled the target. For a target of 3 and candidates [1, 2, 3], that found [3] and missed [1, 2].

[My solution after hints](solution.py) finishes a combination when the remaining target reaches zero. I can take the current value and move left one index, leaving any other copies available. If I skip that value, I move past its whole group. With three 1s and a target of 2, I can pick two different indices and still record [1, 1] just once.
