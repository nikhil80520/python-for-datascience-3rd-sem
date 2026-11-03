# Pandas: Series vs DataFrame - Complete Comparison

> **One-line difference:** In Series, the method works directly. In DataFrame, you must specify **which column** (`by`, `subset`, `columns`) or **which direction** (`axis`).

---

## 1. Structure

| Feature | Series | DataFrame |
|---|---|---|
| Dimensions | **1D** (single column) | **2D** (table with rows & columns) |
| Think of it as | One column of Excel | Entire Excel sheet |
| Created from dict | Keys become **index** | Keys become **column names** |
| `type()` | `pandas.core.series.Series` | `pandas.core.frame.DataFrame` |

---

## 2. Attributes (no parentheses)

| What you want | Series | DataFrame | Difference |
|---|---|---|---|
| Total elements | `s.size` | `df.shape` returns `(rows, cols)` | Series: single number. DataFrame: tuple |
| Data type | `s.dtype` | `df.dtypes` | Series: one type. DataFrame: type **per column** (returns Series) |
| Row labels | `s.index` | `df.index` | Same |
| Name / Column names | `s.name` | `df.columns` | Series: one name. DataFrame: list of column names |
| Underlying array | `s.values` returns 1D | `df.values` returns **2D** | Series: 1D NumPy array. DataFrame: 2D NumPy array |
| Quick NaN check | `s.hasnans` returns `True/False` | Not available | Use `df.isnull().any()` instead |

---

## 3. Creation

| Method | Series | DataFrame |
|---|---|---|
| From list | `pd.Series([1, 2, 3])` | `pd.DataFrame([[1,2], [3,4]], columns=['A','B'])` |
| From dict | `pd.Series({'a': 1, 'b': 2})` | `pd.DataFrame({'A': [1,2], 'B': [3,4]})` |
| From CSV | `pd.read_csv('f.csv').squeeze("columns")` | `pd.read_csv('f.csv')` |
| Custom index | `pd.Series(data, index=[...])` | `pd.DataFrame(data, index=[...], columns=[...])` |
| Named | `pd.Series(data, name='marks')` | Columns are the names |

---

## 4. Exploration / Preview

| Function | Series | DataFrame | Difference |
|---|---|---|---|
| `head(n)` | First `n` values | First `n` rows | Same behavior |
| `tail(n)` | Last `n` values | Last `n` rows | Same behavior |
| `sample(n)` | Random `n` values | Random `n` rows | Same behavior |
| `describe()` | Summary of one column | Summary of **all numeric** columns | `include='all'` for categorical too |
| `info()` | Rarely used | **Most useful first step** | Shows non-null count, dtype, memory per column |
| `isnull().sum()` | One number | Count **per column** | DataFrame returns a Series |
| `duplicated().sum()` | Repeated values | Repeated **entire rows** | Different granularity |

---

## 5. The `axis` Parameter

| | Series | DataFrame |
|---|---|---|
| Available? | No (only 1D) | Yes |
| `axis=0` (default) | -- | Operate on each **column** (top to bottom) |
| `axis=1` | -- | Operate on each **row** (left to right) |

```python
# Series - no axis needed
s.sum()

# DataFrame - must specify direction
df.sum()          # axis=0: sum of each column
df.sum(axis=1)    # axis=1: sum across each row
```

---

## 6. Indexing & Selection

| Operation | Series | DataFrame |
|---|---|---|
| Position-based | `s.iloc[0]` | `df.iloc[0]` returns entire row as Series |
| Label-based | `s.loc['Maths']` | `df.loc[0]` returns row by index label |
| Slicing (position) | `s.iloc[1:3]` (end excluded) | `df.iloc[0:5]` (end excluded) |
| Slicing (label) | `s.loc['A':'C']` (end **included**) | `df.loc[0:4]` (end **included**) |
| Fancy indexing | `s.iloc[[0, 2, 4]]` | `df.iloc[[0, 2, 4]]` |
| **2D access** | Not possible | `df.iloc[rows, cols]`, `df.loc[rows, cols]` |
| Select by name | -- | `df['col']` returns Series, `df[['c1','c2']]` returns DataFrame |

---

## 7. Filtering (Boolean Indexing)

