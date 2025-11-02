# Mathematical Foundations

Essential mathematical concepts for competitive programming and technical interviews.

## 📚 Table of Contents
1. [Number Theory](#number-theory)
2. [Prime Numbers](#prime-numbers)
3. [GCD & LCM](#gcd--lcm)
4. [Modular Arithmetic](#modular-arithmetic)
5. [Combinatorics](#combinatorics)
6. [Bit Manipulation](#bit-manipulation)
7. [Geometric Algorithms](#geometric-algorithms)

## 🔢 Number Theory

### Divisibility Rules
- Even: last digit is 0, 2, 4, 6, 8
- Divisible by 3: sum of digits divisible by 3
- Divisible by 4: last two digits divisible by 4
- Divisible by 5: last digit is 0 or 5

### Fast Exponentiation
```java
long power(long base, long exp, long mod) {
    long result = 1;
    base %= mod;
    while (exp > 0) {
        if (exp % 2 == 1) result = (result * base) % mod;
        exp >>= 1;
        base = (base * base) % mod;
    }
    return result;
}
```

## 🔐 Prime Numbers

### Prime Checking
```java
boolean isPrime(int n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;
    
    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) return false;
    }
    return true;
}
```

### Sieve of Eratosthenes
Efficiently find all primes up to n.

**Time**: O(n log log n), **Space**: O(n)

```java
boolean[] sieveOfEratosthenes(int n) {
    boolean[] isPrime = new boolean[n + 1];
    Arrays.fill(isPrime, true);
    isPrime[0] = isPrime[1] = false;
    
    for (int i = 2; i * i <= n; i++) {
        if (isPrime[i]) {
            for (int j = i * i; j <= n; j += i) {
                isPrime[j] = false;
            }
        }
    }
    return isPrime;
}
```

## 🔄 GCD & LCM

### Euclidean Algorithm (GCD)
```java
int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}
```

### Extended Euclidean Algorithm
Finds GCD and coefficients x, y such that ax + by = gcd(a, b)

```java
int[] extendedGCD(int a, int b) {
    if (b == 0) return new int[]{a, 1, 0};
    int[] result = extendedGCD(b, a % b);
    int gcd = result[0];
    int x = result[2];
    int y = result[1] - (a / b) * result[2];
    return new int[]{gcd, x, y};
}
```

### LCM (Least Common Multiple)
```java
int lcm(int a, int b) {
    return (a * b) / gcd(a, b);
}
```

## 🔢 Modular Arithmetic

### Basic Operations
- (a + b) mod m = ((a mod m) + (b mod m)) mod m
- (a - b) mod m = ((a mod m) - (b mod m) + m) mod m
- (a * b) mod m = ((a mod m) * (b mod m)) mod m

### Modular Inverse
```java
int modInverse(int a, int m) {
    int[] result = extendedGCD(a, m);
    if (result[0] != 1) return -1;  // Inverse doesn't exist
    return (result[1] % m + m) % m;
}
```

### Modular Exponentiation
```java
long modPow(long base, long exp, long mod) {
    long result = 1;
    base %= mod;
    while (exp > 0) {
        if (exp % 2 == 1) result = (result * base) % mod;
        exp >>= 1;
        base = (base * base) % mod;
    }
    return result;
}
```

## 📊 Combinatorics

### Factorial
```java
long factorial(int n) {
    long result = 1;
    for (int i = 2; i <= n; i++) {
        result *= i;
    }
    return result;
}
```

### Permutations
Arrangements of r items from n: P(n, r) = n! / (n - r)!

### Combinations
Selections of r items from n: C(n, r) = n! / (r! * (n - r)!)

```java
long combination(int n, int r) {
    if (r > n - r) r = n - r;  // Optimization
    long result = 1;
    for (int i = 0; i < r; i++) {
        result = result * (n - i) / (i + 1);
    }
    return result;
}
```

### Pascal's Triangle
```java
int[][] pascalTriangle(int n) {
    int[][] triangle = new int[n][];
    for (int i = 0; i < n; i++) {
        triangle[i] = new int[i + 1];
        triangle[i][0] = triangle[i][i] = 1;
        for (int j = 1; j < i; j++) {
            triangle[i][j] = triangle[i-1][j-1] + triangle[i-1][j];
        }
    }
    return triangle;
}
```

## 🔢 Bit Manipulation

### Basic Operations
- AND (&): Both bits 1 → 1
- OR (|): Either bit 1 → 1
- XOR (^): Different bits → 1
- NOT (~): Flip all bits
- Left Shift (<<): Multiply by 2
- Right Shift (>>): Divide by 2

### Common Tricks

**Check if power of 2**
```java
boolean isPowerOf2(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}
```

**Count set bits**
```java
int countSetBits(int n) {
    int count = 0;
    while (n > 0) {
        count += n & 1;
        n >>= 1;
    }
    return count;
}
```

**Get rightmost set bit**
```java
int getRightmostSetBit(int n) {
    return n & (-n);
}
```

**Clear rightmost set bit**
```java
int clearRightmostSetBit(int n) {
    return n & (n - 1);
}
```

**Swap without temp**
```java
void swap(int a, int b) {
    a = a ^ b;
    b = a ^ b;
    a = a ^ b;
}
```

## 📐 Geometric Algorithms

### Distance between two points
```java
double distance(int x1, int y1, int x2, int y2) {
    return Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
}
```

### Area of triangle
```java
double triangleArea(int x1, int y1, int x2, int y2, int x3, int y3) {
    return Math.abs((x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2.0);
}
```

### Point in polygon
Using ray casting algorithm - O(n) time

## 🎯 Interview Tips

1. **Know common formulas**: GCD, LCM, modular operations
2. **Practice bit manipulation**: Frequently asked
3. **Optimize**: Use mathematical properties when possible
4. **Handle edge cases**: Zero, negative numbers, overflow
5. **Understand constraints**: Use appropriate data types

## 📝 Practice Problems

1. Count primes in range [L, R]
2. Find GCD of array
3. Modular exponentiation
4. Count combinations with constraints
5. Bit manipulation tricks
6. Geometric intersection problems

---

**Next Topic**: [Arrays](../02-Data-Structures/01-Arrays/README.md)

