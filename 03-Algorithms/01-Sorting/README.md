# Sorting Algorithms

Understanding different sorting algorithms, their complexities, and when to use them.

## 📚 Table of Contents
1. [Comparison-Based Sorts](#comparison-based-sorts)
2. [Non-Comparison Sorts](#non-comparison-sorts)
3. [Complexity Comparison](#complexity-comparison)
4. [When to Use Which](#when-to-use-which)

## 🔄 Comparison-Based Sorts

### Bubble Sort
**Time**: O(n²), **Space**: O(1)

Compare adjacent elements and swap if needed. Repeat until sorted.

```java
void bubbleSort(int[] arr) {
    for (int i = 0; i < arr.length - 1; i++) {
        for (int j = 0; j < arr.length - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(arr, j, j + 1);
            }
        }
    }
}
```

### Selection Sort
**Time**: O(n²), **Space**: O(1)

Find minimum and place at beginning. Repeat.

```java
void selectionSort(int[] arr) {
    for (int i = 0; i < arr.length - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j < arr.length; j++) {
            if (arr[j] < arr[minIdx]) minIdx = j;
        }
        swap(arr, i, minIdx);
    }
}
```

### Insertion Sort
**Time**: O(n²) worst, O(n) best, **Space**: O(1)

Build sorted array one element at a time.

```java
void insertionSort(int[] arr) {
    for (int i = 1; i < arr.length; i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}
```

### Merge Sort
**Time**: O(n log n), **Space**: O(n)

Divide and conquer - split, sort, merge.

```java
void mergeSort(int[] arr, int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}
```

### Quick Sort
**Time**: O(n log n) average, O(n²) worst, **Space**: O(log n)

Pick pivot, partition, recursively sort.

```java
void quickSort(int[] arr, int low, int high) {
    if (low < high) {
        int pivot = partition(arr, low, high);
        quickSort(arr, low, pivot - 1);
        quickSort(arr, pivot + 1, high);
    }
}
```

### Heap Sort
**Time**: O(n log n), **Space**: O(1)

Build max heap, extract max repeatedly.

## 📊 Complexity Comparison

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No |

## 🎯 When to Use Which

- **Quick Sort**: General purpose, average case O(n log n)
- **Merge Sort**: Guaranteed O(n log n), stable, good for linked lists
- **Heap Sort**: O(n log n) guaranteed, in-place
- **Insertion Sort**: Small arrays, nearly sorted data
- **Counting Sort**: When range is limited
- **Radix Sort**: Integers with fixed digits

---

**Next Topic**: [Searching Algorithms](../02-Searching/README.md)

