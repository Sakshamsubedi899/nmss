def count_ways(amount):
    MOD = 10**9 + 7
    coins = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
    
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = (dp[i] + dp[i - coin]) % MOD
    
    return dp[amount]

test_cases = [
    (10, 10, 25),
    (1, 443443317, 3000000),
    (40, 338770238, 338770238),
    (60, 338770238, 318903897),
    (100, 572914301, 572914315)
]

for i, (n, m, a) in enumerate(test_cases, 1):
    piastres = n * 5300
    actual = count_ways(piastres)
    
    print(f"Test case {i}:")
    print(f"  N={n} Euros = {piastres} Piastres")
    print(f"  Actual: {actual}")
    print(f"  Mikel: {m}, Andrew: {a}")
    print(f"  Distance Mikel: {abs(actual - m)}")
    print(f"  Distance Andrew: {abs(actual - a)}")
    print()