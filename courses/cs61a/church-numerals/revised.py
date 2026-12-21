"""CS 61A Church numerals. Addition completed with help from ChatGPT."""

def zero(f):
    return lambda x: x


def successor(n):
    return lambda f: lambda x: f(n(f)(x))


def one(f):
    return lambda x: f(x)


def two(f):
    return lambda x: f(f(x))


three = successor(two)
four = successor(three)


def church_to_int(n):
    return n(lambda x: x + 1)(0)


def add_church(m, n):
    return lambda f: lambda x: m(f)(n(f)(x))


def mul_church(m, n):
    return lambda f: m(n(f))


def pow_church(m, n):
    return lambda f: n(m)(f)


if __name__ == "__main__":
    for i, m in enumerate((zero, one, two, three, four)):
        for j, n in enumerate((zero, one, two, three, four)):
            assert church_to_int(add_church(m, n)) == i + j
            assert church_to_int(mul_church(m, n)) == i * j
            assert church_to_int(pow_church(m, n)) == i ** j
    assert add_church(one, two)(lambda x: x * x)(2) == 256
