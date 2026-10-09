# Python Functions: Classic Coding Practice Questions

*All questions require students to write complete programs using functions. Sample Input/Output is given for each. Several questions combine functions with lists, sets, dictionaries, and strings.*

---

## Section A: Basic Functions

### Q1. Even or Odd

Write a function `is_even(n)` that returns `"Even"` or `"Odd"`. Take the number as input and print the result.

```
Input: n = 7
Output: Odd

Input: n = 8
Output: Even
```

---

### Q2. Factorial of a Number

Write a function `factorial(n)` that returns the factorial of `n`.

```
Input: n = 5
Output: 120
```

---

### Q3. Prime Number Check

Write a function `is_prime(n)` that returns `True` if `n` is prime, otherwise `False`.

```
Input: n = 17
Output: True

Input: n = 15
Output: False
```

---

### Q4. Fibonacci Series

Write a function `fibonacci(n)` that returns a **list** of the first `n` terms of the Fibonacci series.

```
Input: n = 6
Output: [0, 1, 1, 2, 3, 5]
```

---

### Q5. Palindrome Check

Write a function `is_palindrome(s)` that takes a **string** and returns `True` if it reads the same forwards and backwards.

```
Input: madam
Output: True

Input: hello
Output: False
```

---

## Section B: Types of Arguments

### Q6. Default Argument

Write a function `simple_interest(p, t, r=5)` that returns simple interest. The rate `r` should default to 5.

```
Input: simple_interest(1000, 2)
Output: 100.0

Input: simple_interest(1000, 2, 10)
Output: 200.0
```

---

### Q7. Keyword Arguments

Write a function `area_rectangle(length, width)` that returns the area. Call it using **keyword arguments** in reverse order to show that the order does not matter.

```
Input: area_rectangle(width=5, length=10)
Output: 50
```

---

### Q8. Sum of Any Number of Values (`*args`)

Write a function `sum_all(*args)` that returns the sum of any number of values passed to it.

```
Input: sum_all(1, 2, 3, 4)
Output: 10

Input: sum_all(5, 10)
Output: 15
```

---

### Q9. Largest of Any Number of Values (`*args`)

Write a function `largest(*args)` that returns the largest of the given values, without using `max()`.

```
Input: largest(12, 45, 7, 23)
Output: 45
```

---

### Q10. Student Details (`**kwargs`)

Write a function `student_info(**kwargs)` that prints every detail passed to it as `key: value`.

```
Input: student_info(name="Raj", age=20, city="Dehradun")
Output:
name: Raj
age: 20
city: Dehradun
```

---

### Q11. Passing a List to `*args`

Take a list as input and pass it to `sum_all(*args)` from Q8 by **unpacking** it with `*`.

```
Input: l = [1, 2, 3, 4]
Output: 10
```

---

## Section C: Functions with Lists

### Q12. Second Largest in a List

Write a function `second_largest(l)` that returns the second largest element of a list, without sorting it.

```
Input: [10, 25, 3, 47, 18]
Output: 25
```

---

### Q13. Remove Duplicates from a List

Write a function `remove_duplicates(l)` that returns a new list with duplicates removed, keeping the first occurrence of each element.

```
Input: [1, 2, 2, 3, 4, 4, 5]
Output: [1, 2, 3, 4, 5]
```

---

### Q14. Count Even and Odd (Returning Multiple Values)

Write a function `count_even_odd(l)` that returns **both** counts together. Unpack the result into two variables when calling.

```
Input: [1, 2, 3, 4, 5, 6]
Output: Even = 3, Odd = 3
```

---

### Q15. Reverse a List

Write a function `reverse_list(l)` that returns the reversed list, without using `reverse()` or slicing.

```
Input: [1, 2, 3, 4, 5]
Output: [5, 4, 3, 2, 1]
```

---

## Section D: Functions with Sets

### Q16. Common Elements of Two Lists

Write a function `common_elements(l1, l2)` that returns the common elements as a **sorted list**, using sets.

```
Input: [1, 2, 3, 4], [3, 4, 5, 6]
Output: [3, 4]
```

---

### Q17. Check for Duplicates

Write a function `has_duplicates(l)` that returns `True` if the list contains duplicate elements, by comparing its length with the length of the set made from it.

```
Input: [1, 2, 3, 4]
Output: False

Input: [1, 2, 2, 4]
Output: True
```

---

## Section E: Functions with Dictionaries and Strings

### Q18. Word Frequency Counter

Write a function `word_frequency(sentence)` that returns a **dictionary** with the count of each word.

```
Input: the cat sat on the mat the cat ran
Output: {'the': 3, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 1, 'ran': 1}
```

---

### Q19. Merge Two Dictionaries

Write a function `merge_dicts(d1, d2)` that returns a merged dictionary. If a key is present in both, add their values.

```
Input: {'a': 10, 'b': 20}, {'b': 5, 'c': 15}
Output: {'a': 10, 'b': 25, 'c': 15}
```

---

### Q20. Count Vowels in a String

Write a function `count_vowels(s)` that returns the number of vowels in a string.

```
Input: Programming
Output: 3
```

---

## Section F: Scope, Nested Functions, and Lambda

### Q21. Counter Using a Global Variable

Create a global variable `count = 0` and a function `increment()` that increases it by 1 using the `global` keyword. Call the function three times and print `count`.

```
Input: increment() called 3 times
Output: 3
```

---

### Q22. Nested Function

Write a function `calculate(a, b)` that contains an inner function `add()` returning `a + b`. The outer function should call the inner function and return its result.

```
Input: calculate(10, 20)
Output: 30
```

---

### Q23. Lambda Functions

Using lambda functions, write:

1. A lambda that returns the square of a number.
2. A lambda that returns the larger of two numbers.

```
Input: square(5), bigger(10, 20)
Output: 25, 20
```

---

### Notes

- Every question requires the student to write the full program that produces the given Output for the given Input.
- Q1 to Q5, Q8, Q12, Q13, and Q18 are the most frequently asked function questions in exams and interviews, so give them extra practice.
- Q11, Q14, and Q16 to Q19 connect functions with earlier topics (lists, sets, dictionaries), so they are good for revision.
