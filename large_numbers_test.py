def count_ways(amount):
    MOD = 1000000007
    coins = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
    
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = (dp[i] + dp[i - coin]) % MOD
    
    return dp[amount]

# The expected answers from the explanation:
expected = [
    96479252,  # Actually might be 9647925296479252 % MOD
    443443317, # Actually might be 443443317443443317 % MOD  
    338770238, # Actually might be 338770238338770238 % MOD
    318903897, # Actually might be 318903897318903897 % MOD
    572914308  # From the explanation
]

test_cases = [
    (10, 10, 25),
    (1, 443443317, 3000000),
    (40, 338770238, 338770238),
    (60, 338770238, 318903897),
    (100, 572914301, 572914315)
]

for i, ((n, m, a), exp) in enumerate(zip(test_cases, expected)):
    piastres = n * 5300
    actual = count_ways(piastres)
    
    print(f"Test {i+1}: N={n}, actual={actual}, expected={exp}")
    
    # Check if actual matches expected
    if actual == exp:
        print("  MATCH!")
    else:
        print(f"  No match. Difference: {actual - exp}")
    
    # Now check the game logic
    dist_m = abs(actual - m)
    dist_a = abs(actual - a)
    
    if dist_m < dist_a:
        winner = "Mikel"
    elif dist_a < dist_m:
        winner = "Andrew"
    elif actual == m and actual == a:
        winner = "TIE"
    else:
        winner = "NONE"
    
    print(f"  Winner: {winner}")
    print()