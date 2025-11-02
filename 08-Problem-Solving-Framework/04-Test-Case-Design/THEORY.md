# Test Case Design - Comprehensive Testing Strategy

## Overview
Complete guide to designing effective test cases for algorithms and data structures. Learn to create comprehensive test suites that catch bugs and verify correctness.

## 🎯 Why Test Cases Matter

### Benefits
- **Verify Correctness**: Ensure solution works
- **Catch Edge Cases**: Find boundary issues
- **Debug Faster**: Identify problems early
- **Build Confidence**: Verify before submission
- **Interview Success**: Show thorough thinking

## 📋 Types of Test Cases

### 1. Basic/Standard Test Cases

**Purpose:**
- Verify basic functionality
- Test typical scenarios
- Confirm understanding

**Examples:**
```
Problem: Two Sum
Input: [2, 7, 11, 15], target = 9
Expected: [0, 1]
Reason: Standard case with valid solution
```

### 2. Edge Cases

**Empty Input:**
```
Input: []
Expected: null or []
Reason: No elements to process
```

**Single Element:**
```
Input: [5]
Expected: null or []
Reason: Need two elements for pair
```

**Two Elements:**
```
Input: [2, 7], target = 9
Expected: [0, 1]
Reason: Minimal valid input
```

**Maximum Size:**
```
Input: [1, 2, ..., 10000]
Expected: Valid result
Reason: Test performance with large input
```

### 3. Boundary Cases

**Minimum Values:**
```
Input: [-10^9, -10^9], target = -2*10^9
Expected: [0, 1]
Reason: Test with minimum integer values
```

**Maximum Values:**
```
Input: [10^9, 10^9], target = 2*10^9
Expected: [0, 1]
Reason: Test with maximum integer values
```

**Zero Values:**
```
Input: [0, 0], target = 0
Expected: [0, 1]
Reason: Zero is valid
```

**Negative Numbers:**
```
Input: [-1, -2, -3], target = -5
Expected: [1, 2]
Reason: Negative numbers allowed
```

### 4. Special Cases

**All Same Values:**
```
Input: [5, 5, 5, 5], target = 10
Expected: [0, 1] or [0, 2] or [0, 3]
Reason: Multiple valid pairs
```

**Duplicate Values:**
```
Input: [3, 3], target = 6
Expected: [0, 1]
Reason: Same element used twice (if allowed)
```

**Sorted Input:**
```
Input: [1, 2, 3, 4, 5], target = 9
Expected: [3, 4]
Reason: Already sorted
```

**Reverse Sorted:**
```
Input: [5, 4, 3, 2, 1], target = 9
Expected: [0, 1]
Reason: Reverse order
```

**No Solution:**
```
Input: [1, 2, 3], target = 100
Expected: null or []
Reason: No pair sums to target
```

### 5. Stress Test Cases

**Large Input:**
```
Input: Array of size 10^5
Expected: Correct result within time limit
Reason: Test performance
```

**All Possible Pairs:**
```
Input: [1, 2, 3, ..., n], target = varies
Expected: All valid pairs
Reason: Test all combinations
```

### 6. Invalid Input Cases

**Null/None:**
```
Input: null
Expected: Handle gracefully (error or null)
Reason: Null input possible
```

**Invalid Types:**
```
Input: "not an array"
Expected: Error handling
Reason: Type validation
```

## 📊 Test Case Categories by Problem Type

### Array Problems

**Standard Cases:**
- [ ] Normal array
- [ ] Sorted array
- [ ] Reverse sorted
- [ ] Random order

**Edge Cases:**
- [ ] Empty array
- [ ] Single element
- [ ] Two elements
- [ ] All same values
- [ ] All negative
- [ ] All positive
- [ ] Mixed positive/negative
- [ ] Contains zeros

**Boundary Cases:**
- [ ] Maximum size
- [ ] Minimum values
- [ ] Maximum values
- [ ] Large numbers

### String Problems

**Standard Cases:**
- [ ] Normal string
- [ ] Mixed case
- [ ] Numbers in string
- [ ] Special characters

**Edge Cases:**
- [ ] Empty string
- [ ] Single character
- [ ] Two characters
- [ ] All same characters
- [ ] Very long string
- [ ] Unicode characters

**Special Cases:**
- [ ] Palindrome
- [ ] All spaces
- [ ] Leading/trailing spaces
- [ ] Multiple spaces

### Tree Problems

**Standard Cases:**
- [ ] Balanced tree
- [ ] Complete tree
- [ ] Full tree

**Edge Cases:**
- [ ] Empty tree (null)
- [ ] Single node
- [ ] Two nodes
- [ ] Skewed left
- [ ] Skewed right
- [ ] Linear tree (linked list)

**Special Cases:**
- [ ] All same values
- [ ] Large tree
- [ ] Deep tree
- [ ] Wide tree

### Graph Problems

**Standard Cases:**
- [ ] Connected graph
- [ ] Disconnected graph
- [ ] Dense graph
- [ ] Sparse graph

**Edge Cases:**
- [ ] Single node
- [ ] Two nodes
- [ ] No edges
- [ ] Complete graph
- [ ] Tree structure

