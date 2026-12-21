# Church numerals

CS 61A higher-order functions practice · December 21, 2026

I figured out multiplication and exponentiation before I could get addition to work. I thought that was pretty funny because I knew exactly what I wanted addition to do. If I had `two` and `three`, I just wanted to run the same function five times.

## My first attempt

I used `square` to keep track of how many times the function actually ran. Starting at 2, I got 4, then 16, then 256. That gave me the idea for `church_to_int`. If I start at 0 and add 1 each time, the result tells me how many times the function ran.

I kept coming back to `successor` in my [unfinished add_church attempt](original.py.txt).

> what if we can get m number of nested function instead of just one

I had already considered `m(n(f)(x))`. What threw me off was that I got a function back when I expected an integer. I couldn't see why that was a problem here when my multiplication code also returned a function.

## What clicked after a hint from ChatGPT

Seeing these three expressions next to each other helped more than trying to expand all the lambdas in my head.

| Expression | With m = two, f = inc, x = 3 |
|---|---|
| `m` | `two`, waiting for a function |
| `m(f)` | A function that adds 2 to its input |
| `m(f)(x)` | The integer 5 |

With `n = three` and a starting value of 0, my idea became `two(3)`. Python lets me do that because `two` just returns a lambda. The problem shows up when I call that lambda and it tries to use 3 as a function.

I wanted `two(inc)(3)`. I was missing the step where I tell `two` what to repeat.

```python
def add_church(m, n):
    return lambda f: lambda x: m(f)(n(f)(x))
```

## Where did the second lambda go in multiplication?

This was my next question. I understood addition by then, but why could I get away with one lambda in multiplication?

```python
# After supplying inc, before supplying 0
# Addition
lambda x: two(inc)(three(inc)(x))

# Multiplication
two(three(inc))
# Expanding two gives me
lambda x: three(inc)(three(inc)(x))
```

The second lambda was inside `two` the whole time. Both expressions are waiting for the 0 from `church_to_int`. One adds 3 and then 2. The other adds 3 twice.

I also caught two mistakes in my early notes. `zero(f)(x)` is just `x`, so `successor(zero)` applies `f` once. And `two(three)(f)` expands to `three(three(f))`, which applies `f` nine times once I supply a starting value. I had an extra argument in my expansion.

[Assisted revision and local checks](revised.py) · Run `python3 revised.py` from this directory.
