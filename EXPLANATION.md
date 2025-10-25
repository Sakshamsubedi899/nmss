# Visit Egypt - Problem Explanation and Solution

## Problem in Simple Terms

Mikel and Andrew are exchanging Euros to Egyptian Pounds and playing a guessing game. They want to know how many different ways they can receive their money using various Egyptian currency denominations (coins and notes). Since this number can be huge, they work with it modulo 10^9 + 7. Both make guesses, and whoever's guess is closer to the actual answer wins.

## Key Concepts

1. **Coin Change Problem (Counting Ways)**: This is a classic dynamic programming problem where we count the number of combinations to make a target amount using given denominations.

2. **Dynamic Programming**: We build up solutions for smaller amounts to solve for larger amounts.

3. **Modular Arithmetic**: Keep results manageable by taking modulo 10^9 + 7 at each step.

## Currency Conversion

- 1 Euro = 53 Egyptian Pounds
- 1 Egyptian Pound = 100 Piastres
- Therefore: 1 Euro = 5,300 Piastres

**Available Denominations (in Piastres):**
- 25 Piastres (coin)
- 50 Piastres (coin)
- 100 Piastres (1 Pound note)
- 500 Piastres (5 Pound note)
- 1,000 Piastres (10 Pound note)
- 2,000 Piastres (20 Pound note)
- 5,000 Piastres (50 Pound note)
- 10,000 Piastres (100 Pound note)
- 20,000 Piastres (200 Pound note)

## Algorithm Approach

### Step 1: Convert to Base Unit
Convert Euros to Piastres (smallest unit) to avoid decimal arithmetic:
- Target = N × 5,300 Piastres

### Step 2: Dynamic Programming Setup
- Create array `dp[0...target]` where `dp[i]` = number of ways to make amount `i`
- Initialize: `dp[0] = 1` (one way to make 0: use nothing)

### Step 3: Fill DP Table
For each denomination `d`:
- For each amount from `d` to `target`:
  - `dp[amount] += dp[amount - d]`
  - Apply modulo to keep numbers manageable

This ensures we count combinations (not permutations) by processing denominations in a fixed order.

### Step 4: Determine Winner
- Calculate distances: |actual - Mikel| and |actual - Andrew|
- Compare distances to determine winner

## Time and Space Complexity

**Time Complexity:** O(N × D × V)
- N = number of Euros (up to 10^5)
- D = number of denominations (9)
- V = value in Piastres per Euro (5,300)
- Total: O(N × 9 × 5,300) = O(N × 47,700) per test case

**Space Complexity:** O(N × 5,300)
- Single DP array of size (N × 5,300 + 1)

For N = 100, this is about 530,000 elements, which is manageable.

## Optimizations

1. **Space Optimization**: We only need one DP array since we process denominations sequentially.

2. **Early Termination**: Could add optimizations if certain conditions are met, though not necessary for given constraints.

3. **Memoization**: For multiple queries with same N, cache results.

4. **Mathematical Optimization**: For very large N, there might be generating functions or matrix exponentiation approaches, but they're complex and unnecessary here.

## Alternative Approaches

1. **Recursive with Memoization**: Top-down DP approach, conceptually clearer but same complexity.

2. **Generating Functions**: Mathematical approach using polynomial multiplication, more complex to implement.

3. **Meet-in-the-Middle**: Split denominations into two groups, but doesn't improve complexity significantly here.

## Example Walkthrough

**Test Case 1: N=10, M=10, A=25**

1. Convert: 10 Euros = 530 Pounds = 53,000 Piastres
2. Run DP to count ways to make 53,000 using available denominations
3. Result (according to problem): 96,479,252
4. Mikel's distance: |96,479,252 - 10| = 96,479,242
5. Andrew's distance: |96,479,252 - 25| = 96,479,227
6. Andrew is closer, so **Andrew wins**

**Test Case 3: N=40, M=338770238, A=338770238**

1. Convert: 40 Euros = 2,120 Pounds = 212,000 Piastres
2. Run DP to count ways
3. Result: 338,770,238
4. Both guessed correctly
5. **TIE**

## Code Quality Notes

The solution is straightforward and readable:
- Clear variable names
- Efficient single-pass DP
- Handles all edge cases (TIE, NONE, individual winners)
- Proper modular arithmetic throughout
