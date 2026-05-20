class Rest:
    '''Class to represent the rest of coins'''
    def __init__(self):
        self.__coins: dict[int, int] | None = None

    def __iadd__(self, coin: int):
        '''Adds a coin to the rest.'''
        self.add(coin, 1)
        return self

    def count(self):
        '''Returns the total number of coins in the rest.'''
        return sum(self.coins.values())

    def __add__(self, coin: int):
        '''Returns a new Rest with the given coin added.'''
        new_rest = Rest()
        new_rest.coins = self.coins
        new_rest += coin
        return new_rest
    
    def add(self, coin: int, count: int):
        '''Adds a specified count of a coin to the rest.'''
        if self.__coins is None:
            self.__coins = {}
        if coin in self.__coins:
            self.__coins[coin] += count
        else:
            self.__coins[coin] = count
            
    @property
    def coins(self):
        '''Returns the coins in the rest as a dictionary.'''
        return self.__coins if self.__coins is not None else {}

    @coins.setter
    def coins(self, coins: dict[int, int] | None):
        '''Sets the coins in the rest.'''
        if coins is not None:
            self.__coins = {coin: count for coin, count in coins.items()}
        else:
            self.__coins = None
    
    @property
    def is_empty(self) -> bool:
        '''Returns True if the rest is empty, False otherwise.'''
        return self.__coins is None

    def show(self):
        '''Show table representation of the rest, amount of coins and total value.'''
        if self.is_empty:
            print("Rest is empty")
            return
        print("Coin | Count")
        print("-----|------")
        for coin, count in self.coins.items():
            print(f"{coin:>4} | {count:>5}")
        print(f"Total coins: {self.count()}")
        print(f"Total value: {sum(coin * count for coin, count in self.coins.items())}")