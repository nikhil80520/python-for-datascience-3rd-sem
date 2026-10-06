# Python Lists

*Lecture Notes — Session 4*

---

## 1. What is a List?

A list is a data type used to store multiple items under a single variable name.

In Python, a list behaves like a dynamic array — items can be added or removed at any time, and the list grows or shrinks automatically.

### Syntax

Items are written inside square brackets `[ ]`, separated by commas.

```python
l = [10, 20, "Hello", True]
```

### Why Lists Are Needed

When a program needs to handle a large number of related values (for example, thousands of records), creating a separate variable for each value is impractical. A list allows all such values to be stored together under one name and processed efficiently.

---

## 2. Array vs Python List

Arrays in languages such as C, C++, and Java differ from Python lists in four major ways.

| Feature | Array (C / C++ / Java) | Python List |
|---|---|---|
| Size | Fixed — must be declared in advance | Dynamic — items can be added at runtime |
| Data Types | Homogeneous — only one data type allowed | Heterogeneous — multiple data types allowed |
| Speed | Faster execution | Slower execution |
| Memory | Less memory consumption | More memory consumption |

---

## 3. Memory Storage Internals

### 3.1 Referential Array Concept

A normal array stores actual values directly in contiguous memory.

A Python list does not store values directly — it stores the **memory addresses (references)** of the values. This is why a Python list is called a referential array.

```python
l = [1, 2, 3]
print(id(l[0]))   # a memory address
print(id(1))       # the same memory address
```

This confirms that the list stores the address of the integer `1`, not the value itself.

Because the list stores addresses rather than values, each block can point to an object of any type — this is what makes a list heterogeneous.

**Trade-off:** the extra step of address lookup (dereferencing) is the reason a Python list consumes more memory and runs slightly slower than a fixed-type array.

### 3.2 Dynamic Array Resizing

A Python list begins with a fixed internal capacity. Once that capacity is full, Python automatically creates a new array of double the size, copies all existing items into it, and discards the old array. This mechanism allows a list to grow to any size without the programmer declaring a size in advance.

---

## 4. Characteristics of Python Lists

1. **Ordered** — the sequence of items matters; `[1, 2] != [2, 1]`.
2. **Mutable** — items inside a list can be changed in place.
3. **Heterogeneous** — different data types can be stored together.
4. **Allows Duplicates** — the same value can appear more than once.
5. **Dynamic** — the size grows and shrinks automatically.
6. **Can be Nested** — a list can contain other lists (2D, 3D, or n-dimensional).
7. **Can Store Any Python Object** — since everything in Python is an object, a list can hold built-in functions, classes, or custom objects, e.g. `l = [1, 2, print, type]`.

---

## 5. Creating Lists and Accessing Items

### Creating Lists

```python
l = []                     # empty list
l = [1, 2, 3]                # 1D list
l = [[1, 2], [3, 4]]          # 2D list
l = [[[1, 2], [3, 4]]]         # 3D list
l = list("Hello")             # type conversion -> ['H','e','l','l','o']
```

### Indexing

- Positive indexing: runs left to right, starting at 0.
- Negative indexing: runs right to left, starting at -1.

```python
l = [10, 20, 30, 40, 50]
print(l[0])      # 10
print(l[-1])     # 50
```

### Nested List Access

```python
l = [[1, 2], [3, 4]]
print(l[1][0])    # 3  -> two brackets needed for a 2D list

l3 = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print(l3[0][1][1])  # 4  -> three brackets needed for a 3D list
```

### Slicing

**Syntax:** `l[start : stop : step]`

```python
l = [10, 20, 30, 40, 50]
print(l[1:4])     # [20, 30, 40]
print(l[::-1])     # [50, 40, 30, 20, 10]  -> reverses the list
```

---

## 6. Mutability — A Key Difference from Strings

Unlike strings, lists are mutable: individual items can be changed after the list is created.

```python
s = "abc"
s[0] = "z"      # TypeError -- strings are immutable

l = [1, 2, 3]
l[0] = 99        # works fine -- lists are mutable
print(l)          # [99, 2, 3]
```

---

## 7. Adding Items

### `append(item)`

Adds a single item to the end of the list.

```python
l = [1, 2, 3]
l.append(4)
print(l)           # [1, 2, 3, 4]
```

If a list is passed to `append()`, it is added as a single nested item rather than being merged.

