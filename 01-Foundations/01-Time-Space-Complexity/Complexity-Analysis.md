# Complexity Analysis Cheat Sheet

## Quick Reference Guide

### Time Complexity Comparison

| Complexity | Operations for n=1000 | Real-World Example |
|------------|----------------------|-------------------|
| O(1) | 1 | Array index access |
| O(log n) | ~10 | Binary search |
| O(n) | 1,000 | Linear search |
| O(n log n) | ~10,000 | Merge sort |
| O(n²) | 1,000,000 | Bubble sort |
| O(n³) | 1,000,000,000 | 3 nested loops |
| O(2ⁿ) | 2^1000 | Recursive Fibonacci |
| O(n!) | 1000! | Permutations |

### Space Complexity Comparison

| Complexity | Memory for n=1000 | Example |
|------------|------------------|---------|
| O(1) | Constant | Single variable |
| O(log n) | ~10 | Recursive binary search |
| O(n) | 1,000 units | Array copy |
| O(n²) | 1,000,000 units | 2D array |

## Rules for Analysis

### 1. Drop Constants
- O(2n) → O(n)
- O(n + 50) → O(n)
- O(100) → O(1)

### 2. Drop Lower Order Terms
- O(n² + n) → O(n²)
- O(n² + n log n) → O(n²)
- O(n + log n) → O(n)

### 3. Different Terms for Different Inputs
- Two arrays: O(a + b) or O(a * b)
- Same array: O(n + m) → O(n) if m < n

### 4. Multiplication for Nested Operations
- Nested loops: O(n * m)
- Recursive calls: multiply recursive branches

## Common Patterns

### Single Loop
```java
for (int i = 0; i < n; i++) { }
// Time: O(n)
```

### Nested Loops (Same Array)
```java
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) { }
}
// Time: O(n²)
```

### Nested Loops (Different Arrays)
```java
for (int i = 0; i < a; i++) {
    for (int j = 0; j < b; j++) { }
}
// Time: O(a * b)
```

### Binary Search Pattern
```java
while (left <= right) {
    mid = (left + right) / 2;
    // Eliminate half
}
// Time: O(log n)
```

### Recursion (Linear)
```java
int factorial(int n) {
    return n * factorial(n-1);
}
// Time: O(n), Space: O(n)
```

### Recursion (Binary Tree)
```java
int fib(int n) {
    return fib(n-1) + fib(n-2);
}
// Time: O(2ⁿ), Space: O(n)
```

## Space Complexity Guidelines

### Stack Space (Recursion)
- Linear recursion: O(n) depth
- Binary recursion: O(log n) depth
- Each call uses stack frame

### Heap Space (Data Structures)
- Arrays/Lists: O(n)
- 2D Arrays: O(n²)
- Hash Maps: O(n) typically

### Auxiliary Space
- Only extra space, not input
- Temporary variables: O(1)
- Temporary arrays: O(n)

## Amortized Analysis

### Dynamic Array (ArrayList)
- Single append: O(1) average, O(n) worst
- N appends: O(n) total
- Amortized: O(1) per operation

### Hash Table
- Insert: O(1) average, O(n) worst
- Lookup: O(1) average, O(n) worst
- Depends on load factor

## Interview Tips

1. **Always state both time and space complexity**
2. **Consider best, average, worst cases**
3. **Explain your analysis step by step**
4. **Compare multiple solutions if applicable**
5. **Know when to optimize and trade-offs**

## Common Mistakes to Avoid

❌ Counting input space in auxiliary space  
❌ Forgetting recursion stack space  
❌ Confusing average and worst case  
❌ Not considering different input sizes  
❌ Overlooking nested operations  

✅ Count only auxiliary/extra space  
✅ Include recursion stack depth  
✅ Analyze worst case for interviews  
✅ Handle multiple inputs correctly  
✅ Multiply for nested operations  

