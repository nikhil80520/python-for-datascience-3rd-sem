# Python Sets and Dictionary: Classic Coding Practice Questions

*All questions require students to write complete programs. Sample Input/Output is given for each. These are the most frequently repeated set/dictionary questions across exams and interviews.*

---

## Section A: Sets

### Q1. Remove Duplicates from a List Using a Set

Take a list of numbers as input and remove duplicate elements using a set.

```
Input: [1, 2, 2, 3, 4, 4, 5]
Output: {1, 2, 3, 4, 5}
```

---

### Q2. Union of Two Sets

Take two sets as input and find their union (all unique elements from both).

```
Input: {1, 2, 3}, {3, 4, 5}
Output: {1, 2, 3, 4, 5}
```

---

### Q3. Intersection of Two Sets

Take two sets as input and find their intersection (elements common to both).

```
Input: {1, 2, 3, 4}, {3, 4, 5, 6}
Output: {3, 4}
```

---

### Q4. Difference Between Two Sets

Take two sets as input and find the elements present in the first set but not in the second.

```
Input: {1, 2, 3, 4}, {3, 4, 5, 6}
Output: {1, 2}
```

---

### Q5. Symmetric Difference Between Two Sets

Take two sets as input and find all elements that are not common to both.

```
Input: {1, 2, 3, 4}, {3, 4, 5, 6}
Output: {1, 2, 5, 6}
```

---

### Q6. Check if One Set is a Subset of Another

Take two sets as input and check whether the first is a subset of the second.

```
Input: {1, 2}, {1, 2, 3, 4}
Output: True

Input: {1, 5}, {1, 2, 3, 4}
Output: False
```

---

### Q7. Check if Two Sets Are Disjoint

Take two sets as input and check whether they have no elements in common.

```
Input: {1, 2, 3}, {4, 5, 6}
Output: Disjoint

Input: {1, 2, 3}, {3, 4, 5}
Output: Not Disjoint
```

---

### Q8. Count Unique Elements in a List

Take a list as input and count how many unique elements it contains, using a set.

```
Input: [1, 2, 2, 3, 4, 4, 5]
Output: Unique elements = 5
```

---

### Q9. Check for Duplicate Elements in a List

Take a list as input and check whether it contains any duplicates, by comparing its length with the length of the set made from it.

```
Input: [1, 2, 3, 4]
Output: No Duplicates

Input: [1, 2, 2, 4]
Output: Has Duplicates
```

---

### Q10. Find Common Characters Between Two Strings

Take two strings as input and find the characters common to both, using sets.

```
Input: hello, world
Output: {'o', 'l'}
```

---

## Section B: Dictionary

### Q11. Word Frequency Counter

Take a sentence as input and count how many times each word appears, using a dictionary.

```
Input: the cat sat on the mat the cat ran
Output: {'the': 3, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 1, 'ran': 1}
```

---

### Q12. Count Character Frequency Using a Dictionary

Take a string as input and count the frequency of each character using a dictionary.

```
Input: banana
Output: {'b': 1, 'a': 3, 'n': 2}
```

---

### Q13. Find the Maximum Value in a Dictionary

Take a dictionary of items and their prices, and find the item with the highest price.

```
Input: {'apple': 50, 'banana': 20, 'mango': 80}
Output: Most expensive item: mango (80)
```

---

### Q14. Merge Two Dictionaries

Merge two dictionaries into one. If a key exists in both, add their values together.

```
Input: {'a': 10, 'b': 20}, {'b': 5, 'c': 15}
Output: {'a': 10, 'b': 25, 'c': 15}
```

---

### Q15. Invert a Dictionary (Swap Keys and Values)

Take a dictionary as input and create a new dictionary where keys become values and values become keys.

```
Input: {'a': 1, 'b': 2, 'c': 3}
Output: {1: 'a', 2: 'b', 3: 'c'}
```

---

### Q16. Sort a Dictionary by Value

Take a dictionary as input and print its items sorted by value in descending order.

```
Input: {'apple': 50, 'banana': 20, 'mango': 80}
Output: [('mango', 80), ('apple', 50), ('banana', 20)]
```

---

### Q17. Sum of All Values in a Dictionary

Take a dictionary of numeric values as input and find the sum of all its values.

```
Input: {'a': 10, 'b': 20, 'c': 30}
Output: Sum = 60
```

---

### Q18. Convert Two Lists into a Dictionary

Take two lists (keys and values) as input and combine them into a single dictionary using `zip()`.

```
Input: keys = ['name', 'age', 'city'], values = ['Nikhil', 30, 'Dehradun']
Output: {'name': 'Nikhil', 'age': 30, 'city': 'Dehradun'}
```

---

### Q19. Student Marks Lookup (Safe Access)

Build a dictionary of student names and marks. Take a student name as input and print their marks using `.get()` (print "Not Found" if the name does not exist).

```
Input: students = {'Raj': 85, 'Priya': 92}, query = 'Raj'
Output: Marks = 85

Input: students = {'Raj': 85, 'Priya': 92}, query = 'Amit'
Output: Not Found
```

---

### Q20. Remove a Key from a Dictionary Safely

Take a dictionary and a key as input, and remove that key if it exists (without raising an error if it does not).

```
Input: {'a': 1, 'b': 2}, key = 'b'
Output: {'a': 1}

Input: {'a': 1, 'b': 2}, key = 'z'
Output: {'a': 1, 'b': 2}
```

---

### Notes

- Every question requires the student to write the full program that produces the given Output for the given Input.
- Q1–Q5 (set operations) and Q11–Q14 (dictionary basics) are the most frequently repeated questions across exams and interviews — give them extra practice.
