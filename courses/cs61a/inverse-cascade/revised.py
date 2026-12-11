# Assisted base-case cleanup of my CS 61A practice solution.
# Assumes a nonnegative integer; zero prints once.
def inverse_cascade(n):
    grow(n // 10)
    print(n)
    shrink(n // 10)


def grow(n):
    if n == 0:
        return
    grow(n // 10)
    print(n)


def shrink(n):
    if n == 0:
        return
    print(n)
    shrink(n // 10)


if __name__ == "__main__":
    inverse_cascade(1234)
