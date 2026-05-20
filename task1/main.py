from dataclasses import dataclass
import rest
import greedy
import dinamic


@dataclass
class InputData:
    amount: int
    coins: list[int]

    def __str__(self):
        return f"Amount: {self.amount}, Coins: {self.coins}"


INPUT_DATA: list[InputData] = [
    # greedy algorithm will fail
    InputData(amount=113, coins=[50, 25, 10, 5, 2]),
    # greedy algorithm will not show optimal solution
    InputData(amount=13, coins=[7, 6, 8, 1]),
    # both algorithms will show the same solution
    InputData(amount=113, coins=[50, 25, 10, 5, 2, 1])
]

for data in INPUT_DATA:
    amount: int = data.amount
    coins: list[int] = data.coins

for data in INPUT_DATA:
    amount: int = data.amount
    coins: list[int] = data.coins

    print(data)
    print()

    try:
        print("Greedy algorithm:")
        rest = greedy.find_min_coins(amount, coins)
        rest.show()
    except ValueError as e:
        print(e)
    print()

    try:
        print("Dynamic programming algorithm:")
        rest = dinamic.find_min_coins(amount, coins)
        rest.show()
    except ValueError as e:
        print(e)
    print()

    print("-" * 40)
    print()