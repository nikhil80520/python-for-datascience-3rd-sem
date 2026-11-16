# Pandas Activity: HR Data Audit

## Stage 1: Data inspection

Look at the file before changing anything.

| # | Task | Technique |
|---|---|---|
| 1.1 | How many rows and columns are there? Look at the first 5, last 5 and 5 random rows. | `shape`, `head`, `tail`, `sample` |
| 1.2 | What is the data type of each column? Which columns have missing values? | `info()` |
| 1.3 | Summarize the numerical columns and the text columns. | `describe()`, `describe(include='object')` |
| 1.4 | Check the categories in `department`, `city`, `gender` and `grade`. How many unique values does each have? | `value_counts()`, `unique()`, `nunique()` |

**Question 1.5:** List **at least 4 things that look wrong** in this file before writing any cleaning code.

---

## Stage 2: Data cleaning

Fix the problems you found. Write a one-line reason for every decision.

| # | Problem | Task |
|---|---|---|
| 2.1 | Duplicate rows | Count them with `duplicated().sum()`, then remove with `drop_duplicates()`. Print the shape before and after. |
| 2.2 | Messy city names (extra spaces, different capitalisation) | Clean with `df['city'].str.strip().str.title()`. Check that `unique()` now shows only real cities. |
| 2.3 | Missing `age` | Fill with the median, or drop the rows. Justify. |
| 2.4 | Missing `salary` | Fill with the **median** or drop the rows. Explain why the mean is not a good choice here. |
| 2.5 | Missing `rating` | Choose fill or drop. Justify. |
| 2.6 | Missing `grade` | Fill with the most common value using `mode()[0]`. |
| 2.7 | An impossible age | Find it with a filter (for example, age above 70). Decide what to do and justify. |

**Data quality table (required):** fill this in as you go.

| Problem found | How many rows | What I did | Why |
|---|---|---|---|
| | | | |

---

## Stage 3: Data types

Convert each column to the most suitable type.

| # | Column | Convert | Hint |
|---|---|---|---|
| 3.1 | `department`, `city`, `gender`, `grade` | text to `category` | `astype('category')` |
| 3.2 | `age` | float to integer | `astype('int')`, only after filling the missing values |
| 3.3 | `remote` | Yes/No to True/False | `df['remote'] == 'Yes'` |
| 3.4 | `emp_id` | make it the index | `set_index('emp_id')` |
| 3.5 | `join_date` | extract the year as a number | `df['join_date'].str.split('-').apply(lambda x: int(x[0]))` |

**3.6 Memory check:** compare `df.memory_usage(deep=True).sum()` before and after converting to `category`. How much memory did you save?

**Optional extra:** try `pd.to_datetime(df['join_date'])` and compare it with your split method.

---

## Stage 4: Transformation

### 4A. Create new columns

| # | New column | How |
|---|---|---|
| 4.1 | `join_year` | Use the year you extracted in Stage 3 |
| 4.2 | `tenure_years` | `2025 - join_year` |
| 4.3 | `monthly_salary` | `df['salary'] / 12` |
| 4.4 | `salary_band` | Write a small function that returns `Low`, `Medium` or `High`, and use `apply`. Choose the cut points yourself and explain them. |
| 4.5 | `skill_count` | `df['skills'].str.split('\|').apply(len)` |
| 4.6 | `knows_python` | `df['skills'].str.contains('Python')` |
| 4.7 | `lead_skill` | `df['skills'].apply(lambda x: x.split('\|')[0])` |
| 4.8 | `salary_rank` | `df['salary'].rank(ascending=False)` |

### 4B. Filter and sort

Write one line of Pandas for each. Show the result and the number of rows.

| # | Query | Technique |
|---|---|---|
| 4.9 | Remote employees in IT with rating above 4 | `&` |
| 4.10 | Employees in Pune, Mumbai or Nagpur | `isin` |
| 4.11 | Salary between 50,000 and 80,000 | `between` |
| 4.12 | The 10 highest-paid employees | `sort_values(..., ascending=False).head(10)` |
| 4.13 | Employees who know both Python and SQL | `str.contains` with `&` |

---

## Stage 5: Meaningful insights

Now turn the clean data into answers. You will use one pattern again and again: **filter, then calculate**.

```python
df[df['department'] == 'IT']['salary'].median()
```

| # | Question | Hint |
|---|---|---|
| 5.1 | How many employees are in each department and each city? | `value_counts()` |
| 5.2 | What is the median salary of IT compared with Operations? | Filter, then `median()` |
| 5.3 | Which city has the highest median salary, and which the lowest? | Loop over `unique()` (see below) |
| 5.4 | Do remote employees get better ratings than non-remote employees? | Filter on `remote`, then compare `mean()` |
| 5.5 | Which skill is most common in the company? | Loop over a list of skills and count with `str.contains(...).sum()` |
| 5.6 | What share of employees have grade A? | `value_counts(normalize=True)` |

Example of a loop you can use for 5.3:

```python
for c in df['city'].unique():
    print(c, df[df['city'] == c]['salary'].median())
```
