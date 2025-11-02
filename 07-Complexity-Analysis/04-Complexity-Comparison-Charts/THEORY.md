# Complexity Comparison Charts - Visual Guide

## Overview
Comprehensive visual and tabular comparison of time and space complexities across different algorithms, data structures, and operations. Essential reference for choosing the right algorithm.

## 📊 Time Complexity Comparison

### Big O Notation Growth Rates

```
Function        | n=10    | n=100   | n=1000  | Growth Rate
----------------|---------|---------|---------|-------------
O(1)            | 1       | 1       | 1       | Constant (Best)
O(log n)        | ~3      | ~7      | ~10     | Logarithmic
O(√n)           | ~3      | 10      | ~32     | Square Root
O(n)            | 10      | 100     | 1000    | Linear
O(n log n)      | ~33     | ~664    | ~9966   | Linearithmic
O(n²)           | 100     | 10,000  | 1M      | Quadratic
O(n³)           | 1,000   | 1M      | 1B      | Cubic
O(2ⁿ)           | 1,024   | 1.27×10³⁰| ~10³⁰¹ | Exponential (Worst)
O(n!)           | 3.6M    | 9.3×10¹⁵⁷ | ~10²⁵⁶⁰ | Factorial (Extremely Slow)
```

### Visual Growth Comparison

```
O(1)        : ▁
O(log n)    : ▂
O(n)        : ▄
O(n log n)  : ▅
O(n²)       : ▆
O(n³)       : ▇
O(2ⁿ)       : ████████████████████████████████ (Off the chart!)
O(n!)       : ████████████████████████████████ (Impossible!)
```

## 🔍 Sorting Algorithms Comparison

| Algorithm | Best | Average | Worst | Space | Stable | In-Place |
|-----------|------|---------|-------|-------|--------|----------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No | Yes |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes | Yes |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | No |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No | Yes |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No | Yes |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes | No |
| Radix Sort | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n+k) | Yes | No |
| Bucket Sort | O(n+k) | O(n+k) | O(n²) | O(n) | Yes | No |
| Tim Sort | O(n) | O(n log n) | O(n log n) | O(n) | Yes | No |

**Notes:**
- k = range of input values
- d = number of digits
- Stable = preserves relative order of equal elements
- In-Place = uses O(1) extra space

## 🔎 Searching Algorithms Comparison

| Algorithm | Best | Average | Worst | Space | Prerequisites |
|-----------|------|---------|-------|-------|--------------|
| Linear Search | O(1) | O(n) | O(n) | O(1) | None |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) | Sorted array |
| Ternary Search | O(1) | O(log₃ n) | O(log₃ n) | O(1) | Sorted array |
| Interpolation Search | O(1) | O(log log n) | O(n) | O(1) | Sorted, uniform |
| Exponential Search | O(1) | O(log n) | O(log n) | O(1) | Sorted array |
| Hash Table Lookup | O(1) | O(1) | O(n) | O(n) | Hash function |

## 🌳 Tree Operations Comparison

| Operation | Array | Linked List | BST (Balanced) | BST (Unbalanced) | Hash Table |
|-----------|-------|-------------|----------------|------------------|------------|
| Search | O(n) | O(n) | O(log n) | O(n) | O(1) avg |
| Insert | O(n) | O(1) | O(log n) | O(n) | O(1) avg |
| Delete | O(n) | O(1) | O(log n) | O(n) | O(1) avg |
| Access | O(1) | O(n) | O(log n) | O(n) | O(1) avg |
| Min/Max | O(n) | O(n) | O(log n) | O(n) | O(n) |

### Binary Tree Traversals

| Traversal | Time | Space (Recursive) | Space (Iterative) |
|-----------|------|-------------------|-------------------|
| Inorder | O(n) | O(h) | O(h) |
| Preorder | O(n) | O(h) | O(h) |
| Postorder | O(n) | O(h) | O(h) |
| Level Order | O(n) | O(n) | O(n) |

