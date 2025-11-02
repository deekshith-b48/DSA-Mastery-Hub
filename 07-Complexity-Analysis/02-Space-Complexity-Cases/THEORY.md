# Space Complexity Cases - Comprehensive Analysis

## Overview
Detailed analysis of space complexity for various algorithms and data structures, including auxiliary space, recursion stack space, and total space requirements.

## 🎯 Understanding Space Complexity

### Types of Space

**1. Input Space**
- Space taken by input data
- Usually not counted in complexity
- Considered separately if modifying input

**2. Auxiliary Space**
- Extra space used by algorithm
- Excludes input space
- Focus of space complexity analysis

**3. Total Space**
- Input space + Auxiliary space
- Complete memory requirement

**4. Recursion Stack Space**
- Space for recursive call stack
- Depends on recursion depth
- Important for recursive algorithms

## 📊 Space Complexity Cases

### 1. Constant Space - O(1)

**Characteristics:**
- Fixed amount of memory
- Independent of input size
- Typically a few variables

**Examples:**

**Find Maximum:**
```python
def find_max(arr):
    max_val = arr[0]  # O(1) space
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val
# Space: O(1) - only one variable
```

**Swap Elements:**
```python
def swap(a, b):
    temp = a  # O(1) space
    a = b
    b = temp
# Space: O(1) - temporary variable
```

**Two Variables:**
```python
def two_sum_pointers(arr, target):
    left = 0      # O(1)
    right = len(arr) - 1  # O(1)
    while left < right:
        # ... logic
    return result
# Space: O(1) - fixed number of variables
```

### 2. Linear Space - O(n)

**Characteristics:**
- Space proportional to input size
- Common with arrays, lists
- Stack space for recursion

**Examples:**

**Copy Array:**
```python
def copy_array(arr):
    copy = arr[:]  # O(n) space
    return copy
# Space: O(n) - new array of size n
```

**Store Unique Elements:**
```python
def get_unique(arr):
    unique = set()
    for num in arr:
        unique.add(num)  # O(n) worst case
    return list(unique)
# Space: O(n) - set can contain all elements
```

**Recursion - Linear Depth:**
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
# Space: O(n) - recursion stack depth n
```

**Array Reversal (Recursive):**
```python
def reverse_arr(arr, left, right):
    if left >= right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    reverse_arr(arr, left + 1, right - 1)
# Space: O(n) - recursion depth n/2 ≈ O(n)
```

### 3. Logarithmic Space - O(log n)

**Characteristics:**
- Space grows logarithmically with input
- Common in divide-and-conquer
- Binary tree recursion

**Examples:**

**Binary Search (Recursive):**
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
# Space: O(log n) - recursion depth log n
```

**Tree Traversal (Balanced):**
```python
def inorder_traversal(root):
    if root:
        inorder_traversal(root.left)
        print(root.val)
        inorder_traversal(root.right)
# Space: O(log n) - recursion depth (height of tree)
```

**Merge Sort (Recursive):**
```python
def merge_sort(arr, left, right):
    if left < right:
        mid = (left + right) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        merge(arr, left, mid, right)
# Space: O(log n) - recursion depth + O(n) for merge = O(n)
# But if considering only recursion stack: O(log n)
```

### 4. Quadratic Space - O(n²)

**Characteristics:**
- Space proportional to square of input
- Common with 2D arrays
- All pairs combinations

**Examples:**

**2D Array:**
```python
def create_matrix(n):
    matrix = [[0] * n for _ in range(n)]
    return matrix
# Space: O(n²) - n×n matrix
```

**Store All Pairs:**
```python
def all_pairs(arr):
    pairs = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            pairs.append((arr[i], arr[j]))
    return pairs
# Space: O(n²) - n(n-1)/2 pairs ≈ O(n²)
```

**Adjacency Matrix:**
```python
def adjacency_matrix(vertices):
    n = len(vertices)
    matrix = [[0] * n for _ in range(n)]
    return matrix
# Space: O(n²) - n×n matrix
```

### 5. Exponential Space - O(2ⁿ)

**Characteristics:**
- Space grows exponentially
- All subsets/combinations
- Recursive tree structures

**Examples:**

**Generate All Subsets:**
```python
def all_subsets(arr):
    subsets = [[]]
    for num in arr:
        new_subsets = []
        for subset in subsets:
            new_subsets.append(subset + [num])
        subsets.extend(new_subsets)
    return subsets
# Space: O(2ⁿ) - 2ⁿ subsets
```

**Recursive Fibonacci (Naive):**
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
# Space: O(n) - recursion stack
# But call tree has 2ⁿ nodes
```

## 🔍 Space Complexity Analysis

### Recursive Algorithms

**Fibonacci - Memoized:**
```python
def fib_memo(n, memo={}):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]
# Space: O(n) - memo dictionary + O(n) stack = O(n)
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
# Space: O(1) - only three variables
```

### Dynamic Programming

**1D DP:**
```python
def dp_1d(n):
    dp = [0] * (n + 1)
    dp[0] = base_case
    for i in range(1, n + 1):
        dp[i] = transition(dp[i - 1])
    return dp[n]
