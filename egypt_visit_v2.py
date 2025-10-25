def count_ways(amount):
    MOD = 1000000007
    coins = [25, 50, 100, 500, 1000, 2000, 5000, 10000, 20000]
    
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = (dp[i] + dp[i - coin]) % MOD
    
    return dp[amount]

def solve():
    t = int(input())
    
    for _ in range(t):
        n, m, a = map(int, input().split())
        
        piastres = n * 5300
        actual = count_ways(piastres)
        
        dist_m = abs(actual - m)
        dist_a = abs(actual - a)
        
        if dist_m < dist_a:
            print("Mikel")
        elif dist_a < dist_m:
            print("Andrew")
        elif actual == m and actual == a:
            print("TIE")
        else:
            print("NONE")

if __name__ == "__main__":
    solve()