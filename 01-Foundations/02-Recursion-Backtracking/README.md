# Recursion & Backtracking

Master recursion - the foundation of many advanced algorithms and a key topic in technical interviews.

## 📚 Table of Contents
1. [Understanding Recursion](#understanding-recursion)
2. [Recursion Patterns](#recursion-patterns)
3. [Backtracking](#backtracking)
4. [Optimization Techniques](#optimization-techniques)
5. [Common Problems](#common-problems)

## 🎯 Understanding Recursion

Recursion is a technique where a function calls itself to solve a problem by breaking it down into smaller subproblems.

### Key Components
1. **Base Case**: Stopping condition
2. **Recursive Case**: Function calls itself with smaller input
3. **Progress**: Moves toward base case

### Example: Factorial
```
factorial(5) = 5 * factorial(4)
             = 5 * 4 * factorial(3)
             = 5 * 4 * 3 * factorial(2)
             = 5 * 4 * 3 * 2 * factorial(1)
             = 5 * 4 * 3 * 2 * 1 = 120
```

## 🔄 Recursion Patterns

### 1. Linear Recursion
Function makes one recursive call.

**Example: Factorial**
```java
int factorial(int n) {
    if (n <= 1) return 1;  // Base case
    return n * factorial(n - 1);  // Recursive case
}
```

### 2. Binary Recursion
Function makes two recursive calls.

**Example: Fibonacci**
```java
int fibonacci(int n) {
    if (n <= 1) return n;  // Base case
    return fibonacci(n - 1) + fibonacci(n - 2);  // Two recursive calls
}
```

### 3. Tail Recursion
Recursive call is the last operation.

**Example: Tail Recursive Factorial**
```java
int factorialTail(int n, int acc) {
    if (n <= 1) return acc;  // Base case
    return factorialTail(n - 1, n * acc);  // Tail recursive
}
```

### 4. Tree Recursion
Function makes multiple recursive calls (tree structure).

**Example: Binary Tree Traversal**
```java
void inorder(TreeNode root) {
    if (root == null) return;
    inorder(root.left);   // First recursive call
    System.out.println(root.val);
    inorder(root.right);  // Second recursive call
}
```

## 🔙 Backtracking

Backtracking is a technique for solving problems incrementally, removing solutions that fail constraints.

### Backtracking Template
```java
void backtrack(current_state) {
    if (isSolution(current_state)) {
        recordSolution(current_state);
        return;
    }
    
    for (each possible next move) {
        makeMove(next_move);
        backtrack(updated_state);
        undoMove();  // Backtrack!
    }
}
```

### Key Characteristics
1. **Incremental**: Builds solution step by step
2. **Pruning**: Abandons invalid partial solutions
3. **Exhaustive**: Explores all valid paths
4. **State Restoration**: Undoes changes after recursion

### Example: Generate All Permutations
```java
void permute(int[] nums, List<Integer> current, List<List<Integer>> result) {
    if (current.size() == nums.length) {
        result.add(new ArrayList<>(current));
        return;
    }
    
    for (int num : nums) {
        if (current.contains(num)) continue;  // Skip if already used
        
        current.add(num);           // Make move
        permute(nums, current, result);
        current.remove(current.size() - 1);  // Backtrack
    }
}
```

## ⚡ Optimization Techniques

### 1. Memoization
Cache results of expensive recursive calls.

**Example: Fibonacci with Memoization**
```java
int fibonacciMemo(int n, Map<Integer, Integer> memo) {
    if (n <= 1) return n;
    if (memo.containsKey(n)) return memo.get(n);
    
    int result = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
    memo.put(n, result);
    return result;
}
```

### 2. Tabulation (Bottom-Up DP)
Build solution iteratively instead of recursively.

**Example: Fibonacci Tabulation**
```java
int fibonacciDP(int n) {
    if (n <= 1) return n;
    int[] dp = new int[n + 1];
    dp[0] = 0;
    dp[1] = 1;
    for (int i = 2; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2];
    }
    return dp[n];
}
```

### 3. Pruning
Skip branches that can't lead to valid solutions.

**Example: N-Queens with Pruning**
```java
boolean isValid(int[] board, int row, int col) {
    for (int i = 0; i < row; i++) {
        if (board[i] == col || 
            Math.abs(board[i] - col) == Math.abs(i - row)) {
            return false;  // Prune invalid positions
        }
    }
    return true;
}
```

## 🎯 Common Problems

### 1. Tower of Hanoi
```java
void towerOfHanoi(int n, char from, char to, char aux) {
    if (n == 1) {
        System.out.println("Move disk 1 from " + from + " to " + to);
        return;
    }
    towerOfHanoi(n - 1, from, aux, to);
    System.out.println("Move disk " + n + " from " + from + " to " + to);
    towerOfHanoi(n - 1, aux, to, from);
}
```

### 2. Generate Subsets
```java
void generateSubsets(int[] nums, int index, List<Integer> current, 
                     List<List<Integer>> result) {
    if (index == nums.length) {
        result.add(new ArrayList<>(current));
        return;
    }
    
    // Include current element
    current.add(nums[index]);
    generateSubsets(nums, index + 1, current, result);
    
    // Exclude current element
    current.remove(current.size() - 1);
    generateSubsets(nums, index + 1, current, result);
}
```

### 3. N-Queens Problem
```java
List<List<String>> solveNQueens(int n) {
    List<List<String>> result = new ArrayList<>();
    int[] board = new int[n];  // board[i] = column of queen in row i
    solveNQueensHelper(board, 0, result);
    return result;
}

void solveNQueensHelper(int[] board, int row, List<List<String>> result) {
    if (row == board.length) {
        result.add(constructBoard(board));
        return;
    }
    
    for (int col = 0; col < board.length; col++) {
        if (isValidQueen(board, row, col)) {
            board[row] = col;
            solveNQueensHelper(board, row + 1, result);
            // No explicit backtrack needed - overwritten in next iteration
        }
    }
}
```

## 💡 Interview Tips

1. **Identify Base Case First**: Always define when to stop
2. **Make Progress**: Ensure recursion moves toward base case
3. **Handle Edge Cases**: Empty inputs, single elements, etc.
4. **Consider Space**: Recursion uses stack space
5. **Optimize When Needed**: Use memoization for overlapping subproblems

## 🔍 When to Use Recursion

✅ **Good for:**
- Tree/graph traversals
- Divide and conquer problems
- Backtracking problems
- Problems with natural recursive structure

❌ **Avoid when:**
- Simple iteration is clearer
- Stack overflow risk (use iteration)
- Performance is critical (use DP/iteration)

---

**Next Topic**: [Mathematical Foundations](../03-Mathematical-Foundations/README.md)

