# NumPy

*Fundamentals and Advanced Topics*

---

## 1. What is NumPy?

NumPy (Numerical Python) is a fundamental package for scientific computing in Python. Its main object is the multidimensional array, `ndarray`, on which mathematical, logical, sorting, linear algebra, and statistical operations run very fast.

```python
import numpy as np      # standard convention
```

### Why NumPy Was Needed

- Python lists are flexible but slow, because a list stores references (memory addresses) to objects, and every item may be of a different type.
- NumPy is written in C with a Python wrapper, so it combines C speed with Python's simple syntax.
- Most data science libraries (Pandas, Scikit-learn, TensorFlow) use NumPy arrays internally.

---

## 2. Python List vs NumPy Array

| Feature | Python List | NumPy Array |
|---|---|---|
| Data types | Heterogeneous (mixed types allowed) | Homogeneous (one type for all items) |
| Storage | References (addresses) to objects | Raw values in contiguous memory |
| Math on all items | Needs loops | Direct, loop-free syntax |
| Speed | Slower | Much faster |
| Memory | More | Less, and the data type can be chosen |

### 2.1 Speed

```python
l = [1, 2, 3]
print(l * 2)              # [1, 2, 3, 1, 2, 3]   (repetition, not multiplication)

a = np.array([1, 2, 3])
print(a * 2)              # [2 4 6]              (item-wise multiplication)
```

In a lecture experiment, adding two lists of one crore (10,000,000) items with a loop took about 3 seconds, while the same operation with NumPy arrays took milliseconds. Exact timings depend on the machine and the code.

A list is a referential array: every item is reached through an address. A NumPy array stores raw values side by side in memory, so lookups are direct.

### 2.2 Memory

```python
import sys

l = list(range(1_000_000))
print(sys.getsizeof(l))                          # about 8 MB (only the addresses)

a = np.arange(1_000_000)                         # int64
print(a.nbytes)                                  # 8,000,000 bytes

b = np.arange(1_000_000, dtype=np.int8)
print(b.nbytes)                                  # 1,000,000 bytes
```

The data type can be reduced (`int8`, `int16`, `int32`) to save memory. `int8` stores only values from -128 to 127.

### 2.3 Convenience

Lists need explicit `for` loops for item-wise operations. NumPy supports vectorized syntax such as `c = a + b`.

### 2.4 Mixed Types Become One Type

```python
print(np.array([1, 2.5, "a"]))      # ['1' '2.5' 'a']    -> all become strings
print(np.array([1, 2, 3.5]))        # [1.  2.  3.5]      -> all become floats
```

---

## 3. Creating Arrays

### 3.1 `np.array()`

```python
np.array([1, 2, 3])                              # 1D
np.array([[1, 2], [3, 4]])                       # 2D (matrix)
np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])   # 3D (tensor)
```

The `dtype` parameter sets the data type.

```python
np.array([1, 2, 3], dtype=float)       # [1. 2. 3.]
np.array([1, 0, 2], dtype=bool)        # [ True False  True]
np.array([1, 2, 3], dtype=complex)     # [1.+0.j 2.+0.j 3.+0.j]
```

### 3.2 `np.arange(start, stop, step)`

Works like `range()`. The stop value is excluded.

```python
np.arange(1, 11, 2)       # [1 3 5 7 9]
```

### 3.3 `reshape(rows, cols)`

Changes the dimensions. The product of the new dimensions must equal the total number of elements.

```python
a = np.arange(12).reshape(3, 4)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

np.arange(12).reshape(5, 3)
# ValueError: cannot reshape array of size 12 into shape (5,3)
```

### 3.4 Initialization Functions

```python
np.ones((2, 3))            # [[1. 1. 1.] [1. 1. 1.]]
np.zeros((2, 2))           # [[0. 0.] [0. 0.]]
np.random.random((2, 2))   # random floats between 0 and 1
np.identity(3)             # 3 x 3 identity matrix
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
```

The shape is passed as a tuple: `np.ones((2, 3))`.

### 3.5 `np.linspace(lower, upper, num)`

Generates `num` evenly spaced points. Both end points are included.

```python
np.linspace(0, 10, 5)      # [ 0.   2.5  5.   7.5 10. ]
```

| | `arange` | `linspace` |
|---|---|---|
| You give | Step size | Number of points |
| End value | Excluded | Included |

---

## 4. Array Attributes

```python
a = np.arange(12).reshape(3, 4)
```

