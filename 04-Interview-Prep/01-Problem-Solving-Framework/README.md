# Problem-Solving Framework 🎯

A systematic approach to solving technical interview problems effectively.

## 📋 Framework Steps

### 1. Understand the Problem (5 minutes)

**Ask Clarifying Questions:**
- What are the input/output formats?
- What are the constraints?
- Are there any edge cases?
- Can I modify the input?
- What should I return for edge cases?

**Example Questions:**
- "Can the array be empty?"
- "Are all numbers positive?"
- "Should I handle null inputs?"
- "Is the array sorted?"
- "Can there be duplicates?"

**Confirm Understanding:**
- Restate the problem in your own words
- Give a concrete example
- Verify your understanding is correct

### 2. Identify Approach (10 minutes)

**Think Through Options:**

1. **Brute Force First**
   - What's the naive solution?
   - Time/Space complexity?
   - When would it work?

2. **Optimization Opportunities**
   - Can we use a data structure?
   - Can we apply a known pattern?
   - Can we reduce complexity?

3. **Pattern Recognition**
   - Two pointers?
   - Sliding window?
   - Hash map?
   - Dynamic programming?
   - Greedy?
   - Divide and conquer?

**Discuss Approach:**
- Explain your thinking
- Discuss trade-offs
- Get interviewer approval

### 3. Design Algorithm (5 minutes)

**Pseudocode:**
```
1. Initialize variables
2. Loop through input
3. Process each element
4. Update state
5. Return result
```

**Edge Cases:**
- Empty input
- Single element
- All same elements
- Maximum size input
- Negative numbers (if applicable)

### 4. Implement Solution (15-20 minutes)

**Coding Best Practices:**
- Clean, readable code
- Meaningful variable names
- Helper functions for clarity
- Comments for complex logic
- Handle edge cases first

**Code Structure:**
```java
public int solve(int[] nums) {
    // Edge case handling
    if (nums == null || nums.length == 0) {
        return 0;
    }
    
    // Initialization
    int result = 0;
    
    // Main logic
    for (int num : nums) {
        // Process element
    }
    
    // Return result
    return result;
}
```

### 5. Test & Verify (5 minutes)

**Test Cases:**
1. **Example from problem**
2. **Edge cases**
   - Empty input
   - Single element
   - Two elements
   - Maximum size
3. **Corner cases**
   - All same values
   - Sorted input
   - Reverse sorted

**Trace Through:**
- Walk through with example
- Check each step
- Verify output
- Check boundary conditions

### 6. Optimize (if time permits)

**Optimization Questions:**
- Can we reduce time complexity?
- Can we reduce space complexity?
- Can we simplify the code?
- Are there edge cases we missed?

## 🔍 Problem Pattern Recognition

### Array Problems

**Two Pointers:**
- Sorted array
- Palindromes
- Pair/triplet problems

**Sliding Window:**
- Subarray problems
- Substring problems
- Fixed/variable window

**Hash Map:**
- Frequency counting
- Pair problems
- Lookups

### Tree Problems

**DFS (Depth-First Search):**
- Preorder, inorder, postorder
- Path problems
- Validation

**BFS (Breadth-First Search):**
- Level order
- Shortest path
- Level-by-level

### Graph Problems

**DFS:**
- Connected components
- Cycle detection
- Path finding

**BFS:**
- Shortest path
- Level order
- Unweighted graphs

### Dynamic Programming

**Recognize When:**
- Overlapping subproblems
- Optimal substructure
- Can break into subproblems

**Approach:**
- Define state
- Define transition
- Base cases
- Build bottom-up or top-down

## 💡 Communication Tips

### While Solving

**Say Out Loud:**
- "Let me think about this..."
- "I'm considering approach X..."
- "This has O(n²) complexity..."
- "Let me trace through an example..."
- "I think there's a better way..."

### When Stuck

**Do:**
- Explain what you've tried
- Ask for a hint
- Think about similar problems
- Start with brute force

**Don't:**
- Stay silent
- Give up immediately
- Jump to solutions

### Getting Hints

**Good Responses:**
- "That's helpful, let me reconsider..."
- "So I should think about it as..."
- "Ah, I see. Using that, I can..."

## 📊 Complexity Analysis

### Always State

1. **Time Complexity:** O(?)
2. **Space Complexity:** O(?)
3. **Justification:** Why?

### Common Complexities

- O(1): Constant
- O(log n): Logarithmic
- O(n): Linear
- O(n log n): Linearithmic
- O(n²): Quadratic
- O(2ⁿ): Exponential

## ✅ Checklist

Before declaring done:

- [ ] Code compiles
- [ ] Edge cases handled
- [ ] Complexity analyzed
- [ ] Tested with examples
- [ ] Code is clean
- [ ] Logic is correct
- [ ] Ready for follow-ups

## 🎯 Example Walkthrough

**Problem:** Find two numbers that add up to target

### Step 1: Understand
- Input: array of integers, target sum
- Output: indices of two numbers
- Edge: No solution? Return empty/null

### Step 2: Approach
- **Brute Force:** O(n²) - check all pairs
- **Optimized:** O(n) - use hash map to store seen numbers

### Step 3: Algorithm
```
1. Create hash map
2. For each number:
   - Calculate complement (target - num)
   - If complement in map: return indices
   - Else: add current number to map
3. Return null if no solution
```

### Step 4: Implement
[See code implementation]

### Step 5: Test
- [2,7,11,15], target=9 → [0,1] ✓
- [3,3], target=6 → [0,1] ✓
- [1,2], target=4 → null ✓

### Step 6: Optimize
- Already optimal: O(n) time, O(n) space

---

**Practice this framework on every problem!**

