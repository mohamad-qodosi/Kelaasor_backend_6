def coin_selection(coins, amount, level = 0):
    if amount == 0:
        return 0

    min_results = 10 ** 6
    for coin in coins:
        if coin <= amount:
            print("\t" * level, f"selected coin = {coin}, recursion on amount = {amount - coin}")
            result = coin_selection(coins, amount - coin, level + 1)
            if result < min_results and result != -1:
                min_results = result

    if min_results == 10 ** 6 or min_results == -1:
        return -1
    else:
        return min_results + 1


def coin_selection_dp(coins, amount):
    table = [0]
    for i in range(1, amount + 1):
        # answers = [table[i - coin] for coin in coins if coin <= i and table[i - coin] != -1]
        # min_results = min(answers if len(answers) > 0 else [-2]) + 1
        # table.append(min_results)
        min_results = 10 ** 6
        for coin in coins:
            if coin <= i:  # i - coin >= 0
                if table[i - coin] < min_results and table[i - coin] != -1:
                    min_results = table[i - coin]
        if min_results == 10 ** 6:
            table.append(-1)
        else:
            table.append(min_results + 1)

    print(table)
    return table[amount]

print(coin_selection_dp([6, 7], 40))

