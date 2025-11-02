import java.util.*;

/**
 * Recursion & Backtracking Examples
 * Comprehensive implementations of recursive patterns and backtracking algorithms
 */
public class RecursionExamples {
    
    // ==================== BASIC RECURSION ====================
    
    /**
     * Factorial - Linear Recursion
     * Time: O(n), Space: O(n)
     */
    public static int factorial(int n) {
        if (n <= 1) return 1;  // Base case
        return n * factorial(n - 1);  // Recursive case
    }
    
    /**
     * Tail Recursive Factorial
     * Time: O(n), Space: O(1) with tail call optimization
     */
    public static int factorialTail(int n, int accumulator) {
        if (n <= 1) return accumulator;
        return factorialTail(n - 1, n * accumulator);
    }
    
    /**
     * Fibonacci - Binary Recursion (Inefficient)
     * Time: O(2^n), Space: O(n)
     */
    public static int fibonacci(int n) {
        if (n <= 1) return n;  // Base case
        return fibonacci(n - 1) + fibonacci(n - 2);  // Two recursive calls
    }
    
    /**
     * Fibonacci with Memoization
     * Time: O(n), Space: O(n)
     */
    public static int fibonacciMemo(int n, Map<Integer, Integer> memo) {
        if (n <= 1) return n;
        if (memo.containsKey(n)) return memo.get(n);
        
        int result = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
        memo.put(n, result);
        return result;
    }
    
    /**
     * Power Function - Optimized Recursion
     * Time: O(log n), Space: O(log n)
     */
    public static double power(double base, int exponent) {
        if (exponent == 0) return 1;
        if (exponent < 0) return 1 / power(base, -exponent);
        
        double half = power(base, exponent / 2);
        if (exponent % 2 == 0) {
            return half * half;
        } else {
            return half * half * base;
        }
    }
    
    // ==================== BACKTRACKING ====================
    
    /**
     * Generate All Permutations
     * Time: O(n! * n), Space: O(n)
     */
    public static List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrackPermute(nums, new ArrayList<>(), result);
        return result;
    }
    
    private static void backtrackPermute(int[] nums, List<Integer> current, 
                                        List<List<Integer>> result) {
        if (current.size() == nums.length) {
            result.add(new ArrayList<>(current));
            return;
        }
        
        for (int num : nums) {
            if (current.contains(num)) continue;  // Skip if already used
            
            current.add(num);           // Make move
            backtrackPermute(nums, current, result);
            current.remove(current.size() - 1);  // Backtrack
        }
    }
    
    /**
     * Generate All Subsets
     * Time: O(2^n * n), Space: O(n)
     */
    public static List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrackSubsets(nums, 0, new ArrayList<>(), result);
        return result;
    }
    
    private static void backtrackSubsets(int[] nums, int index, 
                                       List<Integer> current, 
                                       List<List<Integer>> result) {
        result.add(new ArrayList<>(current));  // Add current subset
        
        for (int i = index; i < nums.length; i++) {
            current.add(nums[i]);           // Include element
            backtrackSubsets(nums, i + 1, current, result);
            current.remove(current.size() - 1);  // Exclude element (backtrack)
        }
    }
    
    /**
     * Combination Sum - Find all unique combinations that sum to target
     * Time: O(2^n), Space: O(target)
     */
    public static List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> result = new ArrayList<>();
        Arrays.sort(candidates);
        backtrackCombinationSum(candidates, target, 0, new ArrayList<>(), result);
        return result;
    }
    
    private static void backtrackCombinationSum(int[] candidates, int remaining,
                                              int start, List<Integer> current,
                                              List<List<Integer>> result) {
        if (remaining == 0) {
            result.add(new ArrayList<>(current));
            return;
        }
        
        if (remaining < 0) return;  // Pruning: can't reach target
        
        for (int i = start; i < candidates.length; i++) {
            current.add(candidates[i]);
            backtrackCombinationSum(candidates, remaining - candidates[i], 
                                  i, current, result);  // Can reuse same element
            current.remove(current.size() - 1);  // Backtrack
        }
    }
    
    /**
     * N-Queens Problem - Place n queens on n×n board
     * Time: O(n!), Space: O(n)
     */
    public static List<List<String>> solveNQueens(int n) {
        List<List<String>> result = new ArrayList<>();
        int[] board = new int[n];  // board[i] = column of queen in row i
        solveNQueensHelper(board, 0, result);
        return result;
    }
    
    private static void solveNQueensHelper(int[] board, int row, 
                                         List<List<String>> result) {
        if (row == board.length) {
            result.add(constructBoard(board));
            return;
        }
        
        for (int col = 0; col < board.length; col++) {
            if (isValidQueen(board, row, col)) {
                board[row] = col;
                solveNQueensHelper(board, row + 1, result);
                // No explicit undo needed - will be overwritten
            }
        }
    }
    
    private static boolean isValidQueen(int[] board, int row, int col) {
        for (int i = 0; i < row; i++) {
            // Check same column
            if (board[i] == col) return false;
            // Check diagonals
            if (Math.abs(board[i] - col) == Math.abs(i - row)) return false;
        }
        return true;
    }
    
    private static List<String> constructBoard(int[] board) {
        List<String> result = new ArrayList<>();
        for (int col : board) {
            char[] row = new char[board.length];
            Arrays.fill(row, '.');
            row[col] = 'Q';
            result.add(new String(row));
        }
        return result;
    }
    
    /**
     * Sudoku Solver - Backtracking approach
     * Time: O(9^m) where m is number of empty cells, Space: O(1)
     */
    public static boolean solveSudoku(char[][] board) {
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                if (board[i][j] == '.') {
                    for (char c = '1'; c <= '9'; c++) {
                        if (isValidSudoku(board, i, j, c)) {
                            board[i][j] = c;  // Make move
                            if (solveSudoku(board)) return true;
                            board[i][j] = '.';  // Backtrack
                        }
                    }
                    return false;  // No valid number found
                }
            }
        }
        return true;  // All cells filled
    }
    
    private static boolean isValidSudoku(char[][] board, int row, int col, char c) {
        for (int i = 0; i < 9; i++) {
            // Check row
            if (board[row][i] == c) return false;
            // Check column
            if (board[i][col] == c) return false;
            // Check 3x3 box
            if (board[3 * (row / 3) + i / 3][3 * (col / 3) + i % 3] == c) {
                return false;
            }
        }
        return true;
    }
    
    // ==================== TOWER OF HANOI ====================
    
    /**
     * Tower of Hanoi
     * Time: O(2^n), Space: O(n)
     */
    public static void towerOfHanoi(int n, char from, char to, char aux) {
        if (n == 1) {
            System.out.println("Move disk 1 from " + from + " to " + to);
            return;
        }
        towerOfHanoi(n - 1, from, aux, to);
        System.out.println("Move disk " + n + " from " + from + " to " + to);
        towerOfHanoi(n - 1, aux, to, from);
    }
    
    // ==================== TESTING ====================
    
    public static void main(String[] args) {
        System.out.println("Factorial of 5: " + factorial(5));
        System.out.println("Fibonacci(10): " + fibonacciMemo(10, new HashMap<>()));
        System.out.println("2^10: " + power(2, 10));
        
        int[] nums = {1, 2, 3};
        System.out.println("Permutations of [1,2,3]: " + permute(nums));
        System.out.println("Subsets of [1,2,3]: " + subsets(nums));
        
        System.out.println("\nTower of Hanoi (3 disks):");
        towerOfHanoi(3, 'A', 'C', 'B');
    }
}