```python
l.append([5, 6])
print(l)             # [1, 2, 3, 4, [5, 6]]
```

### `extend(iterable)`

Unpacks the items of an iterable and merges them individually at the end of the list.

```python
l = [1, 2]
l.extend([3, 4])
print(l)            # [1, 2, 3, 4]

l.extend("Delhi")    # a string is iterable, so it is split into characters
print(l)               # [1, 2, 3, 4, 'D', 'e', 'l', 'h', 'i']
```

### `insert(index, item)`

Adds an item at a specific index position.

```python
l = [1, 2, 3]
l.insert(1, 100)
print(l)              # [1, 100, 2, 3]
```

---

## 8. Editing and Deleting Items

### Editing

```python
l = [10, 20, 30, 40]
l[0] = 500             # edit a single index
l[1:3] = [200, 300]      # edit a slice (replace multiple items)
```

### Deleting

| Method | Description |
|---|---|
| `del l` | Deletes the entire list variable from memory. |
| `del l[i]` or `del l[i:j]` | Deletes a specific element or slice. |
| `l.remove(value)` | Deletes the first occurrence of the given value. |
| `l.pop(index)` | Deletes and returns the item at the given index (default: last item). |
| `l.clear()` | Removes all items, leaving an empty list `[]`. |

```python
l = [10, 20, 30, 40, 50]
del l[0]              # [20, 30, 40, 50]
l.remove(30)            # [20, 40, 50]
x = l.pop()              # removes and returns the last item
l.clear()                 # []
```

---

## 9. Operators on Lists

### 9.1 Arithmetic Operators

- `+` (Concatenation) — merges two lists.
- `*` (Repetition) — repeats a list a given number of times.

```python
l1 = [1, 2, 3]
l2 = [4, 5, 6]

l1 + l2     # [1, 2, 3, 4, 5, 6]
l1 * 2       # [1, 2, 3, 1, 2, 3]
```

### 9.2 Membership Operators (`in`, `not in`)

```python
3 in [1, 2, 3]     # True
```

### 9.3 Traversing a List

```python
l = [10, 20, 30]

for item in l:              # item-wise loop
    print(item)

for i in range(len(l)):      # index-wise loop
    print(i, l[i])
```

---

## 10. Built-in Functions and Methods

### 10.1 General Functions

- `len(l)` — returns the total number of items.
- `min(l)` / `max(l)` — returns the smallest / largest item.
- `sorted(l)` — returns a new sorted list; the original list is left unchanged.

### 10.2 List Methods

| Method | Description |
|---|---|
| `count(item)` | Returns how many times `item` appears in the list. |
| `index(item)` | Returns the index of the first occurrence of `item`. |
| `reverse()` | Reverses the original list permanently (in place). |
| `sort()` | Sorts the original list permanently (in place). |
| `copy()` | Creates a shallow copy of the list. |

```python
l = [3, 1, 2]
l.sort()
print(l)          # [1, 2, 3] -- original list is changed
```

---

## 11. List Comprehension

List comprehension is a concise way of writing a loop that builds a list, in a single line.

**Syntax:** `[expression for item in iterable if condition]`

```python
[i for i in range(1, 11)]                   # 1 to 10
[i for i in range(1, 51) if i % 5 == 0]      # multiples of 5
[lang for lang in languages if lang.startswith('P')]   # filtering strings

# Nested comprehension (matrix creation)
[[i*j for i in range(1, 4)] for j in range(1, 4)]

# Cartesian product
[i*j for i in l1 for j in l2]
```

---

## 12. The `zip()` Function

`zip()` combines the corresponding elements of two or more lists into tuple pairs.

```python
a = [1, 2]
b = [3, 4]
list(zip(a, b))     # [(1, 3), (2, 4)]
```

---

## 13. The Mutation Risk Trap

Assigning one list to another variable does not create a copy — both names point to the same list in memory.

```python
a = [1, 2, 3]
b = a            # b points to the same list as a, not a copy

b.append(4)
print(a)           # [1, 2, 3, 4] -- a has also changed
```

To create an independent copy, use `copy()`.

```python
a = [1, 2, 3]
b = a.copy()       # an independent copy

b.append(4)
print(a)              # [1, 2, 3] -- a is unaffected
print(b)               # [1, 2, 3, 4]
```

---

*End of Notes*
