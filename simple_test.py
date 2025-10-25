def count_ways_simple(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = dp[i] + dp[i - coin]
    
    return dp[amount]

# Test with small example
coins = [25, 50]
amount = 100
result = count_ways_simple(amount, coins)
print(f"Ways to make {amount} with coins {coins}: {result}")

# Manual verification:
# 100 = 4*25 = 1 way
# 100 = 2*50 = 1 way  
# 100 = 2*25 + 1*50 = 1 way
# Total = 3 ways

coins = [25, 50, 100]
result = count_ways_simple(amount, coins)
print(f"Ways to make {amount} with coins {coins}: {result}")
# Should add: 100 = 1*100 = 1 way
# Total = 4 ways