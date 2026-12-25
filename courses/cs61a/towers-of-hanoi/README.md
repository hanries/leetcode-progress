# Towers of Hanoi

CS 61A recursion practice · December 25, 2026

After playing around with the puzzle, I kept noticing that the destination changed as I worked my way up the stack. To move three disks from rod 1 to rod 3, I needed the top two on rod 2. To get those two onto rod 2, I had to put the smallest disk on rod 3 first.

What made it click was realizing I already knew how to put the stack back together. Once the biggest disk was on rod 3, I had the same two-disk problem again, just starting from rod 2. Since the rod numbers add up to 6, I could always find the spare rod with `6 - start - end`.

[My original solution and pseudocode](original.py.txt) passed all three examples. Local checks also verified legal moves and the minimum move count for all six rod pairs with one through eight disks.

## What I got wrong about memoization

When ChatGPT asked why memoization wouldn't help, I thought I only called the function once for each stack size. Then I looked at the seven moves for three disks. I call `move_stack(1, 1, 3)` on moves 1, 4, and 7. The first and last calls move the smallest disk. The middle one moves the largest.

That was the part I missed. The arguments are identical, but what's sitting on rod 1 has changed. If I cached the return value, I'd get `None` back and skip printing two instructions.

If I only want the count, I can reuse the answer. Moving the top stack takes the same number of moves in either direction, so I can calculate it once and double it. With zero moves for an empty stack, that gives me `T(n) = 2 * T(n - 1) + 1`, or `2**n - 1`.