**Special Cases:**
- [ ] Cycle present
- [ ] No cycle
- [ ] Self-loops
- [ ] Multiple edges

## 🔍 Test Case Design Process

### Step 1: Understand Requirements

**Identify:**
- Input constraints
- Output requirements
- Edge cases from constraints
- Invalid inputs

**Example:**
```
Problem: Find maximum subarray sum

Constraints:
- Array size: 1 ≤ n ≤ 10^5
- Values: -10^4 ≤ arr[i] ≤ 10^4

Edge Cases:
- n = 1 (minimum size)
- n = 10^5 (maximum size)
- All negative values
- All positive values
- Single negative value
```

### Step 2: Identify Categories

**List Categories:**
- Standard cases
- Edge cases
- Boundary cases
- Special cases
- Invalid cases

### Step 3: Design Test Cases

**For Each Category:**
- Create specific examples
- Define expected output
- Note why it's important

### Step 4: Verify Coverage

**Check:**
- All constraints tested
- All edge cases covered
- Boundary values tested
- Invalid inputs handled

## 📝 Test Case Template

```
Test Case #X: [Name/Description]

Category: [Standard/Edge/Boundary/Special/Invalid]

Input:
- Parameter 1: [Value]
- Parameter 2: [Value]
- ...

Expected Output: [Expected result]

Actual Output: [Result when tested]

Status: [Pass/Fail]

Notes: [Why this test case matters]
```

## 💡 Test Case Design Principles

### 1. Equivalence Partitioning

**Divide input into equivalent groups:**
- Same behavior expected
- Test one from each group
- Reduces number of tests

**Example:**
```
For array size:
- Small: 1-10 elements
- Medium: 11-100 elements
- Large: 101-1000 elements

Test one from each partition
```

### 2. Boundary Value Analysis

**Test boundaries:**
- Minimum value
- Just above minimum
- Maximum value
- Just below maximum

**Example:**
```
For constraint: 1 ≤ n ≤ 100
Test: n = 1, n = 2, n = 99, n = 100
```

### 3. Combinatorial Testing

**Test combinations:**
- Different input types
- Various value ranges
- Multiple conditions

**Example:**
```
Array + Target combinations:
- Small array + small target
- Large array + large target
- Negative values + positive target
```

### 4. Path Coverage

**Test different code paths:**
- Each branch executed
- All conditions tested
- Different algorithm paths

## 🎯 Common Test Patterns

### Pattern 1: Empty/Null

```python
# Empty input
test_case([], expected=None)

# Null input
test_case(None, expected=None)
```

### Pattern 2: Single Element

```python
# Minimum valid input
test_case([5], expected=?)
```

### Pattern 3: Two Elements

```python
# Minimal pair
test_case([1, 2], target=3, expected=[0, 1])
```

### Pattern 4: All Same

```python
# All values identical
test_case([5, 5, 5], expected=?)
```

### Pattern 5: Extremes

```python
# Minimum values
test_case([-10**9, -10**9], expected=?)

# Maximum values
test_case([10**9, 10**9], expected=?)
```

### Pattern 6: No Solution

```python
# Impossible case
test_case([1, 2, 3], target=100, expected=None)
```

## 📊 Test Case Checklist

### General Checklist
- [ ] Empty/null input
- [ ] Single element
- [ ] Two elements
- [ ] All same values
- [ ] Sorted input
- [ ] Reverse sorted
- [ ] Random order
- [ ] Maximum size
- [ ] Minimum values
- [ ] Maximum values
- [ ] Negative numbers
- [ ] Zero values
- [ ] No solution case
- [ ] Multiple solutions

### Array-Specific
- [ ] Empty array
- [ ] Single element
- [ ] All positive
- [ ] All negative
- [ ] Mixed signs
- [ ] Contains zeros

### String-Specific
- [ ] Empty string
- [ ] Single character
- [ ] All same characters
- [ ] Mixed case
- [ ] Special characters
- [ ] Unicode characters

### Tree-Specific
- [ ] Null tree
- [ ] Single node
- [ ] Balanced tree
- [ ] Skewed tree
- [ ] All same values

## 🧪 Testing Strategies

### Strategy 1: Manual Testing

**Process:**
1. Write test cases
2. Run code with test cases
3. Verify outputs
4. Debug if needed

**Pros:**
- Understand behavior
- Learn edge cases
- Good for learning

**Cons:**
- Time consuming
- Easy to miss cases

### Strategy 2: Automated Testing

**Process:**
1. Write test functions
2. Use testing framework
3. Run all tests
4. Get results

**Pros:**
- Fast execution
- Comprehensive coverage
- Easy to rerun

**Cons:**
- Initial setup
- Need test framework

### Strategy 3: Property-Based Testing

**Process:**
1. Define properties
2. Generate random inputs
3. Verify properties hold
4. Find counterexamples

**Pros:**
- Finds unexpected bugs
- Comprehensive
- Good for complex cases

## 🔗 Related Resources

- [Problem Analysis](./../01-Problem-Analysis/THEORY.md)
- [Solution Verification](./../05-Solution-Verification/THEORY.md)

---

**Comprehensive test cases catch bugs early and ensure correct solutions!**
