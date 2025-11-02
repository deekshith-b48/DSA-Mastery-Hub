# Linked Lists

Linked lists are fundamental data structures where elements are stored in nodes connected by pointers.

## 📚 Table of Contents
1. [Types of Linked Lists](#types-of-linked-lists)
2. [Operations](#operations)
3. [Common Patterns](#common-patterns)
4. [Two Pointers Technique](#two-pointers-technique)
5. [Interview Problems](#interview-problems)

## 🔗 Types of Linked Lists

### Singly Linked List
Each node contains data and a pointer to the next node.
```
[data|next] -> [data|next] -> [data|null]
```

### Doubly Linked List
Each node contains data, pointer to next, and pointer to previous.
```
[prev|data|next] <-> [prev|data|next] <-> [prev|data|null]
```

### Circular Linked List
Last node points back to the first node (singly or doubly).

## ⚙️ Operations Complexity

| Operation | Singly Linked List | Doubly Linked List |
|-----------|-------------------|-------------------|
| Access | O(n) | O(n) |
| Search | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert at tail | O(n) | O(1) with tail pointer |
| Delete | O(n) | O(1) with node reference |

## 🔄 Common Patterns

### 1. Two Pointers (Fast & Slow)
Detect cycles, find middle, reverse, etc.

```java
// Find middle node
ListNode findMiddle(ListNode head) {
    ListNode slow = head, fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next;
        fast = fast.next.next;
    }
    return slow;
}
```

### 2. Dummy Head
Simplify edge cases when modifying list.

```java
ListNode removeElements(ListNode head, int val) {
    ListNode dummy = new ListNode(0);
    dummy.next = head;
    ListNode curr = dummy;
    
    while (curr.next != null) {
        if (curr.next.val == val) {
            curr.next = curr.next.next;
        } else {
            curr = curr.next;
        }
    }
    return dummy.next;
}
```

### 3. Reverse Linked List
```java
ListNode reverse(ListNode head) {
    ListNode prev = null, curr = head;
    while (curr != null) {
        ListNode next = curr.next;
        curr.next = prev;
        prev = curr;
        curr = next;
    }
    return prev;
}
```

## 🎯 Interview Problems

### Easy
1. Reverse Linked List
2. Merge Two Sorted Lists
3. Linked List Cycle
4. Remove Duplicates

### Medium
1. Add Two Numbers
2. Remove Nth Node From End
3. Swap Nodes in Pairs
4. Rotate List

### Hard
1. Merge K Sorted Lists
2. Reverse Nodes in k-Group
3. Copy List with Random Pointer

---

**Next Topic**: [Stacks & Queues](../03-Stacks-Queues/README.md)