| Attribute | Meaning | Output |
|---|---|---|
| `a.ndim` | Number of dimensions | `2` |
| `a.shape` | Items in each dimension (rows, columns) | `(3, 4)` |
| `a.size` | Total number of elements | `12` |
| `a.dtype` | Data type of the elements | `int64` |
| `a.itemsize` | Bytes used by one element | `8` |

`itemsize` depends on the machine. On some systems the default integer is `int32` (4 bytes).

### `astype(new_dtype)`

Converts the data type, for example to save memory. It returns a new array and leaves the original unchanged.

```python
b = a.astype(np.int32)
print(b.itemsize)          # 4
print(a.dtype)             # int64
```

---

## 5. Array Operations

### 5.1 Scalar Operations

An array and a single number. The operation is applied to every item.

```python
a = np.array([1, 2, 3])
a + 10          # [11 12 13]
a * 2           # [2 4 6]
a ** 2          # [1 4 9]
a > 1           # [False  True  True]
```

### 5.2 Vector Operations

Two arrays of the same shape, operated item by item.

```python
a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
a + b           # [11 22 33]
a * b           # [10 40 90]
```

On matrices, `*` is element-wise, not matrix multiplication.

```python
c = np.array([[1, 2, 3], [4, 5, 6]])
c * c           # [[ 1  4  9] [16 25 36]]
```

---

## 6. Mathematical and Statistical Functions

```python
c = np.array([[1, 2, 3],
              [4, 5, 6]])

np.sum(c)        # 21
np.max(c)        # 6
np.min(c)        # 1
np.prod(c)       # 720
np.mean(c)       # 3.5
np.median(c)     # 3.5
np.std(c)        # 1.7078...   (standard deviation)
np.var(c)        # 2.9166...   (variance)
```

### 6.1 The `axis` Parameter

```
              axis=1  (across each row)
          +------------------+
axis=0    |  1    2    3     |
(down     |  4    5    6     |
columns)  +------------------+
```

```python
np.sum(c, axis=0)      # [5 7 9]     column-wise
np.sum(c, axis=1)      # [ 6 15]     row-wise
```

- `axis=0`: calculate **down** each column. One result per column.
- `axis=1`: calculate **across** each row. One result per row.
- The axis that is used for the calculation disappears from the result.

### 6.2 Dot Product

```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])          # shape (2, 3)
B = np.array([[1, 2],
              [3, 4],
              [5, 6]])             # shape (3, 2)

np.dot(A, B)
# [[22 28]
#  [49 64]]
```

The number of columns of the first matrix must equal the number of rows of the second. The result has shape `(2, 2)`. The first item is `1*1 + 2*3 + 3*5 = 22`.

### 6.3 Exponential, Logarithm, and Rounding

```python
np.exp(1)               # 2.718281828459045
np.log(np.e)            # 1.0
np.round(3.14159, 2)    # 3.14
np.floor(3.7)           # 3.0
np.ceil(3.2)            # 4.0
```

---

## 7. Indexing and Slicing

```python
a = np.arange(12).reshape(3, 4)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]
```

### 7.1 2D Indexing: `a[row, col]`

```python
a[1, 2]            # 6          (row 1, column 2)
a[0]               # [0 1 2 3]  (whole row 0)
a[:, 1]            # [1 5 9]    (whole column 1)
```

### 7.2 List-style Indexing `a[row][col]`

A NumPy array also accepts list-style indexing for a **single element**:

```python
a[1][2]            # 6   (same result as a[1, 2])
```

`a[1][2]` works in two steps: `a[1]` first creates the row `[4 5 6 7]`, and then `[2]` picks an item from it. The comma form `a[1, 2]` does it in one step, so it is faster and is the standard NumPy style.

The list style gives wrong results as soon as slices are used:

```python
a[:, 1]            # [1 5 9]      -> column 1 (correct)
a[:][1]            # [4 5 6 7]    -> NOT column 1. a[:] is the whole array, then [1] picks row 1.

a[0:2, 1:3]        # [[1 2] [5 6]]   -> rows 0-1, columns 1-2 (correct)
a[0:2][1:3]        # [[4 5 6 7]]     -> NOT the same
```

**Rule:** inside one bracket, rows come first and columns after the comma. Use `a[row, col]` and `a[row_slice, col_slice]`.

### 7.3 Slicing

**Syntax:** `a[row_start:row_stop:row_step, col_start:col_stop:col_step]`

```python
a[0:2, 1:3]        # [[1 2] [5 6]]
a[::2, ::2]        # [[ 0  2] [ 8 10]]
```

