from timeit import timeit

COINS = [1, 2, 5, 10, 25, 50]


def find_coins_greedy(amount: int, coins: list[int]) -> dict[int, int]:

    result = {}
    for coin in sorted(coins, reverse=True): # start from largest coin
        if amount == 0:
            break

        count, amount = divmod(amount, coin) # how many coins of this value we can take

        if count:
            result[coin] = count

    return dict(sorted(result.items()))


def find_min_coins(amount: int, coins: list[int]) -> dict[int, int]:
    """
    Dynamic programming (bottom-up): minimal number of coins to build amount.
    dp[s] - minimal number of coins to get sum s
    last_coin[s] - coin that was taken last to build sum s
    """
    max_val = amount + 1 # any value bigger than amount can play role of "infinity"

    dp = [0] + [max_val] * amount # dp[0] = 0, others are inf
    last_coin = [0] * (amount + 1)

    for coin in coins:
        for s in range(coin, amount + 1):
            if dp[s - coin] + 1 < dp[s]: # if we can improve solution for sum s using this coin
                dp[s] = dp[s - coin] + 1
                last_coin[s] = coin

    # if still inf - amount cannot be formed
    if dp[amount] == max_val:
        return {}

    # reconstruct answer
    result = {}
    s = amount
    while s > 0:
        coin = last_coin[s]
        result[coin] = result.get(coin, 0) + 1
        s -= coin

    return dict(sorted(result.items()))


def timing():
    import random

    # pre-generate amounts for fair comparison
    tests = [random.randint(1, 1000) for _ in range(100)]

    def run_greedy():
        for a in tests:
            find_coins_greedy(a, COINS)

    def run_dp():
        for a in tests:
            find_min_coins(a, COINS)

    greedy_time = timeit(run_greedy, number=5)   # repeat whole loop 5 times
    dp_time = timeit(run_dp, number=5)

    print(f"Greedy total time: {greedy_time:.6f} s")
    print(f"DP total time: {dp_time:.6f} s")


if __name__ == "__main__":
    amount = 17
    print("Greedy:", find_coins_greedy(amount, COINS))
    print("DP:", find_min_coins(amount, COINS))
    timing()