# Time Complexity Cases - Comprehensive Analysis

## Overview
Detailed analysis of time complexity for various algorithm cases, including best case, average case, worst case scenarios, and practical examples.

## 🎯 Understanding Time Complexity Cases

### Why Analyze Different Cases?
- **Best Case**: Ideal scenario performance
- **Average Case**: Expected performance in typical usage
- **Worst Case**: Maximum time for any input
- **Amortized**: Average cost over sequence of operations

## 📊 Common Algorithms - Complexity Cases

### 1. Sorting Algorithms

#### Quick Sort
- **Best Case**: O(n log n) - When pivot divides array equally
- **Average Case**: O(n log n) - Random pivot selection
- **Worst Case**: O(n²) - Pivot is always smallest/largest element
- **Space**: O(log n) - Recursion stack

**Worst Case Scenario:**
```
Input: [1, 2, 3, 4, 5] (sorted array)
Pivot: Always first element
Result: O(n²) - each partition creates n-1, n-2, ... partitions
```

**Best Case Scenario:**
```
Input: Random array
Pivot: Always middle element
Result: O(n log n) - balanced partitions
```

#### Merge Sort
- **Best Case**: O(n log n) - Always balanced merges
- **Average Case**: O(n log n) - Consistent performance
- **Worst Case**: O(n log n) - Always balanced merges
- **Space**: O(n) - Additional array for merging

**Why Same for All Cases?**
Merge sort always divides array in half, regardless of input order.

#### Insertion Sort
- **Best Case**: O(n) - Already sorted array
- **Average Case**: O(n²) - Random elements
- **Worst Case**: O(n²) - Reverse sorted array
- **Space**: O(1) - In-place sorting

**Best Case Example:**
```
Input: [1, 2, 3, 4, 5]
Each element only compared once: O(n)
```

**Worst Case Example:**
```
Input: [5, 4, 3, 2, 1]
Each element compared with all previous: O(n²)
```

### 2. Searching Algorithms

#### Linear Search
- **Best Case**: O(1) - Element at first position
- **Average Case**: O(n/2) ≈ O(n) - Element in middle
- **Worst Case**: O(n) - Element at last or not found
- **Space**: O(1)

**Case Analysis:**
```python
# Best: Target at index 0
arr = [5, 3, 8, 1, 9]
target = 5  # Found immediately: O(1)

# Average: Target in middle
arr = [5, 3, 8, 1, 9]
target = 8  # Found at index 2: O(n/2)

# Worst: Target at end or not present
arr = [5, 3, 8, 1, 9]
target = 9  # Found at index 4: O(n)
target = 10  # Not found: O(n)
```

#### Binary Search
- **Best Case**: O(1) - Target at middle
- **Average Case**: O(log n) - Typical search
- **Worst Case**: O(log n) - Target at leaf
- **Space**: O(1) iterative, O(log n) recursive

**Why Always O(log n) Worst Case?**
Binary search eliminates half the search space each iteration.

### 3. Graph Algorithms

#### Depth-First Search (DFS)
- **Best Case**: O(V) - Target at root
- **Average Case**: O(V + E) - Typical traversal
- **Worst Case**: O(V + E) - Complete traversal
- **Space**: O(V) - Stack space

**Case Scenarios:**
```
Best: Find target immediately at starting node
Average: Traverse portion of graph
Worst: Must traverse entire graph
```

#### Breadth-First Search (BFS)
- **Best Case**: O(1) - Target at root
- **Average Case**: O(V + E) - Typical search
- **Worst Case**: O(V + E) - Complete traversal
- **Space**: O(V) - Queue space

#### Dijkstra's Algorithm
- **Best Case**: O(V log V) - Single node graph
- **Average Case**: O((V + E) log V) - Typical graph
- **Worst Case**: O((V + E) log V) - Dense graph
- **Space**: O(V) - Priority queue

### 4. Dynamic Programming

#### Fibonacci
**Naive Recursion:**
- **Best Case**: O(2ⁿ) - Same as worst
- **Average Case**: O(2ⁿ) - Exponential
- **Worst Case**: O(2ⁿ) - Exponential
- **Space**: O(n) - Recursion stack

**Memoized:**
- **Best Case**: O(n) - First calculation
- **Average Case**: O(n) - Cached results
- **Worst Case**: O(n) - All calculations
- **Space**: O(n) - Memo array + stack

**Iterative (Bottom-Up):**
- **Best/Average/Worst**: O(n) - Always linear
- **Space**: O(1) - Optimized

### 5. String Algorithms

#### String Matching - Naive
- **Best Case**: O(n) - Pattern at start
- **Average Case**: O(mn) - Random text
- **Worst Case**: O(mn) - Pattern repeated
- **Space**: O(1)

**Example:**
```
Text: "AAAAA"
Pattern: "AA"
Best: Found at start immediately
Worst: Must check all positions
```

