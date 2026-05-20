from rest import Rest


def find_min_coins(amount: int, coins: list[int]) -> Rest:
    K: list[Rest] = [] # K[i] will hold the minimum rest for amount i + 1
    for a in range(1, amount + 1):
        rest = Rest()
        for coin in coins:
            if coin < a:
                prev_rest = K[a - coin - 1]
                if not prev_rest.is_empty and (rest.is_empty or prev_rest.count() + 1 < rest.count()):
                    rest = prev_rest + coin
            elif coin == a:
                rest += coin
                break
        K.append(rest)

    if K[-1].is_empty:
        raise ValueError("Cannot make the amount with the given coins")

    return K[-1]
