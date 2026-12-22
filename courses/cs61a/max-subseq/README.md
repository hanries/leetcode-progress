# Max Subsequence

CS 61A recursion practice · December 22, 2026

My first instinct was to fix one digit and loop through the rest. Then I remembered how I split up the cases in [Count Coins](../count-coins/). Every subsequence either uses the last digit or skips it. This time I wanted the larger answer, so I used `max` where I would have added the counts.

For `max_subseq(20125, 3)`, keeping the 5 leaves room for two digits from 2012. The best pair is 22, so I get 225. Skipping the 5 gives me 212. Both branches keep the digits in their original order.

My first run returned the entire number even when I asked for fewer digits. I had written `if n // 10 and t > 0`. With 20125, Python saw 2012 as true and returned immediately. Adding `== 0` made the base case kick in when only one digit remained.

[My original code and thought process](original.py.txt) · All seven examples and the no-loop check passed locally.

## What I learned during review with ChatGPT

I had a feeling working from the right would be easier. Now I can explain why. To put the 5 back, I just multiply the recursive answer by 10 and add 5. That works whether the answer is 2 or 22. Putting a digit at the front would require knowing how many places to shift it.