**Note:** h = height of tree (log n for balanced, n for skewed)

## 🕸️ Graph Algorithms Comparison

| Algorithm | Time | Space | Use Case |
|-----------|------|-------|----------|
| **Traversal** |
| DFS (Adjacency List) | O(V + E) | O(V) | Graph exploration |
| DFS (Adjacency Matrix) | O(V²) | O(V) | Dense graphs |
| BFS (Adjacency List) | O(V + E) | O(V) | Shortest path (unweighted) |
| BFS (Adjacency Matrix) | O(V²) | O(V) | Dense graphs |
| **Shortest Path** |
| Dijkstra (Binary Heap) | O((V+E) log V) | O(V) | Single source, non-negative |
| Dijkstra (Fibonacci Heap) | O(E + V log V) | O(V) | Optimized Dijkstra |
| Bellman-Ford | O(VE) | O(V) | Negative edges allowed |
| Floyd-Warshall | O(V³) | O(V²) | All pairs shortest path |
| **MST** |
| Prim (Binary Heap) | O((V+E) log V) | O(V) | Dense graphs |
| Prim (Fibonacci Heap) | O(E + V log V) | O(V) | Optimized Prim |
| Kruskal | O(E log E) | O(V) | Sparse graphs |
| **Other** |
| Topological Sort (DFS) | O(V + E) | O(V) | DAG ordering |
| Strongly Connected (Kosaraju) | O(V + E) | O(V) | Find SCCs |
| Cycle Detection (DFS) | O(V + E) | O(V) | Detect cycles |

**Notes:**
- V = number of vertices
- E = number of edges
- DAG = Directed Acyclic Graph
- SCC = Strongly Connected Component

## 📊 Data Structure Operations Comparison

### Fundamental Operations

| Operation | Array | Linked List | Stack | Queue | Hash Table | BST |
|-----------|-------|-------------|-------|-------|------------|-----|
| Access | O(1) | O(n) | O(n) | O(n) | O(1) avg | O(log n) |
| Search | O(n) | O(n) | O(n) | O(n) | O(1) avg | O(log n) |
| Insert | O(n) | O(1) | O(1) | O(1) | O(1) avg | O(log n) |
| Delete | O(n) | O(1) | O(1) | O(1) | O(1) avg | O(log n) |

### Advanced Data Structures

| Structure | Search | Insert | Delete | Space | Notes |
|-----------|--------|--------|--------|-------|-------|
| Binary Heap | O(n) | O(log n) | O(log n) | O(n) | Find min/max O(1) |
| Trie | O(m) | O(m) | O(m) | O(ALPHABET×N×M) | m = key length |
| Segment Tree | O(log n) | O(log n) | O(log n) | O(n) | Range queries |
| Fenwick Tree | O(log n) | O(log n) | O(log n) | O(n) | Prefix sums |
| Bloom Filter | O(k) | O(k) | N/A | O(m) | False positives possible |

## 🔄 Dynamic Programming Patterns

| Problem Type | Time | Space | Optimization |
|--------------|------|-------|---------------|
| 1D DP | O(n) | O(n) | O(1) possible |
| 2D DP | O(mn) | O(mn) | O(min(m,n)) possible |
| DP on Trees | O(n) | O(h) | Typically O(n) |
| DP on Graphs | O(V + E) | O(V) | Depends on problem |
| Knapsack (0/1) | O(nW) | O(nW) | O(W) space possible |
| LCS | O(mn) | O(mn) | O(min(m,n)) space |

**Notes:**
- W = capacity (knapsack)
- m, n = string lengths (LCS)

## 🎯 Problem-Solving Patterns Comparison

