# Count Coins

CS 61A recursion practice · December 19, 2026

I used the same split as in counting partitions. Every way to make change either uses the current coin at least once or skips it entirely. Once I skip a coin, I only consider smaller denominations.

I got stuck on the two nickels that make 10 cents. After the second nickel, the remaining total is zero, which counts as one completed combination. My earlier code checked whether the remaining total was smaller than the coin first. That sent this successful branch all the way down to zero available denominations, where it returned zero.

The assisted version checks for a completed combination first. I can call `count_coins(10)` with one argument because the nested helper remembers which denomination is still available. [Fixed recursive version](revised.py)
