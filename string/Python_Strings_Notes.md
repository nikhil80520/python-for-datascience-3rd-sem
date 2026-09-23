# Python Strings

*Lecture Notes — Session 3*

---

## 1. What is a String?

A string is a sequence of characters used to represent text.

In Python, a string is defined as a sequence of Unicode characters.

### ASCII vs Unicode

- ASCII: an older 8-bit standard, limited to 256 characters; supports only English characters.
- Unicode: a 16-bit standard, supporting 2^16 combinations; covers characters from all world languages as well as emojis.
- Python uses Unicode, which is why it can natively handle text in any language.

---

## 2. Creating Strings

- Single quotes `' ... '` — used for normal text.
- Double quotes `" ... "` — used when the text itself contains an apostrophe, e.g. `"It's raining outside"`.
- Triple quotes `''' ... '''` or `""" ... """` — used for multi-line strings such as paragraphs or docstrings.
- The `str()` function — converts a value of another type into a string.

```python
s1 = 'Hello'
s2 = "It's raining outside"
s3 = '''This is
a multi-line string'''
s4 = str(123)          # '123'
```

---

## 3. Indexing

Each character in a string has a fixed position called an index.

- Positive indexing: runs left to right, starting at 0.
- Negative indexing: runs right to left, starting at -1.

```python
s = 'Hello'
print(s[0])     # 'H'  (first character)
print(s[4])     # 'o'  (last character)
print(s[-1])    # 'o'  (last character, negative index)
print(s[-5])    # 'H'  (first character, negative index)
```

---

## 4. Slicing

Slicing extracts a portion (sub-string) of a string.

**Syntax:** `s[start : stop : step]`

- The stop index is always excluded — slicing runs up to (stop - 1).
- If step is negative, the start index must be greater than the stop index.

```python
s = 'Programming'

s[0:4]      # 'Prog'   -> indices 0,1,2,3
s[3:]       # 'gramming'  -> index 3 to end
s[:4]       # 'Prog'   -> start to index 3
s[:]        # full copy of the string
s[::-1]     # 'gnimmargorP'  -> reverses the string
```

---

## 5. Immutability

Strings in Python are immutable — once created, their contents cannot be changed.

- Attempting `s[0] = 'X'` raises a `TypeError`.
- String methods (e.g. `upper()`, `replace()`) do not modify the original string; they return a new string.
- To "change" a string, the variable must be reassigned to a new string.

```python
s = 'hello'
s[0] = 'H'          # TypeError: 'str' object does not support
                    # item assignment

s.upper()           # returns 'HELLO', but s is still 'hello'
s = s.upper()       # s is now reassigned to 'HELLO'
```

### Deletion

- `del s` — deletes the entire string variable from memory.
- `del s[0]` or `del s[0:2]` — raises an error, since individual characters or slices of an immutable string cannot be deleted.

---

## 6. Operators on Strings

### 6.1 Arithmetic Operators

- `+` (Concatenation) — joins two strings.
- `*` (Repetition) — repeats a string a given number of times.
- The operators `-`, `/`, and `%` are not defined for strings.

```python
"Delhi" + "Mumbai"     # 'DelhiMumbai'
"Delhi" * 3              # 'DelhiDelhiDelhi'
```

### 6.2 Relational Operators (`>`, `<`, `==`, `!=`)

Strings are compared lexicographically, using the Unicode value of each character.

- `"Mumbai" > "Pune"` returns `False`, because 'M' comes before 'P' in dictionary order.
- Uppercase letters have smaller Unicode values than lowercase letters, so `"Pune" > "pune"` returns `False`.

### 6.3 Logical Operators (`and`, `or`, `not`)

A non-empty string is treated as `True`; an empty string `""` is treated as `False`.

```python
"Hello" and "World"     # 'World'
"Hello" or "World"      # 'Hello'
```

### 6.4 Membership Operators (`in`, `not in`)

Checks whether a sub-string is present within a string. This check is case-sensitive.

```python
"D" in "Delhi"        # True
```

---

## 7. String Methods and Functions

### 7.1 General Functions

- `len(s)` — returns the total number of characters.
- `max(s)` / `min(s)` — returns the character with the highest / lowest Unicode value.
- `sorted(s)` — returns a sorted list of characters (use `sorted(s, reverse=True)` for descending order).

### 7.2 Case and Formatting Methods

| Method | Description |
|---|---|
| `capitalize()` | Converts only the first letter of the string to uppercase. |
| `title()` | Converts the first letter of every word to uppercase. |
| `upper()` / `lower()` | Converts all characters to uppercase / lowercase. |
| `swapcase()` | Converts uppercase characters to lowercase and vice versa. |

### 7.3 Search and Count Methods

| Method | Description |
|---|---|
| `count(sub)` | Returns the number of times `sub` occurs in the string. |
| `find(sub)` | Returns the first index of `sub`; returns -1 if not found. |
| `index(sub)` | Same as `find()`, but raises a `ValueError` if not found. |

### 7.4 Verification Methods (return True / False)

| Method | Description |
|---|---|
| `startswith()` / `endswith()` | Checks whether the string starts / ends with the given value. |
| `isalnum()` | True if the string contains only letters and digits. |
| `isalpha()` | True if the string contains only letters. |
| `isdigit()` | True if the string contains only digits. |
| `isidentifier()` | True if the string is a valid Python identifier (variable name). |

### 7.5 Split, Join, Replace, and Strip

| Method | Description |
|---|---|
| `split()` | Splits a string into a list of words (default separator is whitespace). |
| `join()` | Joins the elements of a list into a single string. |
| `replace(old, new)` | Replaces occurrences of a sub-string with a new value. |
| `strip()` | Removes leading and trailing whitespace from a string. |
| `format()` | Used for dynamic string formatting, e.g. `"Hello {}!".format(name)`. |

```python
s = 'Python is powerful'

s.split()                    # ['Python', 'is', 'powerful']
'apple,banana'.split(',')    # ['apple', 'banana']

' '.join(['Python','is','fun'])   # 'Python is fun'

s.replace('powerful', 'awesome')  # 'Python is awesome'

'   Hello   '.strip()        # 'Hello'
```

---

*End of Notes*
