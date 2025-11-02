# Amortized Analysis - Average Cost Over Operations

## Overview
Understanding amortized analysis - a method to analyze the average time per operation over a sequence of operations, providing a more accurate performance measure than worst-case analysis alone.

## 🎯 What is Amortized Analysis?

### Definition
Amortized analysis analyzes the average time per operation over a worst-case sequence of operations. It considers that expensive operations may be infrequent, making the average cost acceptable.

### Why Use Amortized Analysis?
- **Worst case** may be misleading
- **Average case** provides better insight
- **Real-world** operations often better than worst-case
- **Better understanding** of data structure performance

### Key Concept
Some operations are expensive but rare, while others are cheap and frequent. Amortized analysis accounts for this distribution.

## 📊 Methods of Amortized Analysis

### 1. Aggregate Method

**Approach:**
- Sum the cost of all operations
- Divide by number of operations
- Result is amortized cost per operation

**Example: Dynamic Array**

```python
class DynamicArray:
    def __init__(self):
        self.capacity = 1
        self.size = 0
        self.array = [None] * self.capacity
    
    def append(self, item):
        if self.size == self.capacity:
            # Expand: double capacity
            self.capacity *= 2
            new_array = [None] * self.capacity
            for i in range(self.size):
                new_array[i] = self.array[i]
            self.array = new_array  # O(n) operation
        
        self.array[self.size] = item
        self.size += 1  # O(1) operation

# Analysis:
# n appends total
# Resizing happens at: 1, 2, 4, 8, 16, ...
# Cost: 1 + 2 + 4 + 8 + ... + n/2 + n = 2n - 1
# Amortized: (2n - 1) / n ≈ O(1)
```

**Aggregate Method Steps:**
1. Count total operations: n appends
2. Sum all costs: 1 + 2 + 4 + ... + n = 2n - 1
3. Amortized cost: (2n - 1) / n = 2 - 1/n ≈ O(1)

### 2. Accounting Method (Banker's Method)

**Approach:**
- Assign credits to operations
- Cheap operations pay extra (credits)
- Expensive operations use credits
- Credits never go negative

**Example: Dynamic Array**

```python
# Each append operation:
# - Normal append: costs 3 credits
# - Resize operation: uses saved credits

# Credit allocation:
# - Regular append: 3 credits (1 for insert + 2 for future)
# - When resize needed: Use accumulated credits
```

**Accounting Steps:**
1. Charge each operation more than actual cost
2. Store extra charge as "credit"
3. Use credits for expensive operations
4. If credits never negative: amortized cost = charge

**Dynamic Array Accounting:**
- Charge: 3 credits per append
- Actual cost: 1 credit (normal) or n credits (resize)
- Resize at size n: Use n-1 accumulated credits
- Amortized: 3 credits = O(1)

### 3. Potential Method (Physicist's Method)

**Approach:**
- Define a potential function
- Potential represents "stored energy"
- Amortized cost = actual cost + change in potential
- Total amortized = total actual + final potential - initial potential

**Example: Dynamic Array**

```python
# Potential function: Φ(size, capacity) = 2 * size - capacity

# Initial: Φ(0, 1) = 2*0 - 1 = -1

# After n operations (all appends):
# - Regular append: actual = 1, ΔΦ = 2
#   Amortized = 1 + 2 = 3
# - Resize append: actual = n, ΔΦ = 2 - n = -(n-2)
#   Amortized = n - (n-2) = 2

# Average: O(1) per operation
```

**Potential Method Steps:**
1. Define potential function Φ(state)
2. Amortized cost = actual cost + ΔΦ
3. Sum amortized costs
4. Result: Total actual + Φ(final) - Φ(initial)

## 🔍 Common Examples

### 1. Dynamic Array (ArrayList)

**Operations:**
- Append: O(1) normal, O(n) when resizing
- Amortized: O(1) per append

**Analysis:**
```
Operations: append, append, append, ... (n times)
Resizing: at sizes 1, 2, 4, 8, 16, ...
Cost: 1 + 2 + 4 + 8 + ... + n = 2n - 1
Amortized: (2n - 1) / n ≈ 2 ≈ O(1)
```

### 2. Incrementing Binary Counter

**Operation:** Increment binary number (array of bits)

```python
def increment(counter):
    i = 0
    while i < len(counter) and counter[i] == 1:
        counter[i] = 0  # Flip bits
        i += 1
    if i < len(counter):
        counter[i] = 1

# Worst case: O(k) where k is number of bits
# But amortized: O(1) per increment
```

**Analysis:**
- Bit i flips every 2^i increments
- Total flips: n/2 + n/4 + n/8 + ... = n
- Amortized: n / n = O(1) per increment

