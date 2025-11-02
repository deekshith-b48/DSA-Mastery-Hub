# Problem Analysis - Systematic Approach

## Overview
Comprehensive guide to analyzing problems systematically before solving them. Learn to break down complex problems, identify key components, and understand requirements thoroughly.

## 🎯 Why Problem Analysis Matters

### Benefits
- **Saves Time**: Avoid wrong approaches
- **Reduces Errors**: Catch edge cases early
- **Improves Solutions**: Better understanding = better solutions
- **Builds Confidence**: Clear understanding reduces anxiety
- **Interview Success**: Shows analytical thinking

## 📋 Problem Analysis Framework

### Step 1: Read and Understand

**Initial Reading:**
- Read problem statement completely
- Don't skip examples
- Note constraints and requirements
- Identify key terms

**Key Questions:**
- What is the problem asking for?
- What is the input format?
- What is the expected output?
- Are there any constraints?

### Step 2: Identify Problem Type

**Common Categories:**
- **Array/String Manipulation**
- **Tree/Graph Problems**
- **Dynamic Programming**
- **Greedy Algorithms**
- **Backtracking**
- **Math/Number Theory**
- **System Design**

**Pattern Recognition:**
- Sorted array → Binary search possible
- Subarray/substring → Sliding window
- All combinations → Backtracking
- Optimal substructure → DP or Greedy
- Relationships → Graph

### Step 3: Clarify Requirements

**Ask Clarifying Questions:**
- Can input be empty/null?
- Are there duplicates allowed?
- Should I handle edge cases?
- Can I modify the input?
- What should I return for edge cases?
- Are numbers always positive?
- Is the data sorted?
- What's the expected range of values?

**Example Clarifications:**
```
Original: "Find two numbers that sum to target"

Clarifications:
- Can there be multiple pairs?
- Should I return indices or values?
- What if no pair exists?
- Are numbers always positive?
- Can same element be used twice?
```

### Step 4: Identify Constraints

**Types of Constraints:**
- **Size Constraints**: Array size, string length
- **Value Constraints**: Number ranges, negative allowed?
- **Time Constraints**: Performance requirements
- **Space Constraints**: Memory limitations
- **Operation Constraints**: Can modify input?

**Example Analysis:**
```
Input: Array of integers
Size: 1 ≤ n ≤ 10⁵
Values: -10⁴ ≤ arr[i] ≤ 10⁴
Time: Must be O(n) or better
Space: O(1) preferred
Can modify: Yes
```

### Step 5: Work Through Examples

**Use Provided Examples:**
- Trace through manually
- Verify understanding
- Note patterns
- Check edge cases

**Create Your Own Examples:**
- Simple cases (1-2 elements)
- Edge cases (empty, single, duplicates)
- Typical cases (normal input)
- Complex cases (large input)

**Example Walkthrough:**
```
Problem: Find maximum subarray sum

Example 1: [1, -3, 2, 1, -1]
- Try subarrays manually
- Note: Subarray [2, 1] sums to 3
- This is maximum

Example 2: [-2, -1, -3]
- All negative
- Maximum is single largest: -1
- Or empty subarray: 0?

Example 3: [5, 4, -1, 7, 8]
- All positive segment
- Maximum: entire array = 23
```

### Step 6: Identify Edge Cases

**Common Edge Cases:**
- Empty input
- Single element
- Two elements
- All same values
- Maximum size input
- Negative numbers
- Zero values
- Null/None values
- Sorted (ascending/descending)
- Reverse sorted
- Duplicates

**Edge Case Checklist:**
- [ ] Empty/null input
- [ ] Single element
- [ ] Two elements
- [ ] All same values
- [ ] Extremes (min/max values)
- [ ] Already sorted
- [ ] No valid solution

### Step 7: Identify Patterns and Similarities

**Look for Familiar Patterns:**
- Two pointers (sorted arrays)
- Sliding window (subarray problems)
- Hash map (frequency, lookups)
- Stack (matching, parsing)
- BFS/DFS (traversal)
- DP (overlapping subproblems)
- Binary search (sorted data)

**Example:**
```
Problem: Longest substring without repeating characters

Pattern Recognition:
- Substring → Sliding window
- No repeating → Hash map for tracking
- Longest → Optimization problem
```

### Step 8: Determine Complexity Requirements

**Based on Constraints:**
- Small n (< 100): O(n²) acceptable
- Medium n (100-10,000): O(n log n) preferred
- Large n (> 10,000): O(n) or O(n log n) required

