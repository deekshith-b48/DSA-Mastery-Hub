"""
Time & Space Complexity Examples
Demonstrates various complexity classes with practical examples
"""


# ==================== TIME COMPLEXITY EXAMPLES ====================

def get_first_element(arr):
    """
    O(1) - Constant Time
    Time: O(1), Space: O(1)
    """
    if not arr:
        return -1
    return arr[0]  # Single operation regardless of array size


def find_max(arr):
    """
    O(n) - Linear Time
    Time: O(n), Space: O(1)
    """
    if not arr:
        return float('-inf')
    
    max_val = arr[0]
    for i in range(1, len(arr)):  # Iterates n-1 times ≈ O(n)
        if arr[i] > max_val:
            max_val = arr[i]
    return max_val


def print_all_pairs(arr):
    """
    O(n²) - Quadratic Time
    Time: O(n²), Space: O(1)
    """
    for i in range(len(arr)):          # Outer loop: n iterations
        for j in range(i + 1, len(arr)):  # Inner loop: n-i iterations
            print(f"{arr[i]}, {arr[j]}")
            # Total: n(n-1)/2 ≈ O(n²)


def binary_search(arr, target):
    """
    O(log n) - Logarithmic Time
    Time: O(log n), Space: O(1)
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Prevents overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Search right half
        else:
            right = mid - 1  # Search left half
        # Each iteration eliminates half of remaining elements
        # Total iterations: log₂(n)
    
    return -1


def merge_sort(arr):
    """
    O(n log n) - Linearithmic Time
    Time: O(n log n), Space: O(n)
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])      # T(n/2)
    right = merge_sort(arr[mid:])     # T(n/2)
    return merge(left, right)          # O(n)
    # Recurrence: T(n) = 2T(n/2) + O(n) = O(n log n)


def merge(left, right):
    """Helper function for merge sort"""
    result = []
    i, j = 0, 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def fibonacci_recursive(n):
    """
    O(2ⁿ) - Exponential Time
    Time: O(2ⁿ), Space: O(n) - recursion stack
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
    # Each call makes 2 more calls, leading to exponential growth


def fibonacci_dp(n):
    """
    O(n) - Linear Time (Optimized Fibonacci)
    Time: O(n), Space: O(n)
    """
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def fibonacci_optimized(n):
    """
    O(1) - Constant Space (Space-Optimized Fibonacci)
    Time: O(n), Space: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1


# ==================== SPACE COMPLEXITY EXAMPLES ====================

def sum_array(arr):
    """
    O(1) - Constant Space
    Time: O(n), Space: O(1)
    """
    total = 0  # Only one variable, regardless of input size
    for num in arr:
        total += num
    return total


def copy_array(arr):
    """
    O(n) - Linear Space
    Time: O(n), Space: O(n)
    """
    return arr[:]  # New list of size n


def factorial(n):
    """
    O(n) - Recursive Space (Call Stack)
    Time: O(n), Space: O(n)
    """
    if n <= 1:
        return 1
    return n * factorial(n - 1)  # n recursive calls = n stack frames


def binary_search_recursive(arr, target, left, right):
    """
    O(log n) - Logarithmic Space (Recursive Binary Search)
    Time: O(log n), Space: O(log n)
    """
    if left > right:
        return -1
    
    mid = left + (right - left) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
    # Depth of recursion: log₂(n)


# ==================== MULTI-INPUT COMPLEXITY ====================

def process_two_arrays(arr1, arr2):
    """
    O(a + b) - Different Inputs
    Time: O(a + b), Space: O(1)
    """
    for num in arr1:  # O(a)
        print(num)
    for num in arr2:  # O(b)
        print(num)


def find_common_pairs(arr1, arr2):
    """
    O(a * b) - Nested Different Inputs
    Time: O(a * b), Space: O(1)
    """
    for num1 in arr1:        # O(a)
        for num2 in arr2:    # O(b)
            if num1 == num2:
                print(num1)


# ==================== TESTING ====================

if __name__ == "__main__":
    arr = [1, 3, 5, 7, 9, 11, 13, 15]
    
    print(f"Binary Search (O(log n)): {binary_search(arr, 7)}")
    print(f"Find Max (O(n)): {find_max(arr)}")
    print(f"Fibonacci DP (O(n)): {fibonacci_dp(10)}")
    print(f"Fibonacci Optimized (O(1) space): {fibonacci_optimized(10)}")