# Space: O(n) - dp array
```

**Optimized 1D DP:**
```python
def dp_1d_optimized(n):
    prev, curr = base_case, 0
    for i in range(1, n + 1):
        curr = transition(prev)
        prev = curr
    return curr
# Space: O(1) - only two variables
```

**2D DP:**
```python
def dp_2d(m, n):
    dp = [[0] * n for _ in range(m)]
    # ... fill dp
    return dp[m - 1][n - 1]
# Space: O(mn) - 2D array
```

**Optimized 2D DP:**
```python
def dp_2d_optimized(m, n):
    prev_row = [0] * n
    curr_row = [0] * n
    # ... fill rows
    return curr_row[n - 1]
# Space: O(n) - only two rows needed
```

### Graph Algorithms

**DFS - Recursive:**
```python
def dfs(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
# Space: O(V) - recursion stack + visited set = O(V)
```

**DFS - Iterative:**
```python
def dfs_iterative(graph, start):
    stack = [start]
    visited = set()
    while stack:
        node = stack.pop()
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)
# Space: O(V) - stack + visited = O(V)
```

**BFS:**
```python
def bfs(graph, start):
    queue = deque([start])
    visited = set()
    while queue:
        node = queue.popleft()
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)
# Space: O(V) - queue + visited = O(V)
```

## 📊 Space Complexity Comparison

| Algorithm/Structure | Space Complexity | Notes |
|---------------------|------------------|-------|
| Find Max | O(1) | Constant space |
| Copy Array | O(n) | Linear space |
| Merge Sort | O(n) | Additional array |
| Quick Sort | O(log n) | Recursion stack |
| Binary Search (Rec) | O(log n) | Recursion depth |
| Binary Search (Iter) | O(1) | No recursion |
| DFS | O(V) | Stack + visited |
| BFS | O(V) | Queue + visited |
| Fibonacci (Naive) | O(n) | Recursion stack |
| Fibonacci (Memo) | O(n) | Memo + stack |
| Fibonacci (Opt) | O(1) | Two variables |
| All Subsets | O(2ⁿ) | Exponential |
| 2D DP | O(mn) | 2D array |
| Adjacency Matrix | O(V²) | V×V matrix |
| Adjacency List | O(V+E) | Vertices + edges |

## 💡 Space Optimization Techniques

### 1. In-Place Algorithms

**Array Reversal:**
```python
def reverse_inplace(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
# Space: O(1) - no extra space
```

### 2. Space-Time Trade-offs

**Memoization vs Iteration:**
- Memoization: O(n) space, faster
- Iteration: O(1) space, may be slower
- Choose based on constraints

### 3. Reducing Recursion Depth

**Tail Recursion:**
```python
def factorial_tail(n, acc=1):
    if n <= 1:
        return acc
    return factorial_tail(n - 1, n * acc)
# Space: O(n) - still recursive
# Some languages optimize to O(1)
```

**Iterative Alternative:**
```python
def factorial_iter(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
# Space: O(1) - no recursion
```

### 4. Data Structure Choice

**Adjacency List vs Matrix:**
- List: O(V+E) space - sparse graphs
- Matrix: O(V²) space - dense graphs
- Choose based on graph density

## 🎯 Analyzing Space Complexity

### Step-by-Step Process

**1. Identify Space Sources:**
- Variables
- Arrays/data structures
- Recursion stack
- Function call stack

**2. Count Space Usage:**
- Count variables (usually O(1))
- Count array sizes
- Count recursion depth
- Sum all contributions

**3. Determine Dominant Term:**
- Focus on largest space consumer
- Drop constants
- Express in Big O

### Analysis Template

```python
# Algorithm: [Name]
# Space Analysis:

# Variables:
# - var1: O(?)
# - var2: O(?)

# Data Structures:
# - array: O(?)
# - set/map: O(?)

# Recursion:
# - Stack depth: O(?)
# - Total calls: O(?)

# Total Space: O(?)
```

## 🔍 Common Patterns

### Pattern 1: Constant Space Iteration
```python
for item in collection:
    process(item)
# Space: O(1) - single variable
```

### Pattern 2: Linear Space Storage
```python
result = []
for item in collection:
    result.append(process(item))
# Space: O(n) - result array
```

### Pattern 3: Logarithmic Recursion
```python
def divide_conquer(data):
    if base_case:
        return
    divide_conquer(data[:mid])
    divide_conquer(data[mid:])
# Space: O(log n) - recursion depth
```

### Pattern 4: Exponential Generation
```python
def generate_all(input):
    results = []
    for combination in all_combinations(input):
        results.append(combination)
    return results
# Space: O(2ⁿ) - all combinations
```

## 📈 Practical Considerations

### Memory Constraints
- **Embedded systems**: Minimize space
- **Mobile apps**: Consider memory limits
- **Large datasets**: Optimize for space
- **Streaming**: O(1) space preferred

### When Space Matters
- Limited memory environments
- Large input sizes
- Real-time systems
- Distributed systems

## 🔗 Related Resources

- [Time Complexity Cases](./../01-Time-Complexity-Cases/THEORY.md)
- [Amortized Analysis](./../03-Amortized-Analysis/THEORY.md)
- [Complexity Comparison Charts](./../04-Complexity-Comparison-Charts/THEORY.md)

---

**Optimize space usage to build efficient algorithms for memory-constrained environments!**