| Aspect | Series | DataFrame |
|---|---|---|
| Single condition | `s[s > 50]` | `df[df['salary'] > 80000]` |
| Multiple conditions | `s[(s > 30) & (s < 90)]` | `df[(df['age'] > 25) & (df['salary'] > 50000)]` |
| Operators | `&` (AND), `\|` (OR), `~` (NOT) | Same -- `&`, `\|`, `~` |
| Parentheses rule | Each condition in `()` | Same -- each condition in `()` |
| Don't use | `and`, `or`, `not` | Same -- don't use Python keywords |
| String filtering | `s.str.contains('Java')` | `df[df['skills'].str.contains('Java')]` |

---

## 8. Editing

| Operation | Series | DataFrame |
|---|---|---|
| Update single value | `s['Maths'] = 95` | `df.loc[0, 'salary'] = 80000` |
| Add new entry | `s['SST'] = 90` | `df['new_col'] = value` (new **column**) |
| Multiple update | `s[['A','B']] = [10, 20]` | `df.loc[0:2, 'salary'] = [80000, 90000, 70000]` |
| Broadcasting | `s + 5`, `s * 1.1` | `df['salary'] + 5000` |

---

## 9. Sorting

| Method | Series | DataFrame | Key Difference |
|---|---|---|---|
| `sort_values()` | `s.sort_values()` | `df.sort_values('col')` | DataFrame **must** specify `by=` column |
| Multi-column sort | Not possible | `df.sort_values(['c1','c2'], ascending=[T,F])` | DataFrame-only |
| `sort_index()` | `s.sort_index()` | `df.sort_index()` | Same |
| `na_position` | `s.sort_values(na_position='first')` | `df.sort_values('col', na_position='first')` | Same parameter |
| `inplace` | `s.sort_values(inplace=True)` | `df.sort_values('col', inplace=True)` | Same parameter |

---

## 10. Counting & Ranking

| Method | Series | DataFrame | Difference |
|---|---|---|---|
| `value_counts()` | Frequency of each item | Frequency of each **entire row** | Practically always used on column (Series) |
| `value_counts(normalize=True)` | Percentage | Same | Same |
| `rank()` | `s.rank()` | `df['col'].rank()` | Works on column (Series), store as new column |

---

## 11. Math & Statistics

| Method | Series | DataFrame |
|---|---|---|
| `sum()` | One number | Per column (or per row with `axis=1`) |
| `mean()` | One number | Per column |
| `median()` | One number | Per column |
| `std()` | One number | Per column |
| `min()`, `max()` | One number | Per column |
| `count()` | Non-NaN count (one number) | Non-NaN count **per column** |
| `s.count()` vs `s.size` | `count` skips NaN, `size` includes | Same logic, but `df.shape` for total |

---

## 12. Important Methods

| Method | Series | DataFrame | Difference |
|---|---|---|---|
| `astype()` | `s.astype('float')` | `df['col'].astype('category')` | Applied on column (Series) |
| `between()` | Yes: `s.between(30, 80)` | Not on DataFrame | Series-only, use on `df['col']` |
| `clip()` | Yes: `s.clip(10, 90)` | Not on DataFrame | Series-only, use on `df['col']` |
| `isin()` | Yes: `s.isin([1, 2, 3])` | Not on DataFrame | Series-only, use on `df['col']` |
| `apply()` | Each **element** | `axis=0`: each column, `axis=1`: each **row** | `axis=1` gives row as Series (multi-column access) |
| `unique()` | Yes: Array of distinct values | Not on DataFrame | Use `df['col'].unique()` |
| `nunique()` | Count of distinct values | Count **per column** | DataFrame returns a Series |
| `.str` methods | Yes: `s.str.upper()` | Not on DataFrame | Use `df['col'].str.upper()` |

---

## 13. Missing Values (NaN)

| Method | Series | DataFrame | Difference |
|---|---|---|---|
| `isnull()` | Boolean Series | Boolean DataFrame | Same logic, different shape |
| `isnull().sum()` | One number | Count **per column** | DataFrame returns Series |
| `isnull().any()` | `True/False` | `True/False` **per column** | Use this instead of `hasnans` |
| `hasnans` | Yes: `True/False` | Not available | Series-only attribute |
| `dropna()` | Remove NaN entries | Remove rows with NaN | Same |
| `dropna(how='all')` | -- | Only if **entire row** is NaN | DataFrame-only parameter |
| `dropna(subset=[...])` | -- | Check only specific columns | DataFrame-only parameter |
| `fillna(value)` | `s.fillna(0)` | `df['col'].fillna(0)` | Same, usually on column |
| `fillna(s.mean())` | Fill with mean | `df['col'].fillna(df['col'].mean())` | Same logic |
| `ffill()` | Yes: Forward fill | Yes: Forward fill | Same (Pandas 2.0+) |
| `bfill()` | Yes: Backward fill | Yes: Backward fill | Same (Pandas 2.0+) |

