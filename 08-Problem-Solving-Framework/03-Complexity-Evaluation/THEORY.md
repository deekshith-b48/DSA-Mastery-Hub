# Complexity Evaluation - Analyzing Time and Space

## Overview
Complete guide to evaluating and analyzing time and space complexity of algorithms and data structures. Learn to calculate, compare, and optimize complexity.

## 🎯 Importance of Complexity Evaluation

### Why It Matters
- **Performance Prediction**: Estimate execution time
- **Resource Planning**: Estimate memory needs
- **Algorithm Selection**: Choose efficient solutions
- **Scalability Assessment**: Understand growth behavior
- **Interview Requirement**: Essential skill for interviews

## ⏱️ Time Complexity Evaluation

### Basic Rules

**1. Drop Constants**
```
O(2n) → O(n)
O(n + 100) → O(n)
O(50) → O(1)
```

**2. Drop Lower Order Terms**
```
O(n² + n) → O(n²)
O(n² + n log n) → O(n²)
O(n + log n) → O(n)
```

**3. Different Terms for Different Inputs**
```
O(a + b) if inputs differ
O(a * b) for nested loops with different inputs
```

**4. Multiplication for Nested Operations**
```
for i in range(n):      # O(n)
    for j in range(n):  # O(n)
        # operations
# Total: O(n * n) = O(n²)
```

### Step-by-Step Analysis

**Step 1: Identify Operations**
- Count loop iterations
- Count recursive calls
- Count comparisons
- Count array accesses

**Step 2: Count Operations**
```python
def example(arr):
    result = 0              # O(1)
    for i in range(len(arr)):  # O(n) iterations
        result += arr[i]     # O(1) per iteration
    return result           # O(1)
# Total: O(1) + O(n) + O(1) = O(n)
```

**Step 3: Consider Cases**
- Best case
- Average case
- Worst case

**Step 4: Express in Big O**
- Drop constants
- Keep dominant term
- Express as O(?)

### Common Patterns

**Pattern 1: Single Loop**
```python
for i in range(n):
    # O(1) operations
# Time: O(n)
```

**Pattern 2: Nested Loops (Same Array)**
```python
for i in range(n):
    for j in range(n):
        # O(1) operations
# Time: O(n²)
```

**Pattern 3: Nested Loops (Different Inputs)**
```python
for i in range(m):
    for j in range(n):
        # O(1) operations
# Time: O(m * n)
```

**Pattern 4: Divide and Conquer**
```python
def divide_conquer(n):
    if base_case:
        return
    divide_conquer(n/2)
    divide_conquer(n/2)
    # combine: O(n)
# Time: T(n) = 2T(n/2) + O(n) = O(n log n)
```

**Pattern 5: Binary Search**
```python
def binary_search(arr, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, right)
    else:
        return binary_search(arr, target, left, mid - 1)
# Time: O(log n) - eliminates half each time
```

## 💾 Space Complexity Evaluation

### Types of Space

**Auxiliary Space:**
- Extra space beyond input
- Focus of space analysis
- Counted separately

**Total Space:**
- Input space + auxiliary space
- Complete memory requirement

### Evaluation Rules

**1. Variables**
```python
x = 5           # O(1)
arr = [0] * n   # O(n)
matrix = [[0]*n for _ in range(m)]  # O(mn)
```

**2. Recursion Stack**
```python
def recursive(n):
    if base_case:
        return
    recursive(n - 1)
# Space: O(n) - recursion depth n
```

**3. Data Structures**
```python
seen = set()        # O(n) worst case
stack = []          # O(n) worst case
queue = deque()     # O(n) worst case
```

### Common Patterns

**Pattern 1: Constant Space**
```python
def constant_space(arr):
    max_val = arr[0]  # O(1)
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val
# Space: O(1)
```

**Pattern 2: Linear Space**
```python
def linear_space(arr):
    result = []
    for num in arr:
        result.append(num * 2)
    return result
# Space: O(n) - result array
```

**Pattern 3: Recursive Space**
```python
def recursive_linear(n):
    if n <= 1:
        return 1
    return n * recursive_linear(n - 1)
# Space: O(n) - recursion stack
```

**Pattern 4: Logarithmic Space**
```python
def recursive_log(n):
    if n <= 1:
        return
    recursive_log(n // 2)
# Space: O(log n) - recursion depth log n
```

## 📊 Complexity Analysis Examples

### Example 1: Array Operations

**Find Maximum:**
```python
def find_max(arr):
    max_val = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
    return max_val

# Time: O(n) - iterate through array once
# Space: O(1) - only one variable
```

