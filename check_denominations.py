# Let me try different interpretations of the denominations

def count_ways(amount, coins):
    MOD = 1000000007
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = (dp[i] + dp[i - coin]) % MOD
    
    return dp[amount]

# Original interpretation
coins1 = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
piastres = 10 * 5300  # 53000
result1 = count_ways(piastres, coins1)
print(f"Original interpretation: {result1}")

# Maybe the problem means different denominations?
# Let me try with just the basic denominations
coins2 = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
result2 = count_ways(53000, coins2)
print(f"Same as original: {result2}")

# Maybe I misunderstood the conversion?
# Let me try with 10 Euros = 530 Pounds = 53000 Piastres
print(f"10 Euros = {10 * 53} Pounds = {10 * 53 * 100} Piastres")

# Let me try a smaller test case to see if I can match the pattern
# For 1 Euro = 5300 Piastres
result_1_euro = count_ways(5300, coins1)
print(f"1 Euro result: {result_1_euro}")
print(f"Expected for test case 2: 443443317")

# The expected result for test case 2 is exactly 443443317
# But I'm getting 28542 for 1 Euro
# This suggests there might be a different interpretation