### 7.4 3D Indexing: `a[block, row, col]`

```python
b = np.arange(24).reshape(2, 3, 4)
b[1, 2, 3]         # 23
```

### 7.5 A Slice Is a View, Not a Copy

Unlike list slicing, a NumPy slice shows the **same memory** as the original array.

```python
a = np.arange(12).reshape(3, 4)
s = a[0:2]
s[0, 0] = 99
print(a[0, 0])        # 99   (the original changed)
```

Use `.copy()` for an independent array: `s = a[0:2].copy()`.

---

## 8. Advanced Indexing

### 8.1 Fancy Indexing

Pass a **list of indices** to pick rows or columns that do not follow a fixed step pattern.

```python
a = np.arange(24).reshape(6, 4)

a[[0, 3, 5]]            # rows 0, 3 and 5
# [[ 0  1  2  3]
#  [12 13 14 15]
#  [20 21 22 23]]

a[:, [0, 2, 3]]         # all rows, columns 0, 2 and 3
# [[ 0  2  3]
#  [ 4  6  7]
#  [ 8 10 11]
#  [12 14 15]
#  [16 18 19]
#  [20 22 23]]
```

The double bracket is needed: the inner list holds the indices.

Fancy indexing returns a **copy**, so changing the result does not change the original.

### 8.2 Boolean Indexing (Boolean Masking)

Filter elements using a condition instead of positions.

1. A condition creates a Boolean array (the mask).
2. Passing the mask as the index keeps only the `True` positions.

```python
a = np.array([12, 55, 60, 7, 84, 49, 71, 100])

mask = a > 50
print(mask)        # [False  True  True False  True False  True  True]
print(a[mask])     # [ 55  60  84  71 100]
print(a[a > 50])   # same result, in one line
```

### 8.3 Multiple Conditions

Python's `and`, `or`, `not` do not work on arrays. Use the bitwise operators, and put **each condition in brackets**.

| Logic | Operator |
|---|---|
| AND | `&` |
| OR | `\|` |
| NOT | `~` |

```python
a[(a > 50) & (a % 2 == 0)]     # [ 60  84 100]
a[~(a % 7 == 0)]               # [ 12  55  60  71 100]
```

Common mistakes:

```python
a[(a > 50) and (a % 2 == 0)]
# ValueError: The truth value of an array with more than one element is ambiguous

a[a > 50 & a % 2 == 0]         # brackets missing -> the same ValueError
```

### 8.4 Changing Values with a Mask

```python
a[a > 50] = 0
print(a)           # [12  0  0  7  0 49  0  0]
```

---

## 9. Iteration, Transpose, and Flatten

### 9.1 `np.nditer(array)`

Visits every element of an array of any dimension with a single loop.

```python
for x in np.nditer(a):
    print(x)
```

### 9.2 Transpose

Swaps rows and columns.

```python
a = np.arange(12).reshape(3, 4)
a.T.shape          # (4, 3)
```

`np.transpose(a)` does the same.

### 9.3 `ravel()`

Flattens a multidimensional array into 1D.

```python
c = np.array([[1, 2, 3], [4, 5, 6]])
c.ravel()          # [1 2 3 4 5 6]
```

---

## 10. Stacking and Splitting

```python
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])
```

### 10.1 Stacking

```python
np.hstack((x, y))       # horizontal: side by side
# [[1 2 5 6]
#  [3 4 7 8]]

np.vstack((x, y))       # vertical: one below the other
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]
```

The arrays are passed as a tuple.

### 10.2 Splitting

```python
h = np.hstack((x, y))
np.hsplit(h, 2)         # two equal parts side by side
np.vsplit(np.vstack((x, y)), 2)    # two equal parts one below the other
```

The array must divide into equal parts, otherwise an error is raised. The result is a list of arrays.

---

## 11. Broadcasting

Broadcasting is the rule that lets NumPy operate on arrays of **different shapes**, by stretching the smaller array to match the bigger one. The stretching is virtual; no real copy is made, so it saves memory and time.

A scalar operation such as `a + 10` is the simplest case of broadcasting.

### 11.1 Rules

Compare the two shapes **from the right**.

1. If the arrays have different numbers of dimensions, `1` is added on the **left** of the smaller shape. For example, `(3,)` becomes `(1, 3)`.
2. A dimension of size `1` is stretched to match the other array.
3. If sizes differ in some dimension and neither is `1`, broadcasting fails with a `ValueError`.

