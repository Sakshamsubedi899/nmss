# Let me try to understand what could give the expected results

# Test case 1: 10 Euros, expected ~96479252
# Test case 2: 1 Euro, expected 443443317

# Maybe the conversion is different?
# Or maybe the denominations are different?

# Let me try with different conversion rates
def count_ways(amount, coins):
    if amount > 100000:  # Too large, skip
        return 0
    
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = dp[i] + dp[i - coin]
    
    return dp[amount]

coins = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]

# Maybe 1 Euro = 53 Piastres instead of 5300?
print("If 1 Euro = 53 Piastres:")
result1 = count_ways(10 * 53, coins)  # 530 Piastres
print(f"10 Euros: {result1}")

result2 = count_ways(1 * 53, coins)   # 53 Piastres
print(f"1 Euro: {result2}")

# Maybe different denominations?
print("\nTrying different approaches...")

# Maybe the denominations are just the basic ones?
basic_coins = [25, 50]
result1_basic = count_ways(53000, basic_coins)
print(f"10 Euros with basic coins: {result1_basic}")

# Let me try to work backwards from the expected answer
# If 1 Euro gives 443443317, what amount would that be?
print(f"\nWorking backwards...")
print("Need to find what amount gives ~443443317 ways")