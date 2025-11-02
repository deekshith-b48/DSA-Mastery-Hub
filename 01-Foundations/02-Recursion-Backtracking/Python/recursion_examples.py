"""
Recursion & Backtracking Examples
Comprehensive implementations of recursive patterns and backtracking algorithms
"""

from typing import List


# ==================== BASIC RECURSION ====================

def factorial(n: int) -> int:
    """
    Factorial - Linear Recursion
    Time: O(n), Space: O(n)
    """
    if n <= 1:
        return 1  # Base case
    return n * factorial(n - 1)  # Recursive case


def factorial_tail(n: int, accumulator: int = 1) -> int:
    """
    Tail Recursive Factorial
    Time: O(n), Space: O(1) with tail call optimization
    """
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)


def fibonacci(n: int) -> int:
    """
    Fibonacci - Binary Recursion (Inefficient)
    Time: O(2^n), Space: O(n)
    """
    if n <= 1:
        return n  # Base case
    return fibonacci(n - 1) + fibonacci(n - 2)  # Two recursive calls


def fibonacci_memo(n: int, memo: dict = None) -> int:
    """
    Fibonacci with Memoization
    Time: O(n), Space: O(n)
    """
    if memo is None:
        memo = {}
    
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def power(base: float, exponent: int) -> float:
    """
    Power Function - Optimized Recursion
    Time: O(log n), Space: O(log n)
    """
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    else:
        return half * half * base


# ==================== BACKTRACKING ====================

def permute(nums: List[int]) -> List[List[int]]:
    """
    Generate All Permutations
    Time: O(n! * n), Space: O(n)
    """
    result = []
    
    def backtrack_permute(current):
        if len(current) == len(nums):
            result.append(current[:])
            return
        
        for num in nums:
            if num in current:
                continue  # Skip if already used
            
            current.append(num)  # Make move
            backtrack_permute(current)
            current.pop()  # Backtrack
    
    backtrack_permute([])
    return result


def subsets(nums: List[int]) -> List[List[int]]:
    """
    Generate All Subsets
    Time: O(2^n * n), Space: O(n)
    """
    result = []
    
    def backtrack_subsets(start, current):
        result.append(current[:])  # Add current subset
        
        for i in range(start, len(nums)):
            current.append(nums[i])  # Include element
            backtrack_subsets(i + 1, current)
            current.pop()  # Exclude element (backtrack)
    
    backtrack_subsets(0, [])
    return result


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """
    Combination Sum - Find all unique combinations that sum to target
    Time: O(2^n), Space: O(target)
    """
    result = []
    candidates.sort()
    
    def backtrack_combination_sum(remaining, start, current):
        if remaining == 0:
            result.append(current[:])
            return
        
        if remaining < 0:
            return  # Pruning: can't reach target
        
        for i in range(start, len(candidates)):
            current.append(candidates[i])
            backtrack_combination_sum(remaining - candidates[i], i, current)
            current.pop()  # Backtrack
    
    backtrack_combination_sum(target, 0, [])
    return result


def solve_n_queens(n: int) -> List[List[str]]:
    """
    N-Queens Problem - Place n queens on n×n board
    Time: O(n!), Space: O(n)
    """
    result = []
    board = [-1] * n  # board[i] = column of queen in row i
    
    def is_valid_queen(row, col):
        for i in range(row):
            # Check same column
            if board[i] == col:
                return False
            # Check diagonals
            if abs(board[i] - col) == abs(i - row):
                return False
        return True
    
    def construct_board():
        solution = []
        for col in board:
            row = ['.'] * n
            row[col] = 'Q'
            solution.append(''.join(row))
        return solution
    
    def solve_n_queens_helper(row):
        if row == n:
            result.append(construct_board())
            return
        
        for col in range(n):
            if is_valid_queen(row, col):
                board[row] = col
                solve_n_queens_helper(row + 1)
                # No explicit undo needed - will be overwritten
    
    solve_n_queens_helper(0)
    return result


def solve_sudoku(board: List[List[str]]) -> bool:
    """
    Sudoku Solver - Backtracking approach
    Time: O(9^m) where m is number of empty cells, Space: O(1)
    """
    def is_valid(row, col, c):
        for i in range(9):
            # Check row
            if board[row][i] == c:
                return False
            # Check column
            if board[i][col] == c:
                return False
            # Check 3x3 box
            if board[3 * (row // 3) + i // 3][3 * (col // 3) + i % 3] == c:
                return False
        return True
    
    for i in range(9):
        for j in range(9):
            if board[i][j] == '.':
                for c in '123456789':
                    if is_valid(i, j, c):
                        board[i][j] = c  # Make move
                        if solve_sudoku(board):
                            return True
                        board[i][j] = '.'  # Backtrack
                return False  # No valid number found
    return True  # All cells filled


# ==================== TOWER OF HANOI ====================

def tower_of_hanoi(n: int, from_rod: str, to_rod: str, aux_rod: str):
    """
    Tower of Hanoi
    Time: O(2^n), Space: O(n)
    """
    if n == 1:
        print(f"Move disk 1 from {from_rod} to {to_rod}")
        return
    
    tower_of_hanoi(n - 1, from_rod, aux_rod, to_rod)
    print(f"Move disk {n} from {from_rod} to {to_rod}")
    tower_of_hanoi(n - 1, aux_rod, to_rod, from_rod)


# ==================== TESTING ====================

if __name__ == "__main__":
    print(f"Factorial of 5: {factorial(5)}")
    print(f"Fibonacci(10): {fibonacci_memo(10)}")
    print(f"2^10: {power(2, 10)}")
    
    nums = [1, 2, 3]
    print(f"Permutations of [1,2,3]: {permute(nums)}")
    print(f"Subsets of [1,2,3]: {subsets(nums)}")
    
    print("\nTower of Hanoi (3 disks):")
    tower_of_hanoi(3, 'A', 'C', 'B')

