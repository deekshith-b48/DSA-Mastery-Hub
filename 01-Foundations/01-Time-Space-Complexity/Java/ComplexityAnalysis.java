/**
 * Time & Space Complexity Examples
 * Demonstrates various complexity classes with practical examples
 */
public class ComplexityAnalysis {
    
    // ==================== TIME COMPLEXITY EXAMPLES ====================
    
    /**
     * O(1) - Constant Time
     * Time: O(1), Space: O(1)
     */
    public static int getFirstElement(int[] arr) {
        if (arr.length == 0) return -1;
        return arr[0];  // Single operation regardless of array size
    }
    
    /**
     * O(n) - Linear Time
     * Time: O(n), Space: O(1)
     */
    public static int findMax(int[] arr) {
        if (arr.length == 0) return Integer.MIN_VALUE;
        
        int max = arr[0];
        for (int i = 1; i < arr.length; i++) {  // Iterates n-1 times ≈ O(n)
            if (arr[i] > max) {
                max = arr[i];
            }
        }
        return max;
    }
    
    /**
     * O(n²) - Quadratic Time
     * Time: O(n²), Space: O(1)
     */
    public static void printAllPairs(int[] arr) {
        for (int i = 0; i < arr.length; i++) {          // Outer loop: n iterations
            for (int j = i + 1; j < arr.length; j++) {  // Inner loop: n-i iterations
                System.out.println(arr[i] + ", " + arr[j]);
                // Total: n(n-1)/2 ≈ O(n²)
            }
        }
    }
    
    /**
     * O(log n) - Logarithmic Time
     * Time: O(log n), Space: O(1)
     */
    public static int binarySearch(int[] arr, int target) {
        int left = 0;
        int right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;  // Prevents overflow
            
            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;  // Search right half
            } else {
                right = mid - 1;  // Search left half
            }
            // Each iteration eliminates half of remaining elements
            // Total iterations: log₂(n)
        }
        
        return -1;
    }
    
    /**
     * O(n log n) - Linearithmic Time
     * Time: O(n log n), Space: O(n)
     */
    public static void mergeSort(int[] arr, int left, int right) {
        if (left < right) {
            int mid = left + (right - left) / 2;
            
            mergeSort(arr, left, mid);      // T(n/2)
            mergeSort(arr, mid + 1, right); // T(n/2)
            merge(arr, left, mid, right);   // O(n)
            // Recurrence: T(n) = 2T(n/2) + O(n) = O(n log n)
        }
    }
    
    private static void merge(int[] arr, int left, int mid, int right) {
        int[] temp = new int[right - left + 1];  // O(n) space
        int i = left, j = mid + 1, k = 0;
        
        while (i <= mid && j <= right) {
            if (arr[i] <= arr[j]) {
                temp[k++] = arr[i++];
            } else {
                temp[k++] = arr[j++];
            }
        }
        
        while (i <= mid) temp[k++] = arr[i++];
        while (j <= right) temp[k++] = arr[j++];
        
        System.arraycopy(temp, 0, arr, left, temp.length);
    }
    
    /**
     * O(2ⁿ) - Exponential Time
     * Time: O(2ⁿ), Space: O(n) - recursion stack
     */
    public static int fibonacciRecursive(int n) {
        if (n <= 1) return n;
        return fibonacciRecursive(n - 1) + fibonacciRecursive(n - 2);
        // Each call makes 2 more calls, leading to exponential growth
    }
    
    /**
     * O(n) - Linear Time (Optimized Fibonacci)
     * Time: O(n), Space: O(n)
     */
    public static int fibonacciDP(int n) {
        if (n <= 1) return n;
        
        int[] dp = new int[n + 1];
        dp[0] = 0;
        dp[1] = 1;
        
        for (int i = 2; i <= n; i++) {
            dp[i] = dp[i - 1] + dp[i - 2];
        }
        
        return dp[n];
    }
    
    /**
     * O(1) - Constant Space (Space-Optimized Fibonacci)
     * Time: O(n), Space: O(1)
     */
    public static int fibonacciOptimized(int n) {
        if (n <= 1) return n;
        
        int prev2 = 0;
        int prev1 = 1;
        
        for (int i = 2; i <= n; i++) {
            int current = prev1 + prev2;
            prev2 = prev1;
            prev1 = current;
        }
        
        return prev1;
    }
    
    // ==================== SPACE COMPLEXITY EXAMPLES ====================
    
    /**
     * O(1) - Constant Space
     * Time: O(n), Space: O(1)
     */
    public static int sumArray(int[] arr) {
        int sum = 0;  // Only one variable, regardless of input size
        for (int num : arr) {
            sum += num;
        }
        return sum;
    }
    
    /**
     * O(n) - Linear Space
     * Time: O(n), Space: O(n)
     */
    public static int[] copyArray(int[] arr) {
        int[] copy = new int[arr.length];  // New array of size n
        for (int i = 0; i < arr.length; i++) {
            copy[i] = arr[i];
        }
        return copy;
    }
    
    /**
     * O(n) - Recursive Space (Call Stack)
     * Time: O(n), Space: O(n)
     */
    public static int factorial(int n) {
        if (n <= 1) return 1;
        return n * factorial(n - 1);  // n recursive calls = n stack frames
    }
    
    /**
     * O(log n) - Logarithmic Space (Recursive Binary Search)
     * Time: O(log n), Space: O(log n)
     */
    public static int binarySearchRecursive(int[] arr, int target, int left, int right) {
        if (left > right) return -1;
        
        int mid = left + (right - left) / 2;
        
        if (arr[mid] == target) {
            return mid;
        } else if (arr[mid] < target) {
            return binarySearchRecursive(arr, target, mid + 1, right);
        } else {
            return binarySearchRecursive(arr, target, left, mid - 1);
        }
        // Depth of recursion: log₂(n)
    }
    
    // ==================== MULTI-INPUT COMPLEXITY ====================
    
    /**
     * O(a + b) - Different Inputs
     * Time: O(a + b), Space: O(1)
     */
    public static void processTwoArrays(int[] arr1, int[] arr2) {
        for (int num : arr1) {  // O(a)
            System.out.println(num);
        }
        for (int num : arr2) {  // O(b)
            System.out.println(num);
        }
    }
    
    /**
     * O(a * b) - Nested Different Inputs
     * Time: O(a * b), Space: O(1)
     */
    public static void findCommonPairs(int[] arr1, int[] arr2) {
        for (int num1 : arr1) {        // O(a)
            for (int num2 : arr2) {    // O(b)
                if (num1 == num2) {
                    System.out.println(num1);
                }
            }
        }
    }
    
    // ==================== TESTING ====================
    
    public static void main(String[] args) {
        int[] arr = {1, 3, 5, 7, 9, 11, 13, 15};
        
        System.out.println("Binary Search (O(log n)): " + binarySearch(arr, 7));
        System.out.println("Find Max (O(n)): " + findMax(arr));
        System.out.println("Fibonacci DP (O(n)): " + fibonacciDP(10));
        System.out.println("Fibonacci Optimized (O(1) space): " + fibonacciOptimized(10));
    }
}