> **Warning:** `fillna(method='ffill')` is **deprecated**. Use `ffill()` and `bfill()` directly.

---

## 14. Duplicates

| Method | Series | DataFrame | Difference |
|---|---|---|---|
| `duplicated()` | Repeated values | Repeated **entire rows** | Different granularity |
| `duplicated(keep='first')` | Same | Same | `'first'`, `'last'`, `False` |
| `drop_duplicates()` | Remove duplicate values | Remove duplicate rows | Same |
| `drop_duplicates(subset=[...])` | -- | Check only specific columns | DataFrame-only parameter |

---

## 15. Index Operations

| Method | Series | DataFrame | Difference |
|---|---|---|---|
| `sort_index()` | Yes | Yes | Same |
| `set_index('col')` | Not possible | Yes: Makes a column the index | DataFrame-only (Series has no columns) |
| `reset_index()` | Series becomes **DataFrame** | DataFrame stays DataFrame | Series changes type! |
| `reset_index(drop=True)` | Stays Series, index = 0,1,2... | Same, index = 0,1,2... | Same |
| `rename()` | `s.rename({'old': 'new'})` (index) | `df.rename(columns={...})` or `df.rename(index={...})` | DataFrame needs `columns=` or `index=` |
| `rename('name')` | Rename Series name | -- | Series-only |

---

## 16. Dropping

| Method | Series | DataFrame |
|---|---|---|
| Drop by label | `s.drop('Maths')` | `df.drop(index=[0, 1])` |
| Drop columns | -- | `df.drop(columns=['col1', 'col2'])` |

---

## 17. `apply()` Deep Comparison

| | Series | DataFrame `axis=0` | DataFrame `axis=1` |
|---|---|---|---|
| Function receives | Each **element** | Each **column** (as Series) | Each **row** (as Series) |
| Use case | Transform values | Column-level aggregation | Row-level computation |
| Multi-column access | Not possible | One column at a time | Yes: `row['col1']`, `row['col2']` |

```python
# Series: each element
s.apply(lambda x: x.upper())

# DataFrame axis=0: each column
df[['age','salary']].apply(lambda col: col.max() - col.min())

# DataFrame axis=1: each row (most useful!)
df.apply(lambda row: f"{row['name']} - {row['dept']}", axis=1)
```

---

## 18. Summary: Where Methods Live

### Works on Both (but may need extra parameters on DataFrame)

| Method | Extra param on DataFrame |
|---|---|
| `head()`, `tail()`, `sample()` | None |
| `describe()` | `include='all'` for categorical |
| `value_counts()` | None (but practically used on column) |
| `sort_values()` | `by='column'` **(required)** |
| `sort_index()` | None |
| `rank()` | None (used on column) |
| `isnull()`, `notnull()` | None |
| `dropna()` | `how=`, `subset=` |
| `fillna()`, `ffill()`, `bfill()` | None |
| `duplicated()`, `drop_duplicates()` | `subset=` |
| `drop()` | `columns=` |
| `rename()` | `columns=`, `index=` |
| `apply()` | `axis=` |
| `astype()` | None (used on column) |
| `reset_index()` | None |

### Series-Only

| Method | Purpose |
|---|---|
| `unique()` | Array of distinct values |
| `hasnans` | Quick True/False NaN check |
| `between(low, high)` | Range check |
| `isin([values])` | Membership check |
| `clip(lower, upper)` | Clamp values within range |
| `.str` accessor | String operations (`.str.upper()`, `.str.contains()`, etc.) |

### DataFrame-Only

| Feature | Purpose |
|---|---|
| `shape` | `(rows, columns)` tuple |
| `columns` | Column names |
| `info()` | Structure overview (dtype, non-null, memory) |
| `set_index('col')` | Make a column the index |
| `axis=` parameter | Specify direction (0=column, 1=row) |
| `by=` in `sort_values()` | Which column to sort by |
| `subset=` in `dropna()` / `drop_duplicates()` | Which columns to check |
| `how=` in `dropna()` | `'any'` or `'all'` |
| Multi-column sorting | `sort_values(['c1','c2'])` |
| `apply(axis=1)` | Row-wise function with multi-column access |
| 2D indexing | `df.iloc[r, c]`, `df.loc[r, c]` |
| `drop(columns=[...])` | Remove columns |

---

> **Golden Rule:** `df['column']` always returns a **Series**, so every Series method works there.  
> That's why learning Series first makes DataFrame easy!
