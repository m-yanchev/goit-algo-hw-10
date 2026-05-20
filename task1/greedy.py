from rest import Rest


def find_min_coins(amount: int, coins: list[int]) -> Rest:
    coins.sort(reverse=True)

    rest = Rest()
    for coin in coins:
        count = amount // coin
        if count > 0:
            rest.add(coin, count)
            amount -= coin * count

    if amount > 0:
        raise ValueError("Cannot make the amount with the given coins")

    return rest