### 3. Hash Table with Chaining

**Operations:**
- Insert: O(1) average, O(n) worst (all collisions)
- Lookup: O(1) average, O(n) worst
- Amortized: O(1) per operation (with good hash function)

**Analysis:**
- With good hash function: collisions rare
- Resizing maintains load factor
- Amortized: O(1) per operation

### 4. Fibonacci Heap Operations

**Operations:**
- Insert: O(1)
- Extract-Min: O(log n)
- Decrease-Key: O(1) amortized
- Delete: O(log n) amortized

**Amortized Analysis:**
- Most operations are cheap
- Expensive operations rare
- Amortized cost better than worst-case

### 5. Disjoint Set Union (Union-Find)

**Operations:**
- Union: O(α(n)) amortized with path compression
- Find: O(α(n)) amortized with path compression
- α(n) is inverse Ackermann function (very slow growing)

**Analysis:**
- Without optimization: O(n) worst-case
- With path compression + union by rank: O(α(n)) amortized
- α(n) < 5 for all practical n

## 📐 Analyzing Amortized Complexity

### Step-by-Step Process

**1. Identify Operations:**
- List all operations
- Identify expensive ones
- Identify cheap ones

**2. Choose Analysis Method:**
- Aggregate: Simple summation
- Accounting: Credit-based
- Potential: Energy-based

**3. Apply Method:**
- Aggregate: Sum costs, divide
- Accounting: Assign credits
- Potential: Define function

**4. Verify:**
- Check credits never negative (accounting)
- Check potential non-negative (potential)
- Verify amortized bound

### Analysis Template

```
Operation Sequence: [List operations]
Analysis Method: [Aggregate/Accounting/Potential]

Aggregate Method:
- Total cost: Sum of all operations
- Number of operations: n
- Amortized cost: Total / n = O(?)

Accounting Method:
- Charge per operation: ?
- Actual cost: ?
- Credit accumulation: ?
- Amortized: O(?)

Potential Method:
- Potential function: Φ(?) = ?
- Amortized = actual + ΔΦ
- Amortized: O(?)
```

## 💡 Practical Applications

### When Amortized Analysis Applies

**1. Data Structures:**
- Dynamic arrays
- Hash tables
- Priority queues
- Disjoint sets

**2. Algorithms:**
- Incrementing counters
- String concatenation
- Graph algorithms with path compression

**3. Real-World:**
- Memory allocation
- Garbage collection
- Network protocols

### When NOT to Use

**❌ Don't use when:**
- Single operation analysis needed
- Worst-case guarantees required
- Real-time constraints exist
- Operations independent (no sequence)

**✅ Use when:**
- Sequence of operations
- Some operations expensive but rare
- Average performance matters
- Worst-case misleading

## 📊 Amortized vs Worst-Case

### Comparison

| Aspect | Worst-Case | Amortized |
|--------|------------|-----------|
| Guarantee | Every operation | Sequence average |
| Use Case | Real-time systems | General applications |
| Analysis | Single operation | Sequence of operations |
| Bound | Tight for each op | Average over sequence |

### Example: Dynamic Array

**Worst-Case Analysis:**
- Single append: O(n) when resizing
- Misleading: suggests all operations expensive

**Amortized Analysis:**
- Sequence of n appends: O(1) per operation
- Accurate: reflects actual performance

## 🎯 Key Insights

### Important Points

1. **Amortized ≠ Average**
   - Amortized: Worst-case sequence average
   - Average: Random input average

2. **Amortized Bounds**
   - Guarantee over sequence
   - Not per individual operation
   - Better than worst-case alone

3. **Method Selection**
   - Aggregate: Simplest
   - Accounting: Intuitive
   - Potential: Most powerful

4. **Practical Value**
   - Better performance understanding
   - More accurate predictions
   - Optimized implementations

## 📈 Advanced Concepts

### Amortized Analysis with Deletions

**Dynamic Array with Deletions:**
- Need to shrink when too empty
- Lazy shrinking: Only shrink when 25% full
- Amortized: O(1) per operation

### Multiple Operations

**Mixed Operations:**
- Insert and delete
- Different costs
- Amortized over mixed sequence

### Competitive Analysis

**Online Algorithms:**
- Make decisions without full information
- Compare to optimal offline algorithm
- Amortized competitive ratio

## 🔗 Related Resources

- [Time Complexity Cases](./../01-Time-Complexity-Cases/THEORY.md)
- [Space Complexity Cases](./../02-Space-Complexity-Cases/THEORY.md)
- [Complexity Comparison Charts](./../04-Complexity-Comparison-Charts/THEORY.md)

---

**Amortized analysis reveals the true average performance of data structures and algorithms!**
