# Time & Space Complexity Analysis

Understanding complexity analysis is fundamental to writing efficient algorithms and excelling in technical interviews.

## 📚 Table of Contents
1. [Big O Notation](#big-o-notation)
2. [Time Complexity](#time-complexity)
3. [Space Complexity](#space-complexity)
4. [Complexity Classes](#complexity-classes)
5. [Best, Average, Worst Case](#best-average-worst-case)
6. [Common Complexities](#common-complexities)
7. [Amortized Analysis](#amortized-analysis)

## 🎯 Big O Notation

Big O notation describes the **upper bound** of an algorithm's growth rate. It tells us how the runtime or space requirements grow as input size increases.

### Key Rules
1. **Drop Constants**: O(2n) → O(n)
2. **Drop Lower Order Terms**: O(n² + n) → O(n²)
3. **Different Terms for Inputs**: O(a + b) if inputs differ
4. **Multiplication for Nested**: O(a * b) for nested loops

## ⏱️ Time Complexity

Time complexity measures how execution time grows with input size.

### Common Time Complexities

| Complexity | Name | Example | Growth Rate |
|------------|------|---------|-------------|
| O(1) | Constant | Array access | Instant |
| O(log n) | Logarithmic | Binary search | Very slow growth |
| O(n) | Linear | Linear search | Proportional |
| O(n log n) | Linearithmic | Merge sort | Fast but manageable |
| O(n²) | Quadratic | Bubble sort | Gets slow quickly |
| O(2ⁿ) | Exponential | Recursive Fibonacci | Very slow |
| O(n!) | Factorial | Permutations | Extremely slow |

### Examples

**O(1) - Constant Time**
```java
int getFirst(int[] arr) {
    return arr[0];  // Always one operation
}
```

**O(n) - Linear Time**
```java
int findMax(int[] arr) {
    int max = arr[0];
    for (int i = 1; i < arr.length; i++) {
        if (arr[i] > max) max = arr[i];
    }
    return max;
}
```

**O(n²) - Quadratic Time**
```java
void printPairs(int[] arr) {
    for (int i = 0; i < arr.length; i++) {
        for (int j = i + 1; j < arr.length; j++) {
            System.out.println(arr[i] + ", " + arr[j]);
        }
    }
}
```

**O(log n) - Logarithmic Time**
```java
int binarySearch(int[] arr, int target) {
    int left = 0, right = arr.length - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```

## 💾 Space Complexity

Space complexity measures how additional memory usage grows with input size.

### Types of Space
1. **Input Space**: Space taken by input (usually not counted)
2. **Auxiliary Space**: Extra space used by algorithm
3. **Total Space**: Input + Auxiliary space

### Examples

**O(1) - Constant Space**
```java
int sum(int[] arr) {
    int total = 0;  // Only one variable
    for (int num : arr) {
        total += num;
    }
    return total;
}
```

**O(n) - Linear Space**
```java
int[] copyArray(int[] arr) {
    int[] copy = new int[arr.length];  // New array of size n
    for (int i = 0; i < arr.length; i++) {
        copy[i] = arr[i];
    }
    return copy;
}
```

**O(n) - Recursive Space**
```java
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);  // n recursive calls = O(n) stack space
}
```

## 📊 Complexity Classes Comparison

```
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)
```

### Visual Growth Rate
For n = 1000:
- O(1): 1 operation
- O(log n): ~10 operations
- O(n): 1000 operations
- O(n log n): ~10,000 operations
- O(n²): 1,000,000 operations
- O(2ⁿ): 2^1000 operations (impossible!)

## 🎲 Best, Average, Worst Case

### Best Case (Ω - Omega)
Minimum time/space for any input of size n.

### Average Case (Θ - Theta)
Expected time/space for typical input.

### Worst Case (O - Big O)
Maximum time/space for any input of size n.

**Example: Linear Search**
- **Best**: O(1) - Target is first element
- **Average**: O(n/2) → O(n)
- **Worst**: O(n) - Target is last element or not found

## 🔍 Analyzing Complex Code

### Multiple Loops
```java
// O(n + m) - Different inputs
for (int i = 0; i < n; i++) { }
for (int j = 0; j < m; j++) { }

// O(n * m) - Nested loops
for (int i = 0; i < n; i++) {
    for (int j = 0; j < m; j++) { }
}
```

### Recursive Functions
```java
// O(2ⁿ) - Binary tree recursion
int fibonacci(int n) {
    if (n <= 1) return n;
    return fibonacci(n-1) + fibonacci(n-2);
}

// O(n) - Linear recursion with memoization
int fibonacciMemo(int n, int[] memo) {
    if (n <= 1) return n;
    if (memo[n] != 0) return memo[n];
    memo[n] = fibonacciMemo(n-1, memo) + fibonacciMemo(n-2, memo);
    return memo[n];
}
```

## 💡 Amortized Analysis

Amortized analysis considers the average cost over a sequence of operations.

**Example: Dynamic Array (ArrayList)**
- Single append: O(1) average, O(n) worst (when resizing)
- N appends: O(n) total, O(1) amortized per operation

## 🎯 Interview Tips

1. **Always analyze both time and space complexity**
2. **Consider best, average, and worst cases**
3. **Justify your analysis clearly**
4. **Know common complexities by heart**
5. **Practice analyzing code snippets quickly**

## 📝 Practice Problems

1. Analyze the complexity of nested loops
2. Analyze recursive algorithms
3. Compare two solutions and choose the better one
4. Optimize code from O(n²) to O(n log n)
5. Identify space-time trade-offs

---

**Next Topic**: [Recursion & Backtracking](../02-Recursion-Backtracking/README.md)