**Example:**
```
n = 10⁵ elements
O(n²) = 10¹⁰ operations (too slow)
O(n log n) = 10⁵ × 17 ≈ 1.7×10⁶ (acceptable)
O(n) = 10⁵ (ideal)
```

## 🔍 Problem Analysis Checklist

### Before Solving

- [ ] Problem fully understood
- [ ] Requirements clarified
- [ ] Constraints identified
- [ ] Examples worked through
- [ ] Edge cases identified
- [ ] Problem type recognized
- [ ] Similar problems recalled
- [ ] Complexity requirements determined

## 📊 Problem Analysis Templates

### Template 1: General Problem

```
Problem: [Name]

Understanding:
- What: [What is asked]
- Input: [Input format]
- Output: [Expected output]
- Constraints: [Limitations]

Examples:
1. Input: [Example 1]
   Output: [Expected 1]
   
2. Input: [Example 2]
   Output: [Expected 2]

Edge Cases:
- [ ] Empty input
- [ ] Single element
- [ ] [Other edge cases]

Pattern Recognition:
- Similar to: [Known problem]
- Technique: [Pattern/technique]

Complexity Requirements:
- Time: Must be O(?)
- Space: Can use O(?)
```

### Template 2: Algorithm Problem

```
Algorithm Problem Analysis:

Problem Statement:
[Full problem statement]

Input Constraints:
- Size: [Range]
- Values: [Range]
- Format: [Structure]

Output Requirements:
- Format: [Structure]
- Edge cases: [What to return]

Approach Consideration:
1. Brute Force: [O(?) time, O(?) space]
2. Optimized: [O(?) time, O(?) space]

Patterns Identified:
- [Pattern 1]
- [Pattern 2]

Edge Cases:
- [Case 1]
- [Case 2]
```

## 💡 Analysis Techniques

### 1. Restate the Problem

**In Your Own Words:**
- Explain problem to someone else
- Write it down simply
- Break into smaller parts

**Example:**
```
Original: "Given an array, find the maximum sum of a contiguous subarray"

Restated: "Find the subarray (consecutive elements) that has the largest sum"
```

### 2. Visualize the Problem

**For Arrays:**
```
[1, -3, 2, 1, -1]
 ↑
 Start at index 0, try all subarrays starting here
```

**For Trees:**
```
Draw tree structure
Mark nodes to process
Show traversal path
```

**For Graphs:**
```
Draw nodes and edges
Show relationships
Mark start/end
```

### 3. Simplify the Problem

**Techniques:**
- Consider smaller version first
- Remove constraints temporarily
- Solve special case first
- Build up to full solution

**Example:**
```
Full: "Find longest palindromic substring"

Simplified:
1. Check if string is palindrome
2. Find all substrings
3. Find longest palindrome
4. Optimize
```

### 4. Look for Invariants

**What Stays Constant?**
- Properties that don't change
- Relationships that hold
- Conditions that remain true

**Example:**
```
Problem: Rotate array

Invariant: All elements maintain relative order
Just shifted by k positions
```

### 5. Identify Subproblems

**Break Into Smaller Parts:**
- Can problem be divided?
- Overlapping subproblems?
- Independent parts?

**Example:**
```
Problem: Merge k sorted lists

Subproblems:
1. Merge two sorted lists
2. Repeat for all pairs
3. Optimize (divide and conquer)
```

## 🎯 Common Analysis Patterns

### Pattern 1: Optimization Problem

**Identify:**
- Objective (maximize/minimize)
- Constraints
- Decision variables
- Feasible solutions

### Pattern 2: Counting Problem

**Identify:**
- What to count
- Conditions for counting
- Overcounting possibilities
- Exclusion principle

### Pattern 3: Existence Problem

**Identify:**
- What must exist
- Necessary conditions
- Sufficient conditions
- Proof strategy

### Pattern 4: Construction Problem

**Identify:**
- What to construct
- Required properties
- Construction method
- Verification

## 📝 Analysis Documentation

### Document Your Analysis

**Why Document:**
- Clarify thinking
- Reference later
- Show interviewers your process
- Avoid re-analysis

**What to Document:**
- Problem restatement
- Key observations
- Edge cases
- Approaches considered
- Complexity analysis

## 🔗 Related Resources

- [Approach Selection](./../02-Approach-Selection/THEORY.md)
- [Complexity Evaluation](./../03-Complexity-Evaluation/THEORY.md)
- [Test Case Design](./../04-Test-Case-Design/THEORY.md)

---

**Thorough problem analysis is the foundation of effective problem-solving!**
