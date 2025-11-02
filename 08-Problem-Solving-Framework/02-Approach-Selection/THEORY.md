# Approach Selection - Choosing the Right Strategy

## Overview
Systematic guide to selecting the optimal approach for solving problems. Learn to evaluate multiple approaches, consider trade-offs, and choose the best strategy.

## 🎯 Why Approach Selection Matters

### Benefits
- **Efficiency**: Right approach saves time
- **Correctness**: Appropriate technique leads to correct solution
- **Optimization**: Better approach = better performance
- **Interview Success**: Shows problem-solving maturity

## 🔄 Approach Selection Process

### Step 1: Generate Multiple Approaches

**Always Consider:**
- Brute force solution
- Optimized solution
- Alternative perspectives
- Multiple data structures
- Different algorithms

**Example: Two Sum Problem**

**Approach 1: Brute Force**
```python
# Check all pairs
for i in range(n):
    for j in range(i+1, n):
        if arr[i] + arr[j] == target:
            return [i, j]
# Time: O(n²), Space: O(1)
```

**Approach 2: Hash Map**
```python
# Store seen numbers
seen = {}
for i, num in enumerate(arr):
    complement = target - num
    if complement in seen:
        return [seen[complement], i]
    seen[num] = i
# Time: O(n), Space: O(n)
```

**Approach 3: Two Pointers (if sorted)**
```python
# Sort first, then two pointers
left, right = 0, len(arr) - 1
while left < right:
    if arr[left] + arr[right] == target:
        return [left, right]
    elif arr[left] + arr[right] < target:
        left += 1
    else:
        right -= 1
# Time: O(n log n) if sorting, O(n) otherwise
```

### Step 2: Analyze Each Approach

**Evaluation Criteria:**

**1. Time Complexity**
- Best case
- Average case
- Worst case
- Amortized (if applicable)

**2. Space Complexity**
- Auxiliary space
- Total space
- Recursion stack (if applicable)

**3. Implementation Complexity**
- Code simplicity
- Edge case handling
- Error-prone areas
- Maintenance

**4. Constraints Satisfaction**
- Meets time requirements?
- Meets space requirements?
- Handles all edge cases?
- Scalable?

**5. Readability**
- Code clarity
- Comments needed
- Team understanding
- Interview presentation

### Step 3: Compare Approaches

**Comparison Table:**

| Approach | Time | Space | Complexity | Pros | Cons |
|----------|------|-------|------------|------|------|
| Brute Force | O(n²) | O(1) | Simple | Easy to implement | Slow |
| Hash Map | O(n) | O(n) | Medium | Fast | Uses extra space |
| Two Pointers | O(n) | O(1) | Medium | Efficient | Requires sorted |

### Step 4: Consider Trade-offs

**Common Trade-offs:**

**Time vs Space:**
- More space → Faster time
- Less space → May be slower
- Example: Hash table vs linear search

**Simplicity vs Efficiency:**
- Simple code → Easier to understand
- Complex code → Better performance
- Example: Brute force vs optimized

**General vs Specific:**
- General solution → Works for many cases
- Specific solution → Optimized for case
- Example: General sort vs counting sort

### Step 5: Select Optimal Approach

**Decision Factors:**

**1. Constraints:**
- If n is small → Brute force OK
- If n is large → Need optimization
- If space limited → Choose space-efficient

**2. Problem Type:**
- Pattern recognition helps
- Similar problems guide choice
- Category suggests technique

**3. Interview Context:**
- Show optimization thinking
- Discuss trade-offs
- Start simple, then optimize

**4. Real-world Context:**
- Maintenance considerations
- Team familiarity
- Performance requirements

## 🎨 Approach Categories

### 1. Brute Force Approaches

**When to Use:**
- Small input size
- Simple implementation
- Starting point for optimization
- No better approach obvious

**Characteristics:**
- Try all possibilities
- Usually O(n²) or worse
- Easy to understand
- Guaranteed to work

**Example:**
```python
# Find maximum subarray sum
def brute_force(arr):
    max_sum = float('-inf')
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            current_sum = sum(arr[i:j+1])
            max_sum = max(max_sum, current_sum)
    return max_sum
# Time: O(n³), Space: O(1)
```

### 2. Greedy Approaches

**When to Use:**
- Optimal substructure
- Greedy choice property
- Local optimal → Global optimal
- Activity selection, scheduling

**Characteristics:**
- Make locally optimal choices
- Usually O(n log n) for sorting
- Fast and simple
- May not always be optimal

**Example:**
```python
# Activity selection problem
def activity_selection(activities):
    activities.sort(key=lambda x: x[1])  # Sort by end time
    selected = [activities[0]]
    for activity in activities[1:]:
        if activity[0] >= selected[-1][1]:
            selected.append(activity)
    return selected
# Time: O(n log n), Space: O(n)
```

