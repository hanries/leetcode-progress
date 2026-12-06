# Longest Repeating Character Replacement

[LeetCode problem](https://leetcode.com/problems/longest-repeating-character-replacement/) · December 5, 2026 (date of this journal entry)

## My original reasoning

```text
I think this question builds up from the idea of finding the longest subtrsing. I think a way we can do it is to use the same algorithm to find the longest repeating characters.
So starting with the first character, find how long is its repeating characters. and the substring can use up to k "strikes", so the subtring would only stop when it contains k other characters. A problem that i can see that comes with the algorithm is how to replace characters in the back. e.g. AABBB k = 2, when we look at B, we want to replace the first two letters. So for each potential substring, we try replacing characters in both directions. How do we implement this though?
The human brain would approah this problem by just looking at where each group is at, and see if replacing chracters could connect them. To do this with programming, I think it will require us to find the index of each character first. But doing it dictionary would still run in the same problem, we need to try to replace letters in both directions.
So the previous sliding window idea was right, to solve the case like ABBB, we just need to be more rigorous about the condition of moving left. Currently, we move left pointer if we use all the strikes and we can't find another character matching left. But we should only move left when the window contains more than strike invalid characters. so for ABBB, the window would intially be [A,B], there is exactly 1 invalid character. Move right, there is still 1 invalid charcter, so this would handle all the cases. Moving left only after the window has more than strike invalid characters ensures we aren't missing on potentially longer substrings.
For each window, we need to store the number of appearances that each character has. When highest count + k is smaller than the size of the window, this means the window is invalid
```

## My original code

[Original solution](original.py.txt), with paste formatting normalized. I haven't recorded a LeetCode submission result here.

## Review with assistance

I started by trying to extend a group of matching characters and spend k replacements around it. The useful change was to count every character in the window and choose the most frequent one as the character to keep. That choice can change as the window moves. I don't need to anchor it to the first character or replace characters explicitly.

The fewest replacements a window needs is:

```text
window length - highest character count
```

The window is valid when this is at most k. For `ABBB` with k = 1, B is the most frequent character, so the whole window needs just one replacement. In `AABBB` with k = 2, all five characters fit for the same reason.

## Why my single shrink works

My code is correct, but the `window` variable is a little hard to follow. Immediately before the validity check, it equals the size of the window including the character I just added. After I increment `right`, that pointer is one past the current window, so `right - left` is its actual length. Assigning `window = right - left + 1` prepares the candidate length for the next iteration; this is also why I subtract one in the final return.

Each iteration adds one character. If that candidate is invalid, I remove one character from the left. The retained length therefore either grows by one or stays the same. It only grows when the validity check succeeds, so every new retained length has a valid example somewhere in the string.

The retained window itself can still be invalid after one removal. For `AABC` with k = 0, the final retained window is `BC`, but the returned length 2 is correct because `AA` was valid earlier. If the next candidate is invalid too, the code keeps sliding at that same length until it finds a valid opportunity to grow. Discarding an invalid candidate's left endpoint is safe: extending that candidate further cannot reduce the replacements it needs.

I shouldn't change this `if` to `while` and keep returning the final window length. If I let the window shrink below an earlier best length, I need to store that best separately.

## Assisted alternative

[Revised code](revised.py) uses a `for` loop for the right pointer, calculates the window length directly, and shrinks with `while` until the current window is valid. It records `best` explicitly. This gives me a simpler rule to follow: after shrinking, the current window always needs at most k replacements. Both versions return the same maximum length.

## Complexity

For the problem's uppercase English alphabet, `max(counts.values())` scans at most 26 counts. My original version takes O(26n), which is O(n), time and O(26), which is O(1), auxiliary space. The assisted version has the same bounds because each pointer moves forward at most n times. With an unrestricted alphabet of a distinct characters, these implementations take O(na) time and O(a) space.