| Shape 1 | Shape 2 | Result | Reason |
|---|---|---|---|
| `(2, 3)` | `(3,)` | `(2, 3)` | `3 = 3`; the missing left dimension is treated as 1 |
| `(2, 3)` | `(2, 1)` | `(2, 3)` | `2 = 2`; the `1` is stretched to 3 |
| `(3, 1)` | `(1, 4)` | `(3, 4)` | Both `1`s are stretched |
| `(4, 3)` | `(3,)` | `(4, 3)` | `3 = 3` |
| `(3, 4)` | `(3,)` | Error | `4` vs `3`, neither is 1 |
| `(2, 2)` | `(4, 4)` | Error | No dimension is 1 |

### 11.2 Examples

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])            # shape (2, 3)

a + np.array([10, 20, 30])           # shape (3,) is applied to every row
# [[11 22 33]
#  [14 25 36]]

a + np.array([[100], [200]])         # shape (2, 1) is applied to every column
# [[101 102 103]
#  [204 205 206]]
```

A multiplication table with no loop:

```python
x = np.array([[1], [2], [3]])        # (3, 1)
y = np.array([1, 2, 3])               # (3,)
x * y
# [[1 2 3]
#  [2 4 6]
#  [3 6 9]]
```

### 11.3 Error and Fix

```python
a + np.array([10, 20])
# ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```

To apply `[10, 20]` to each **row**, make it a column:

```python
a + np.array([10, 20]).reshape(2, 1)
# [[11 12 13]
#  [24 25 26]]
```

The shapes `(2,)` and `(2, 1)` are different.

### 11.4 Practical Use: Centering Data

```python
a - a.mean(axis=0)
# [[-1.5 -1.5 -1.5]
#  [ 1.5  1.5  1.5]]
```

`a.mean(axis=0)` has shape `(3,)`, which broadcasts across both rows of `a`.

---

## 12. Mathematical Formulas with NumPy

Vectorized operations allow a formula to be written directly, and it is applied to the whole array without loops.

### 12.1 Sigmoid Function

Formula: `S(x) = 1 / (1 + e^(-x))`. It maps any number to a value between 0 and 1.

```python
def sigmoid(array):
    return 1 / (1 + np.exp(-array))

print(sigmoid(np.array([-2, 0, 2])))
# [0.11920292 0.5        0.88079708]
```

### 12.2 Mean Squared Error (MSE)

Formula: `MSE = (1/n) * sum((actual - predicted)^2)`

```python
def mse(actual, predicted):
    return np.mean((actual - predicted) ** 2)

actual    = np.array([3, 5, 7])
predicted = np.array([2, 5, 9])
print(mse(actual, predicted))       # 1.6666...
```

Working: differences `[1, 0, -2]`, squares `[1, 0, 4]`, mean `5/3`.

---

## 13. Missing Values (`np.nan`)

Missing data is represented by `np.nan` (Not a Number).

```python
a = np.array([1, np.nan, 3, np.nan, 5])

np.isnan(a)              # [False  True False  True False]
a[~np.isnan(a)]          # [1. 3. 5.]   -> keeps only the valid numbers
```

Points to remember:

```python
np.nan == np.nan         # False   -> NaN is not equal to itself
np.mean(a)               # nan     -> one NaN makes the whole result NaN
np.nanmean(a)            # 3.0     -> ignores NaN values
```

- Use `np.isnan()` to detect missing values, never `==`.
- NaN exists only in float arrays.

---

## 14. Quick Reference

| Topic | Remember |
|---|---|
| Why NumPy | C speed, raw values in contiguous memory, one data type |
| Create | `array`, `arange`, `zeros`, `ones`, `linspace`, `identity`, `reshape` |
| Attributes | `ndim`, `shape`, `size`, `dtype`, `itemsize` |
| Operations | `+ - * /` act item-wise; use `np.dot` for matrix multiplication |
| `axis` | `0` = column-wise, `1` = row-wise |
| Indexing | `a[row, col]`; `a[row][col]` works only for one element |
| Slice | A view, not a copy |
| Fancy indexing | `a[[0, 3, 5]]` returns a copy |
| Boolean indexing | `a[a > 50]`; use `&`, `\|`, `~` with brackets |
| Broadcasting | Compare shapes from the right; equal or 1, otherwise error |
| NaN | Use `np.isnan()`; `np.nanmean()` ignores NaN |
| Stack and split | `hstack`, `vstack`, `hsplit`, `vsplit` |

---

*End of Notes*
