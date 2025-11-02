# Dynamic Programming

Solving complex problems by breaking them down into simpler subproblems.

## 📚 Table of Contents
1. [DP Concepts](#dp-concepts)
2. [DP Approaches](#dp-approaches)
3. [Common Patterns](#common-patterns)
4. [Optimization](#optimization)

## 🎯 DP Concepts

### Key Properties
1. **Overlapping Subproblems**: Same subproblems computed multiple times
2. **Optimal Substructure**: Optimal solution contains optimal solutions to subproblems

### When to Use DP
- Optimization problems
- Counting problems
- Decision problems
- Problems with overlapping subproblems

## 🔄 DP Approaches

### 1. Top-Down (Memoization)
Start from problem, break down to subproblems.

```java
int fibonacci(int n, int[] memo) {
    if (n <= 1) return n;
    if (memo[n] != 0) return memo[n];
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo);
    return memo[n];
}
```

### 2. Bottom-Up (Tabulation)
Start from base cases, build up to solution.

```java
int fibonacci(int n) {
    int[] dp = new int[n + 1];
    dp[0] = 0;
    dp[1] = 1;
    for (int i = 2; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2];
    }
    return dp[n];
}
```

## 🔍 Common Patterns

### 1. 1D DP
- Fibonacci
- Climbing stairs
- House robber

### 2. 2D DP
- Unique paths
- Edit distance
- Longest common subsequence

### 3. Knapsack
- 0/1 Knapsack
- Unbounded knapsack
- Subset sum

### 4. String DP
- Palindrome problems
- Edit distance
- String matching

## 💡 Classic Problems

1. Fibonacci
2. Climbing Stairs
3. House Robber
4. Coin Change
5. Longest Common Subsequence
6. Edit Distance
7. Unique Paths
8. Knapsack

---

**Next Topic**: [Greedy Algorithms](../03-Greedy-Algorithms/README.md)

