# Cheat Sheets - Quick Reference Guides

## Overview
Quick reference cheat sheets for common DSA concepts, patterns, and algorithms. Perfect for last-minute review before interviews or coding competitions.

## 📚 Available Cheat Sheets

### 1. Complexity Analysis Cheat Sheet
**Quick Reference for Time/Space Complexity**

| Algorithm | Best Case | Average Case | Worst Case | Space |
|-----------|-----------|--------------|------------|-------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) |
| DFS | O(V+E) | O(V+E) | O(V+E) | O(V) |
| BFS | O(V+E) | O(V+E) | O(V+E) | O(V) |
| Dijkstra | O(V log V) | O(V log V) | O(V log V) | O(V) |

### 2. Data Structure Operations Cheat Sheet

**Arrays**
- Access: O(1)
- Search: O(n)
- Insert: O(n)
- Delete: O(n)

**Linked Lists**
- Access: O(n)
- Search: O(n)
- Insert: O(1)
- Delete: O(1)

**Hash Tables**
- Access: O(1) avg
- Search: O(1) avg
- Insert: O(1) avg
- Delete: O(1) avg

**Binary Trees**
- Access: O(log n) balanced
- Search: O(log n) balanced
- Insert: O(log n) balanced
- Delete: O(log n) balanced

### 3. Problem-Solving Patterns Cheat Sheet

**Two Pointers**
- When: Sorted arrays, palindromes, pairs
- Complexity: Usually O(n)
- Example: Two Sum, Three Sum

**Sliding Window**
- When: Subarray/substring problems
- Complexity: Usually O(n)
- Example: Longest substring, Maximum sum subarray

**Hash Map**
- When: Frequency counting, fast lookups
- Complexity: O(n) time, O(n) space
- Example: Group anagrams, Two sum

**Stack**
- When: Matching, reversal, parsing
- Complexity: Usually O(n)
- Example: Valid parentheses, Next greater element

**BFS/DFS**
- When: Tree/graph traversal
- Complexity: O(V+E)
- Example: Level order, Connected components

**Dynamic Programming**
- When: Overlapping subproblems
- Complexity: Usually O(n) or O(n²)
- Example: Fibonacci, Coin change

**Greedy**
- When: Optimal substructure
- Complexity: Usually O(n log n)
- Example: Activity selection, Meeting rooms

### 4. Python Built-in Functions Cheat Sheet

```python
# Collections
from collections import deque, Counter, defaultdict, OrderedDict
deque()  # Double-ended queue
Counter()  # Count frequencies
defaultdict(int)  # Default value dictionary

# Sorting
sorted(arr)  # Returns new sorted list
arr.sort()  # In-place sort
arr.sort(key=lambda x: x[1])  # Sort by key

# Common Operations
max(arr), min(arr)  # Maximum/minimum
sum(arr)  # Sum of elements
len(arr)  # Length
zip(a, b)  # Pair elements
enumerate(arr)  # Index and value
```

### 5. Java Collections Cheat Sheet

```java
// Lists
ArrayList<Integer> list = new ArrayList<>();
LinkedList<Integer> list = new LinkedList<>();

// Sets
HashSet<Integer> set = new HashSet<>();
TreeSet<Integer> set = new TreeSet<>();  // Sorted

// Maps
HashMap<K, V> map = new HashMap<>();
TreeMap<K, V> map = new TreeMap<>();  // Sorted

// Queues
Queue<Integer> q = new LinkedList<>();
PriorityQueue<Integer> pq = new PriorityQueue<>();
Deque<Integer> dq = new ArrayDeque<>();
```

### 6. Common Algorithms Template Cheat Sheet

**Binary Search Template**
```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

**DFS Template**
```python
def dfs(node, visited):
    visited.add(node)
    for neighbor in node.neighbors:
        if neighbor not in visited:
            dfs(neighbor, visited)
```

**BFS Template**
```python
def bfs(start):
    queue = deque([start])
    visited = {start}
    while queue:
        node = queue.popleft()
        for neighbor in node.neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

**DP Template**
```python
def dp_problem(n):
    dp = [0] * (n + 1)
    dp[0] = base_case
    for i in range(1, n + 1):
        dp[i] = transition(dp[i-1])
    return dp[n]
```

### 7. String Manipulation Cheat Sheet

**Common Operations**
- `str.split()` - Split by delimiter
- `str.join()` - Join list with separator
- `str.strip()` - Remove whitespace
- `str.lower()`, `str.upper()` - Case conversion
- `str.replace()` - Replace substring
- `str.startswith()`, `str.endswith()` - Check prefix/suffix
- `str.find()`, `str.index()` - Find substring
- `str.isalpha()`, `str.isdigit()` - Check type

### 8. Tree Traversal Cheat Sheet

**Inorder (Left-Root-Right)**
```python
def inorder(root):
    if root:
        inorder(root.left)
        print(root.val)
        inorder(root.right)
```

**Preorder (Root-Left-Right)**
```python
def preorder(root):
    if root:
        print(root.val)
        preorder(root.left)
        preorder(root.right)
```

**Postorder (Left-Right-Root)**
```python
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val)
```

**Level Order (BFS)**
```python
from collections import deque
def level_order(root):
    if not root: return []
    queue = deque([root])
    result = []
    while queue:
        node = queue.popleft()
        result.append(node.val)
        if node.left: queue.append(node.left)
        if node.right: queue.append(node.right)
    return result
```

### 9. Bit Manipulation Cheat Sheet

**Common Operations**
- `x & (x-1)` - Clear rightmost set bit
- `x & (-x)` - Get rightmost set bit
- `x | (1 << i)` - Set bit at position i
- `x & ~(1 << i)` - Clear bit at position i
- `x ^ (1 << i)` - Toggle bit at position i
- `(x >> i) & 1` - Get bit at position i
- `x & (x-1) == 0` - Check if power of 2

### 10. Graph Algorithms Cheat Sheet

**Adjacency List Representation**
```python
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}
```

**Dijkstra's Algorithm**
- Use: Shortest path in weighted graphs
- Data Structure: Priority Queue
- Complexity: O((V+E) log V)

**Floyd-Warshall**
- Use: All pairs shortest paths
- Complexity: O(V³)

**Topological Sort**
- Use: DAG ordering
- Methods: DFS or Kahn's algorithm

## 📥 Download Resources

- **Printable PDFs**: Available in `/cheat-sheets/pdf/` (when created)
- **One-page summaries**: Perfect for quick reference
- **Mobile-friendly**: Optimized for phones

## 💡 Usage Tips

1. **Print and Keep Handy**: Print cheat sheets for quick reference
2. **Digital Copies**: Keep on phone/tablet for offline access
3. **Customize**: Create your own cheat sheets with formulas you struggle with
4. **Regular Review**: Review cheat sheets regularly to memorize patterns
5. **Interview Prep**: Review before interviews for last-minute refresh

## 🔗 Related Resources

- [Practice Platforms](./../03-Practice-Platforms/THEORY.md)
- [Reference Books](./../04-Reference-Books/THEORY.md)
- [Useful Tools](./../05-Useful-Tools/THEORY.md)

---

**Keep these cheat sheets handy during practice and interviews!**
