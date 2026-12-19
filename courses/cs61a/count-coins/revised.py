def next_smaller_coin(coin):
    """Return the next smaller denomination."""
    if coin == 25:
        return 10
    elif coin == 10:
        return 5
    elif coin == 5:
        return 1


def count_coins(total):
    def count(remaining, coin):
        if remaining == 0:
            return 1
        if remaining < 0 or coin is None:
            return 0

        use_coin = count(remaining - coin, coin)
        skip_coin = count(remaining, next_smaller_coin(coin))
        return use_coin + skip_coin

    return count(total, 25)
