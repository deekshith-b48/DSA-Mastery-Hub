"""
Comprehensive Array Operations
Demonstrates all common array patterns and techniques
"""

from typing import List, Tuple


# ==================== BASIC OPERATIONS ====================

def reverse(arr: List[int]) -> None:
    """
    Reverse array in-place
    Time: O(n), Space: O(1)
    """
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1


def find_max(arr: List[int]) -> int:
    """
    Find maximum element
    Time: O(n), Space: O(1)
    """
    if not arr:
        return float('-inf')
    max_val = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
    return max_val


def find_second_largest(arr: List[int]) -> int:
    """
    Find second largest element
    Time: O(n), Space: O(1)
    """
    if len(arr) < 2:
        return -1
    
    largest = float('-inf')
    second_largest = float('-inf')
    
    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    
    return int(second_largest) if second_largest != float('-inf') else -1


# ==================== TWO POINTERS ====================

def two_sum(arr: List[int], target: int) -> Tuple[int, int]:
    """
    Two Sum in sorted array
    Time: O(n), Space: O(1)
    """
    left, right = 0, len(arr) - 1
    while left < right:
        sum_val = arr[left] + arr[right]
        if sum_val == target:
            return (left, right)
        elif sum_val < target:
            left += 1
        else:
            right -= 1
    return (-1, -1)


def remove_duplicates(nums: List[int]) -> int:
    """
    Remove duplicates in-place (sorted array)
    Time: O(n), Space: O(1)
    """
    if not nums:
        return 0
    
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


def move_zeros(nums: List[int]) -> None:
    """
    Move zeros to end
    Time: O(n), Space: O(1)
    """
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write] = nums[read]
            write += 1
    
    while write < len(nums):
        nums[write] = 0
        write += 1


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    Three Sum - Find all unique triplets that sum to zero
    Time: O(n²), Space: O(1)
    """
    result = []
    nums.sort()
    
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # Skip duplicates
        
        left, right = i + 1, len(nums) - 1
        while left < right:
            sum_val = nums[i] + nums[left] + nums[right]
            if sum_val == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif sum_val < 0:
                left += 1
            else:
                right -= 1
    
    return result


# ==================== SLIDING WINDOW ====================

def max_sum_subarray(arr: List[int], k: int) -> int:
    """
    Maximum sum of subarray of size k
    Time: O(n), Space: O(1)
    """
    if k > len(arr):
        return -1
    
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum


def longest_subarray(arr: List[int], target: int) -> int:
    """
    Longest subarray with sum <= target
    Time: O(n), Space: O(1)
    """
    left = 0
    max_len = 0
    current_sum = 0
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        while current_sum > target:
            current_sum -= arr[left]
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """
    Maximum in sliding window of size k
    Time: O(n), Space: O(k)
    """
    if not nums or k == 0:
        return []
    
    result = []
    deque = []  # Store indices
    
    for i in range(len(nums)):
        # Remove indices outside window
        while deque and deque[0] < i - k + 1:
            deque.pop(0)
        
        # Remove indices with smaller values
        while deque and nums[deque[-1]] < nums[i]:
            deque.pop()
        
        deque.append(i)
        
        if i >= k - 1:
            result.append(nums[deque[0]])
    
    return result


# ==================== PREFIX SUMS ====================

def prefix_sum(arr: List[int]) -> List[int]:
    """
    Build prefix sum array
    Time: O(n), Space: O(n)
    """
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix


def range_sum(prefix: List[int], left: int, right: int) -> int:
    """
    Range sum query using prefix sum
    Time: O(1) per query, Space: O(n)
    """
    return prefix[right + 1] - prefix[left]


# ==================== ROTATION & REARRANGEMENT ====================

def rotate(nums: List[int], k: int) -> None:
    """
    Rotate array right by k positions
    Time: O(n), Space: O(1)
    """
    k %= len(nums)
    reverse_slice(nums, 0, len(nums) - 1)
    reverse_slice(nums, 0, k - 1)
    reverse_slice(nums, k, len(nums) - 1)


def reverse_slice(arr: List[int], start: int, end: int) -> None:
    """Helper function to reverse slice"""
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1


def product_except_self(nums: List[int]) -> List[int]:
    """
    Product of array except self
    Time: O(n), Space: O(1) excluding output array
    """
    n = len(nums)
    result = [1] * n
    
    # Left products
    for i in range(1, n):
        result[i] = result[i - 1] * nums[i - 1]
    
    # Right products
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    
    return result


# ==================== SEARCHING ====================

def binary_search(arr: List[int], target: int) -> int:
    """
    Binary search in sorted array
    Time: O(log n), Space: O(1)
    """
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


def find_peak_element(nums: List[int]) -> int:
    """
    Find peak element
    Time: O(log n), Space: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > nums[mid + 1]:
            right = mid
        else:
            left = mid + 1
    
    return left


# ==================== TESTING ====================

if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print(f"Original: {arr}")
    reverse(arr)
    print(f"Reversed: {arr}")
    
    sorted_arr = [1, 2, 2, 3, 4, 4, 5]
    print(f"After removing duplicates: {remove_duplicates(sorted_arr)}")
    
    two_sum_arr = [2, 7, 11, 15]
    print(f"Two Sum [9]: {two_sum(two_sum_arr, 9)}")
    
    sliding_window = [1, 3, -1, -3, 5, 3, 6, 7]
    print(f"Max sliding window (k=3): {max_sliding_window(sliding_window, 3)}")

