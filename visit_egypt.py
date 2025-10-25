def solve():
    MOD = 10**9 + 7
    t = int(input())
    
    for _ in range(t):
        n, m, a = map(int, input().split())
        
        target = n * 5300
        denoms = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
        
        dp = [0] * (target + 1)
        dp[0] = 1
        
        for coin in denoms:
            for amt in range(coin, target + 1):
                dp[amt] = (dp[amt] + dp[amt - coin]) % MOD
        
        actual = dp[target]
        
        diff_m = abs(actual - m)
        diff_a = abs(actual - a)
        
        if diff_m == 0 and diff_a == 0:
            print("TIE")
        elif diff_m == diff_a:
            print("NONE")
        elif diff_m < diff_a:
            print("Mikel")
        else:
            print("Andrew")

solve()