#### KMP Algorithm
- **Best Case**: O(n) - Early match
- **Average Case**: O(n + m) - Efficient matching
- **Worst Case**: O(n + m) - Always optimal
- **Space**: O(m) - Prefix table

### 6. Tree Operations

#### Binary Search Tree Search
- **Best Case**: O(1) - Root node
- **Average Case**: O(log n) - Balanced tree
- **Worst Case**: O(n) - Skewed tree (linked list)
- **Space**: O(1) iterative, O(h) recursive

**Worst Case - Skewed Tree:**
```
Tree: 1
       \
        2
         \
          3
           \
            4
Result: O(n) - like linear search
```

**Best Case - Balanced Tree:**
```
Tree:     2
        /   \
       1     3
            / \
           4   5
Result: O(log n) - height is log n
```

#### Tree Traversal
- **All Cases**: O(n) - Must visit every node
- **Space**: O(h) - Height of tree (stack)

## 📈 Complexity Case Examples

### Example 1: Array Operations

**Find Maximum:**
```python
def find_max(arr):
    max_val = arr[0]  # O(1)
    for i in range(1, len(arr)):  # O(n)
        if arr[i] > max_val:
            max_val = arr[i]
    return max_val

# Best: O(1) if array size 1
# Average: O(n) typical
# Worst: O(n) always scans all elements
```

**Contains Duplicate:**
```python
def has_duplicate(arr):
    seen = set()
    for num in arr:
        if num in seen:  # O(1) average
            return True
        seen.add(num)
    return False

# Best: O(1) - duplicate at index 1
# Average: O(n) - duplicate in middle
# Worst: O(n) - no duplicates, check all
```

### Example 2: Nested Loops

**Print All Pairs:**
```python
def print_pairs(arr):
    for i in range(len(arr)):      # O(n)
        for j in range(i+1, len(arr)):  # O(n-i)
            print(arr[i], arr[j])

# Total: O(n²) for all cases
# Best/Average/Worst: O(n²) - always same
```

**Early Exit Pattern:**
```python
def find_pair_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == target:
                return (i, j)  # Early exit
    return None

# Best: O(1) - pair at (0, 1)
# Average: O(n²) - pair in middle
# Worst: O(n²) - no pair exists
```

### Example 3: Divide and Conquer

**Binary Search Recursive:**
```python
def binary_search(arr, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid+1, right)
    else:
        return binary_search(arr, target, left, mid-1)

# Best: O(1) - target at middle
# Average: O(log n) - typical search
# Worst: O(log n) - leaf nodes
```

## 🔍 Analyzing Complexity Cases

### Step-by-Step Analysis

**1. Identify Input Characteristics:**
- What makes best case?
- What makes worst case?
- Typical input distribution?

**2. Trace Algorithm Execution:**
- Follow code path for each case
- Count operations
- Identify bottlenecks

**3. Count Operations:**
- Loop iterations
- Recursive calls
- Comparisons
- Array accesses

**4. Express in Big O:**
- Drop constants
- Focus on dominant term
- Consider all cases

### Analysis Template

```python
# Algorithm: [Name]
# Input: [Description]

# Best Case:
# Scenario: [Description]
# Operations: [Count]
# Complexity: O(?)

# Average Case:
# Scenario: [Description]
# Operations: [Count]
# Complexity: O(?)

# Worst Case:
# Scenario: [Description]
# Operations: [Count]
# Complexity: O(?)
```

## 💡 Practical Considerations

### When Best Case Matters
- **Input is known to be favorable**
- **Optimizing for specific scenarios**
- **Expected data characteristics**

### When Average Case Matters
- **Random input distribution**
- **Typical usage patterns**
- **Expected performance**

### When Worst Case Matters
- **Critical systems**
- **Real-time applications**
- **Security considerations**
- **Guaranteed performance**

## 📊 Complexity Comparison by Case

| Algorithm | Best | Average | Worst | Space |
|-----------|------|---------|-------|-------|
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Linear Search | O(1) | O(n) | O(n) | O(1) |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) |
| DFS | O(V) | O(V+E) | O(V+E) | O(V) |
| BFS | O(1) | O(V+E) | O(V+E) | O(V) |
| BST Search | O(1) | O(log n) | O(n) | O(1) |

## 🎯 Key Takeaways

1. **Always analyze all cases** - Don't assume best case
2. **Worst case is critical** - For guaranteed performance
3. **Average case is practical** - For typical usage
4. **Best case is optimistic** - Rarely achievable
5. **Consider input characteristics** - Affects which case applies

## 🔗 Related Resources

- [Space Complexity Cases](./../02-Space-Complexity-Cases/THEORY.md)
- [Amortized Analysis](./../03-Amortized-Analysis/THEORY.md)
- [Complexity Comparison Charts](./../04-Complexity-Comparison-Charts/THEORY.md)

---

**Understanding different complexity cases helps choose the right algorithm for your use case!**
