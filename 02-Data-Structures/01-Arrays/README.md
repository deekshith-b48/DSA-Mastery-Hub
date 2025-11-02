# Arrays & Dynamic Arrays

Arrays are the most fundamental data structure. Master arrays to build a strong foundation.

## 📚 Table of Contents
1. [Array Basics](#array-basics)
2. [Dynamic Arrays](#dynamic-arrays)
3. [Common Patterns](#common-patterns)
4. [Two Pointers](#two-pointers)
5. [Sliding Window](#sliding-window)
6. [Prefix Sums](#prefix-sums)
7. [Interview Problems](#interview-problems)

## 🎯 Array Basics

### Characteristics
- **Contiguous memory**: Elements stored sequentially
- **Indexed access**: O(1) random access
- **Fixed size**: Traditional arrays (Java: arrays)
- **Dynamic size**: Dynamic arrays (Java: ArrayList, Python: list)

### Operations Complexity

| Operation | Array | Dynamic Array |
|-----------|-------|---------------|
| Access | O(1) | O(1) |
| Search | O(n) | O(n) |
| Insert | O(n) | O(1) amortized |
| Delete | O(n) | O(n) |
| Append | N/A | O(1) amortized |

## 📦 Dynamic Arrays

### How They Work
1. Start with initial capacity (e.g., 10)
2. When full, double capacity
3. Copy elements to new larger array
4. Amortized cost: O(1) per append

### Implementation Highlights

**Java ArrayList**
- Automatically resizes
- Initial capacity: 10
- Growth factor: ~1.5x

**Python List**
- Automatically resizes
- Growth factor: ~1.125x
- Very efficient

## 🔄 Common Patterns

### 1. Iteration
```java
// Forward iteration
for (int i = 0; i < arr.length; i++) {
    System.out.println(arr[i]);
}

// Enhanced for loop
for (int num : arr) {
    System.out.println(num);
}
```

### 2. Reverse Array
```java
void reverse(int[] arr) {
    int left = 0, right = arr.length - 1;
    while (left < right) {
        int temp = arr[left];
        arr[left] = arr[right];
        arr[right] = temp;
        left++;
        right--;
    }
}
```

### 3. Find Maximum/Minimum
```java
int findMax(int[] arr) {
    int max = arr[0];
    for (int i = 1; i < arr.length; i++) {
        if (arr[i] > max) max = arr[i];
    }
    return max;
}
```

## 👆 Two Pointers Technique

Useful for sorted arrays, palindromes, and pair problems.

### Pattern 1: Opposite Ends
```java
// Find two sum in sorted array
int[] twoSum(int[] arr, int target) {
    int left = 0, right = arr.length - 1;
    while (left < right) {
        int sum = arr[left] + arr[right];
        if (sum == target) {
            return new int[]{left, right};
        } else if (sum < target) {
            left++;
        } else {
            right--;
        }
    }
    return new int[]{-1, -1};
}
```

### Pattern 2: Fast & Slow
```java
// Remove duplicates in-place (sorted array)
int removeDuplicates(int[] nums) {
    if (nums.length == 0) return 0;
    
    int slow = 0;
    for (int fast = 1; fast < nums.length; fast++) {
        if (nums[fast] != nums[slow]) {
            slow++;
            nums[slow] = nums[fast];
        }
    }
    return slow + 1;
}
```

### Pattern 3: Same Direction
```java
// Move zeros to end
void moveZeros(int[] nums) {
    int write = 0;
    for (int read = 0; read < nums.length; read++) {
        if (nums[read] != 0) {
            nums[write++] = nums[read];
        }
    }
    while (write < nums.length) {
        nums[write++] = 0;
    }
}
```

## 🪟 Sliding Window

Efficient for subarray/substring problems.

### Fixed Window Size
```java
// Maximum sum of subarray of size k
int maxSumSubarray(int[] arr, int k) {
    int maxSum = 0;
    int windowSum = 0;
    
    // Calculate sum of first window
    for (int i = 0; i < k; i++) {
        windowSum += arr[i];
    }
    maxSum = windowSum;
    
    // Slide window
    for (int i = k; i < arr.length; i++) {
        windowSum = windowSum - arr[i - k] + arr[i];
        maxSum = Math.max(maxSum, windowSum);
    }
    
    return maxSum;
}
```

### Variable Window Size
```java
// Longest subarray with sum <= target
int longestSubarray(int[] arr, int target) {
    int left = 0;
    int maxLen = 0;
    int sum = 0;
    
    for (int right = 0; right < arr.length; right++) {
        sum += arr[right];
        
        while (sum > target) {
            sum -= arr[left];
            left++;
        }
        
        maxLen = Math.max(maxLen, right - left + 1);
    }
    
    return maxLen;
}
```

## 📊 Prefix Sums

Precompute sums for range queries.

```java
int[] prefixSum(int[] arr) {
    int[] prefix = new int[arr.length + 1];
    for (int i = 0; i < arr.length; i++) {
        prefix[i + 1] = prefix[i] + arr[i];
    }
    return prefix;
}

// Range sum query: O(1) after preprocessing
int rangeSum(int[] prefix, int left, int right) {
    return prefix[right + 1] - prefix[left];
}
```

## 🎯 Interview Problems

### Easy
1. Two Sum
2. Best Time to Buy/Sell Stock
3. Contains Duplicate
4. Maximum Subarray
5. Rotate Array

### Medium
1. 3Sum
2. Container With Most Water
3. Product of Array Except Self
4. Longest Consecutive Sequence
5. Merge Intervals

### Hard
1. Trapping Rain Water
2. Median of Two Sorted Arrays
3. First Missing Positive
4. Merge K Sorted Lists (heap approach)

## 💡 Key Tips

1. **Use two pointers** for sorted arrays
2. **Sliding window** for subarray problems
3. **Prefix sums** for range queries
4. **In-place operations** save space
5. **Handle edge cases**: empty array, single element

---

**Next Topic**: [Strings](../02-Strings/README.md)