| Pattern | Time Complexity | Space Complexity | When to Use |
|---------|----------------|------------------|-------------|
| Two Pointers | O(n) | O(1) | Sorted arrays, palindromes |
| Sliding Window | O(n) | O(1) or O(k) | Subarray/substring problems |
| Hash Map | O(n) | O(n) | Frequency, lookups, pairs |
| Stack | O(n) | O(n) | Matching, parsing, reversal |
| Queue/BFS | O(V+E) | O(V) | Level-order, shortest path |
| DFS/Backtracking | O(2ⁿ) or O(V+E) | O(n) or O(V) | Exploration, combinations |
| Greedy | O(n log n) | O(1) to O(n) | Optimal substructure |
| Divide & Conquer | O(n log n) | O(log n) to O(n) | Merge sort, quick sort |
| Binary Search | O(log n) | O(1) | Sorted data, search space |

## 📈 Complexity Growth Visualization

### For n = 1000

```
Operation Count:
─────────────────────────────────────────────────────────
O(1)        : ▁ 1
O(log n)    : ▂ 10
O(n)        : ▃ 1,000
O(n log n)  : ▄ 10,000
O(n²)       : ▅ 1,000,000
O(n³)       : ▆ 1,000,000,000
O(2ⁿ)       : ████████████████████████████████ 2^1000 (impossible!)
```

### Practical Implications

**For n = 1,000,000:**
- O(n log n): ~20 million operations ✅ Feasible
- O(n²): ~1 trillion operations ❌ Too slow
- O(2ⁿ): Impossible ❌

## 🎨 Choosing the Right Algorithm

### Decision Matrix

**Small Data (n < 100):**
- Any algorithm works
- Focus on simplicity
- O(n²) acceptable

**Medium Data (100 < n < 10,000):**
- Prefer O(n log n) or better
- O(n²) may work with optimizations
- Consider space constraints

**Large Data (n > 10,000):**
- Must use O(n log n) or better
- Avoid O(n²) and worse
- Consider distributed solutions

### By Operation Type

**Searching:**
- Sorted data: Binary Search O(log n)
- Unsorted: Linear Search O(n) or Hash Table O(1)

**Sorting:**
- General: Quick Sort or Merge Sort O(n log n)
- Small data: Insertion Sort O(n²)
- Integer data: Counting/Radix Sort O(n+k)

**Graphs:**
- Sparse: Adjacency List
- Dense: Adjacency Matrix
- Shortest path: Dijkstra or BFS

## 💡 Complexity Cheat Sheet

### Quick Reference

**Excellent (Use These):**
- O(1) - Constant
- O(log n) - Logarithmic
- O(n) - Linear

**Good (Acceptable):**
- O(n log n) - Linearithmic
- O(√n) - Square root
- O(n²) - Quadratic (for small n)

**Avoid:**
- O(n³) - Cubic
- O(2ⁿ) - Exponential
- O(n!) - Factorial

### Memory Considerations

**Space Complexity Priority:**
1. O(1) - Ideal
2. O(log n) - Excellent
3. O(n) - Good
4. O(n log n) - Acceptable
5. O(n²) - Use carefully
6. O(2ⁿ) - Avoid

## 📊 Real-World Performance Estimates

### Modern Computer (1 billion operations/second)

| Complexity | n=1000 | n=1M | n=1B |
|------------|--------|------|------|
| O(n) | 0.001ms | 1ms | 1s |
| O(n log n) | 0.01ms | 20ms | 30s |
| O(n²) | 1ms | 16min | 31 years |
| O(n³) | 1s | 31 years | 31 billion years |
| O(2ⁿ) | 10³⁰¹ years | Impossible | Impossible |

## 🔗 Related Resources

- [Time Complexity Cases](./../01-Time-Complexity-Cases/THEORY.md)
- [Space Complexity Cases](./../02-Space-Complexity-Cases/THEORY.md)
- [Amortized Analysis](./../03-Amortized-Analysis/THEORY.md)

---

**Use these charts to quickly compare algorithms and make informed decisions about which to use!**