**Reverse Array:**
```python
def reverse(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

# Time: O(n) - visit each element once
# Space: O(1) - only two variables
```

### Example 2: Nested Operations

**Print All Pairs:**
```python
def print_pairs(arr):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            print(arr[i], arr[j])

# Time: O(n²) - n(n-1)/2 pairs ≈ O(n²)
# Space: O(1) - no extra space
```

**Three Nested Loops:**
```python
def three_loops(n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                # operation

# Time: O(n³)
# Space: O(1)
```

### Example 3: Recursive Algorithms

**Fibonacci - Naive:**
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

# Time: O(2ⁿ) - binary tree of calls
# Space: O(n) - recursion stack depth
```

**Fibonacci - Memoized:**
```python
def fib_memo(n, memo={}):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

# Time: O(n) - each number calculated once
# Space: O(n) - memo dictionary + stack
```

**Fibonacci - Optimized:**
```python
def fib_optimized(n):
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    return prev1

# Time: O(n) - iterate n times
# Space: O(1) - only three variables
```

### Example 4: Sorting Algorithms

**Bubble Sort:**
```python
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Time: O(n²) - nested loops
# Space: O(1) - in-place
```

**Merge Sort:**
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

# Time: O(n log n) - divide and conquer
# Space: O(n) - additional array for merging
```

### Example 5: Graph Algorithms

**DFS:**
```python
def dfs(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# Time: O(V + E) - visit each vertex and edge once
# Space: O(V) - recursion stack + visited set
```

**BFS:**
```python
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Time: O(V + E) - visit each vertex and edge once
# Space: O(V) - queue + visited set
```

## 🔍 Advanced Analysis

### Amortized Analysis

**Dynamic Array:**
```python
# Append operation
# Normal: O(1)
# Resize: O(n)
# Amortized: O(1) per append
```

**Analysis:**
- n appends total
- Resize at: 1, 2, 4, 8, ...
- Total cost: 2n - 1
- Amortized: (2n - 1) / n ≈ O(1)

### Recurrence Relations

**Merge Sort Recurrence:**
```
T(n) = 2T(n/2) + O(n)
T(1) = O(1)

Solution: T(n) = O(n log n)
```

**Binary Search Recurrence:**
```
T(n) = T(n/2) + O(1)
T(1) = O(1)

Solution: T(n) = O(log n)
```

**Fibonacci Recurrence:**
```
T(n) = T(n-1) + T(n-2)
T(1) = T(2) = O(1)

Solution: T(n) = O(2ⁿ)
```

## 📈 Complexity Comparison

### Growth Rates (for n=1000)

| Complexity | Operations | Feasible? |
|------------|------------|-----------|
| O(1) | 1 | ✅ Excellent |
| O(log n) | ~10 | ✅ Excellent |
| O(n) | 1,000 | ✅ Good |
| O(n log n) | ~10,000 | ✅ Acceptable |
| O(n²) | 1,000,000 | ⚠️ May be slow |
| O(n³) | 1,000,000,000 | ❌ Too slow |
| O(2ⁿ) | 2^1000 | ❌ Impossible |

### Practical Limits

**Modern Computer (1B ops/sec):**
- O(n): n can be up to billions
- O(n log n): n can be up to millions
- O(n²): n should be under 100,000
- O(n³): n should be under 10,000

## 🎯 Evaluation Checklist

### Time Complexity
- [ ] Count all operations
- [ ] Consider all cases (best/avg/worst)
- [ ] Drop constants
- [ ] Keep dominant term
- [ ] Express as O(?)

### Space Complexity
- [ ] Count all variables
- [ ] Count data structures
- [ ] Count recursion stack
- [ ] Consider input space separately
- [ ] Express as O(?)

## 💡 Tips for Evaluation

### 1. Practice Regularly
- Analyze code you write
- Analyze code you read
- Practice with examples

### 2. Use Templates
- Standard patterns
- Known complexities
- Reference charts

### 3. Verify Empirically
- Time your code
- Profile memory usage
- Compare with analysis

### 4. Consider Context
- Input characteristics
- Constraints
- Real-world usage

## 🔗 Related Resources

- [Problem Analysis](./../01-Problem-Analysis/THEORY.md)
- [Approach Selection](./../02-Approach-Selection/THEORY.md)
- [Solution Verification](./../05-Solution-Verification/THEORY.md)

---

**Master complexity evaluation to build efficient algorithms and ace interviews!**
