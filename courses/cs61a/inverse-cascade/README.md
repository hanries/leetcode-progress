# Inverse cascade

CS 61A recursion practice · December 11, 2026

## My original reasoning

```text
Recursively, the first part of the function should increase the number by digit every time, than decrease by one digit every time
For this operation, we are dissecting into smaller functions grow() and shrink() that helps me conceptualize what each part is supposed to do.
```

## My original code

[Original attempt](original.py.txt), with paste formatting normalized. This is a CS 61A practice exercise, separate from my LeetCode entries.

For `inverse_cascade(1234)`, my original code prints:

```text
1
12
123
1234
123
12
1
```

## Review with assistance

Splitting the work into `grow` and `shrink` lets me give each helper one job. Both recurse on a smaller number using integer division by 10. The difference is when they print: `grow` prints after the recursive call returns, so shorter prefixes appear first. `shrink` prints before the call, so longer prefixes appear first. The number doesn't increase inside `grow`; the printed prefixes get longer as the calls return.

The example with 1234 works, but two base cases need attention. For `inverse_cascade(100)`, `shrink(10)` prints 10 and stops because `10 > 10` is false, leaving out the final 1. For a single-digit input such as 7, both helpers receive 0 and print it, producing 0, 7, 0. The outer `if n` also means that input 0 prints nothing.

## Assisted cleanup

[Revised code](revised.py) makes 0 a silent stopping point in both helpers. Every positive prefix is printed, and recursion stops once dividing by 10 removes the last digit. The main function prints the full input between the two helpers. For a nonnegative input, this also gives a single line for any single digit, including 0. That handling of 0 is an explicit choice in this revision.

The revision keeps my decomposition and the order of printing. Its example call is under `if __name__ == "__main__"`, so importing the file doesn't print the example automatically.

For a positive number with d digits, the output has 2d - 1 lines and the recursive stack has O(d) frames. Those lines contain O(d²) digit characters in total, so counting function calls alone doesn't account for the full printing cost.