### 3. Dynamic Programming

**When to Use:**
- Overlapping subproblems
- Optimal substructure
- Can break into subproblems
- Memoization helpful

**Characteristics:**
- Store results of subproblems
- Usually O(n) or O(n²) time
- O(n) or O(n²) space
- Powerful for optimization

**Example:**
```python
# Fibonacci with DP
def fib_dp(n):
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
# Time: O(n), Space: O(n)
```

### 4. Divide and Conquer

**When to Use:**
- Problem can be divided
- Subproblems independent
- Combine solutions easily
- Sorting, searching

**Characteristics:**
- Divide into smaller problems
- Solve recursively
- Combine solutions
- Usually O(n log n)

**Example:**
```python
# Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
# Time: O(n log n), Space: O(n)
```

### 5. Two Pointers

**When to Use:**
- Sorted arrays
- Palindromes
- Pair problems
- Opposite ends

**Characteristics:**
- Two indices moving
- Usually O(n) time
- O(1) space
- Very efficient

**Example:**
```python
# Two sum in sorted array
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []
# Time: O(n), Space: O(1)
```

### 6. Sliding Window

**When to Use:**
- Subarray problems
- Substring problems
- Fixed/variable window
- Optimization problems

**Characteristics:**
- Maintain window
- Expand/contract
- Usually O(n) time
- O(1) or O(k) space

**Example:**
```python
# Maximum sum subarray of size k
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    return max_sum
# Time: O(n), Space: O(1)
```

### 7. Hash Map/Set

**When to Use:**
- Frequency counting
- Fast lookups
- Pair problems
- Duplicate detection

**Characteristics:**
- O(1) average lookup
- O(n) space
- Very fast
- Useful optimization

**Example:**
```python
# Group anagrams
def group_anagrams(strs):
    groups = {}
    for s in strs:
        key = ''.join(sorted(s))
        groups.setdefault(key, []).append(s)
    return list(groups.values())
# Time: O(n*k log k), Space: O(n)
```

### 8. Backtracking

**When to Use:**
- Generate all possibilities
- Constraint satisfaction
- Combinations/permutations
- N-Queens, Sudoku

**Characteristics:**
- Try possibilities
- Backtrack if invalid
- Usually exponential time
- Generate all solutions

**Example:**
```python
# Generate all subsets
def subsets(nums):
    result = []
    def backtrack(start, current):
        result.append(current[:])
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()
    backtrack(0, [])
    return result
# Time: O(2ⁿ), Space: O(n)
```

## 📊 Decision Framework

### Problem → Approach Mapping

**Array Problems:**
- Sorted → Two pointers or Binary search
- Subarray → Sliding window
- Pairs → Hash map or Two pointers
- Frequency → Hash map

**String Problems:**
- Pattern matching → KMP or Hash
- Palindromes → Two pointers
- Anagrams → Hash map
- Substring → Sliding window

**Tree Problems:**
- Traversal → DFS or BFS
- Path problems → DFS
- Level order → BFS
- Validation → DFS with conditions

**Graph Problems:**
- Shortest path → BFS or Dijkstra
- Cycles → DFS
- Connected → DFS/BFS
- Topological sort → DFS

**DP Problems:**
- Overlapping subproblems → Memoization
- Optimal substructure → DP
- Sequences → 1D DP
- Grids → 2D DP

## 💡 Approach Selection Tips

### 1. Start Simple
- Begin with brute force
- Understand problem clearly
- Then optimize

### 2. Consider Constraints
- Small n → Brute force OK
- Large n → Need optimization
- Space limits → Choose carefully

### 3. Look for Patterns
- Similar to known problems?
- Standard technique applies?
- Pattern recognition helps

### 4. Think About Edge Cases
- Does approach handle all cases?
- Edge cases affect choice?
- Simpler approach better for edges?

### 5. Interview Context
- Discuss multiple approaches
- Show optimization thinking
- Consider trade-offs
- Start simple, then optimize

## 🎯 Common Mistakes

### ❌ Avoid These:

1. **Jumping to Solution**
   - Don't code immediately
   - Analyze first

2. **Ignoring Constraints**
   - Check size limits
   - Verify complexity needs

3. **Overcomplicating**
   - Simple may be better
   - Don't over-engineer

4. **Not Considering Alternatives**
   - Always think of multiple ways
   - Compare approaches

5. **Ignoring Space**
   - Consider memory limits
   - Space-time trade-offs

## 🔗 Related Resources

- [Problem Analysis](./../01-Problem-Analysis/THEORY.md)
- [Complexity Evaluation](./../03-Complexity-Evaluation/THEORY.md)
- [Solution Verification](./../05-Solution-Verification/THEORY.md)

---

**Choosing the right approach is half the battle in problem-solving!**
