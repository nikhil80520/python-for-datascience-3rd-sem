# NumPy: Classic Coding Practice Questions

---

## Q1. Largest, Smallest, Sum and Mean

Take an array of numbers as input and find the largest, smallest, sum and mean using NumPy functions (no loops).

```
Input: [12, 45, 7, 23, 56]
Output: Largest = 56, Smallest = 7, Sum = 143, Mean = 28.6
```

---

## Q2. Reverse an Array

Reverse a 1D array using slicing (no loops, no `reverse()`).

```
Input: [1, 2, 3, 4, 5]
Output: [5 4 3 2 1]
```

---

## Q3. Count Even and Odd Numbers

Count how many even and odd numbers are present in an array, using a Boolean mask (no loops).

```
Input: [1, 2, 3, 4, 5, 6]
Output: Even = 3, Odd = 3
```

---

## Q4. Replace Values Above a Threshold

Replace every element greater than 50 with 0, in place, using Boolean indexing.

```
Input: [12, 55, 60, 7, 84, 49, 71, 100]
Output: [12  0  0  7  0 49  0  0]
```

---

## Q5. Row-wise and Column-wise Sum

Given a 2D array, find the sum of each row and the sum of each column using the `axis` parameter.

```
Input: [[1, 2, 3],
        [4, 5, 6]]
Output: Row sums = [ 6 15], Column sums = [5 7 9]
```

---

## Q6. Matrix Multiplication

Multiply two matrices (true matrix product, not element-wise) and print the result and its shape.

```
Input: A = [[1, 2, 3],      B = [[1, 2],
            [4, 5, 6]]           [3, 4],
                                 [5, 6]]
Output: [[22 28]
         [49 64]]
        Shape = (2, 2)
```

---

## Q7. Border Matrix

Take `n` as input and create an `n x n` array with 1 on the border and 0 inside, without loops.

```
Input: n = 5
Output: [[1. 1. 1. 1. 1.]
         [1. 0. 0. 0. 1.]
         [1. 0. 0. 0. 1.]
         [1. 0. 0. 0. 1.]
         [1. 1. 1. 1. 1.]]
```

---

## Q8. Checkerboard Pattern

Take `n` as input and create an `n x n` checkerboard of 0s and 1s (starting with 0 at the top-left) using slicing only.

```
Input: n = 4
Output: [[0 1 0 1]
         [1 0 1 0]
         [0 1 0 1]
         [1 0 1 0]]
```

---

## Q9. Multiplication Table Using Broadcasting

Take `n` as input and print an `n x n` multiplication table using broadcasting (a column array times a row array, no loops).

```
Input: n = 3
Output: [[1 2 3]
         [2 4 6]
         [3 6 9]]
```

---

## Q10. Handle Missing Values

Given a float array with `np.nan` values, count the missing values, find the mean ignoring them, and replace them with that mean.

```
Input: [1, nan, 3, nan, 5]
Output: Missing = 2, Mean = 3.0
        [1. 3. 3. 3. 5.]
```

---

### Notes

- Every question requires the student to write the full program that produces the given Output for the given Input.
- Q3, Q4 and Q5 are the most frequently asked NumPy questions in exams and interviews, so give them extra practice.
- Q7, Q8 and Q9 work well in a lab: students first try nested loops, then see the one-line NumPy version.
- Every question uses only topics from the NumPy notes (creating arrays, slicing, Boolean indexing, `axis`, `dot`, broadcasting, NaN handling).
