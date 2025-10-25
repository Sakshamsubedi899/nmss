def count_ways_no_mod(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = dp[i] + dp[i - coin]
    
    return dp[amount]

coins = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]

# Test case 1: 10 Euros
result1 = count_ways_no_mod(53000, coins)
print(f"10 Euros without mod: {result1}")
print(f"Expected: 96479252")

# Test case 2: 1 Euro  
result2 = count_ways_no_mod(5300, coins)
print(f"1 Euro without mod: {result2}")
print(f"Expected: 443443317")

# This will likely be too large for larger amounts, but let's see