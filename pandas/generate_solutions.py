import nbformat as nbf
from nbclient import NotebookClient
import os

def create_and_execute_solution(filename, title, set_letter, dataset_name, quick_ref_examples, q_data):
    nb = nbf.v4.new_notebook()

    header_md = f"""<div align="center">

# MIT Vishwaprayag University, Solapur

## B.Tech IT — Semester III

# Python for Data Science — Lab Test-2 |  SET {set_letter} (SOLUTIONS)

</div>

| | |
|:--|:--|
| **Total Marks** | 20 |
| **Time** | 60 Minutes |
| **Dataset** | `{dataset_name}` |

---"""

    cells = [
        nbf.v4.new_markdown_cell(header_md),
        nbf.v4.new_code_cell("""import numpy as np
import pandas as pd

pd.set_option("display.max_columns", None)"""),
        
        # Q1
        nbf.v4.new_markdown_cell(q_data['q1_text']),
        nbf.v4.new_code_cell(q_data['q1_a']),
        nbf.v4.new_code_cell(q_data['q1_b']),
        nbf.v4.new_code_cell(q_data['q1_c']),
        
        # Q2
        nbf.v4.new_markdown_cell(q_data['q2_text']),
        nbf.v4.new_code_cell(q_data['q2_a']),
        nbf.v4.new_code_cell(q_data['q2_b']),
        nbf.v4.new_code_cell(q_data['q2_c']),
        nbf.v4.new_markdown_cell(q_data['q2_d']),
        
        # Q3
        nbf.v4.new_markdown_cell(q_data['q3_text']),
        nbf.v4.new_code_cell(q_data['q3_a']),
        nbf.v4.new_code_cell(q_data['q3_b']),
        nbf.v4.new_code_cell(q_data['q3_c']),
        
        # Q4
        nbf.v4.new_markdown_cell(q_data['q4_text']),
        nbf.v4.new_code_cell(q_data['q4_a']),
        nbf.v4.new_code_cell(q_data['q4_b']),
        nbf.v4.new_code_cell(q_data['q4_c']),
        
        # Q5
        nbf.v4.new_markdown_cell(q_data['q5_text']),
        nbf.v4.new_code_cell(q_data['q5_a']),
        nbf.v4.new_code_cell(q_data['q5_b']),
        
        nbf.v4.new_markdown_cell("---\n### End of Solutions")
    ]

    nb.cells = cells
    
    # Execute notebook
    client = NotebookClient(nb, timeout=600, kernel_name='python3', resources={'metadata': {'path': 'pandas/'}})
    client.execute()

    filepath = os.path.join('pandas', filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print(f"Successfully generated and executed {filepath}")

# ==================== DATA FOR SET B ====================
q_data_b = {
    'q1_text': """### Q1. Load and Explore the Data
**[4 Marks]** · *Coding*

Load `customer_orders.csv` into a DataFrame `df`.""",
    'q1_a': """# (a) Load file, print rows and columns count, and print column names
df = pd.read_csv('customer_orders.csv')
print(f"Dataset has {df.shape[0]} rows and {df.shape[1]} columns.")
print("Column names:", list(df.columns))""",
    'q1_b': """# (b) First 5 rows, last 4 rows, 5 random rows, and info()
print("--- First 5 rows ---")
display(df.head(5))

print("\\n--- Last 4 rows ---")
display(df.tail(4))

print("\\n--- 5 Random rows ---")
display(df.sample(5, random_state=42))

print("\\n--- DataFrame Info ---")
df.info()""",
    'q1_c': """# (c) Set order_id as index and check unique values
df = df.set_index('order_id')
print("Unique categories per column:")
print(df[['category', 'city', 'gender']].nunique())
print("\\nFirst 3 rows:")
display(df.head(3))""",

    'q2_text': """### Q2. Clean the Text, Remove Duplicates and Fix Wrong Values
**[4 Marks]** · *Coding + Written*""",
    'q2_a': """# (a) Strip whitespace and convert to Title Case
df['city'] = df['city'].str.strip().str.title()
df['customer_name'] = df['customer_name'].str.strip().str.title()
print("Clean unique cities:", df['city'].unique())""",
    'q2_b': """# (b) Count exact duplicates and remove them
print("Duplicate rows count:", df.duplicated().sum())
print("Shape before removing duplicates:", df.shape)
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)""",
    'q2_c': """# (c) Filter impossible age (> 70) and remove
print("Impossible age records:")
display(df[df['age'] > 70])
df = df[df['age'] <= 70]
print("Shape after removing invalid age record:", df.shape)""",
    'q2_d': """_Written answer (part d):_

Duplicate rows artificially inflate the frequency and weights of specific records. Removing duplicates first ensures that summary statistics (like median, mean, and mode) used for imputation accurately reflect the true customer distribution without bias.""",

    'q3_text': """### Q3. Handle the Missing Values
**[4 Marks]** · *Coding*""",
    'q3_a': """# (a) Check missing values per column and view rows with missing age
print("Missing values per column:\\n", df.isnull().sum())
print("\\nRows with missing age:")
display(df[df['age'].isnull()].head())""",
    'q3_b': """# (b) Impute missing values
# Age with median
df['age'] = df['age'].fillna(df['age'].median())

# Order amount with median (preferred over mean because extreme outliers like 950,000 distort the mean)
df['order_amount'] = df['order_amount'].fillna(df['order_amount'].median())

# Tier with mode (most frequent categorical value)
df['tier'] = df['tier'].fillna(df['tier'].mode()[0])""",
    'q3_c': """# (c) Convert age to int and check missing counts
df['age'] = df['age'].astype(int)
print("Missing values in age and order_amount:\\n", df[['age', 'order_amount']].isnull().sum())""",

    'q4_text': """### Q4. Filter, Create a Column and Sort
**[4 Marks]** · *Coding*""",
    'q4_a': """# (a) Filter category == 'Electronics' and rating >= 4.0
elec_rating = df[(df['category'] == 'Electronics') & (df['rating'] >= 4.0)]
print("Total matching orders:", len(elec_rating))
display(elec_rating[['customer_name', 'category', 'order_amount', 'rating']].head())""",
    'q4_b': """# (b) Create amount_tier column using function and .apply()
def get_amount_tier(val):
    if val < 15000:
        return 'Low'
    elif val <= 50000:
        return 'Medium'
    return 'High'

df['amount_tier'] = df['order_amount'].apply(get_amount_tier)
display(df[['customer_name', 'order_amount', 'amount_tier']].head(5))""",
    'q4_c': """# (c) Sort by order_amount descending and filter cities with isin()
print("Top 5 highest order amounts:")
display(df.sort_values('order_amount', ascending=False)[['customer_name', 'category', 'order_amount']].head(5))

print("\\nOrders from Pune, Mumbai, or Nagpur:")
display(df[df['city'].isin(['Pune', 'Mumbai', 'Nagpur'])].head())""",

    'q5_text': """### Q5. Summary Insights and Interpretation
**[4 Marks]** · *Coding*""",
    'q5_a': """# (a) Category counts, city counts, and Gold tier share
print("--- Category Counts ---")
print(df['category'].value_counts())
print("\\n--- City Counts ---")
print(df['city'].value_counts())

gold_share = df['tier'].value_counts(normalize=True).get('Gold', 0)
print(f"\\nPercentage of Gold tier orders: {gold_share * 100:.2f}%")""",
    'q5_b': """# (b) Median order_amount comparison and delivery rating comparison
elec_med = df[df['category'] == 'Electronics']['order_amount'].median()
groc_med = df[df['category'] == 'Grocery']['order_amount'].median()
print(f"Median Order Amount - Electronics: {elec_med}")
print(f"Median Order Amount - Grocery: {groc_med}")

express_rating = df[df['express_delivery'] == 'Yes']['rating'].mean()
standard_rating = df[df['express_delivery'] == 'No']['rating'].mean()
print(f"\\nAverage Rating - Express Delivery: {express_rating:.2f}")
print(f"Average Rating - Standard Delivery: {standard_rating:.2f}")"""
}

# ==================== DATA FOR SET C ====================
q_data_c = {
    'q1_text': """### Q1. Load and Explore the Data
**[4 Marks]** · *Coding*

Load `student_records.csv` into a DataFrame `df`.""",
    'q1_a': """# (a) Load file, print rows and columns count, and print column names
df = pd.read_csv('student_records.csv')
print(f"Dataset has {df.shape[0]} rows and {df.shape[1]} columns.")
print("Column names:", list(df.columns))""",
    'q1_b': """# (b) First 5 rows, last 4 rows, 5 random rows, and info()
print("--- First 5 rows ---")
display(df.head(5))

print("\\n--- Last 4 rows ---")
display(df.tail(4))

print("\\n--- 5 Random rows ---")
display(df.sample(5, random_state=42))

print("\\n--- DataFrame Info ---")
df.info()""",
    'q1_c': """# (c) Set student_id as index and check unique values
df = df.set_index('student_id')
print("Unique categories per column:")
print(df[['branch', 'city', 'gender']].nunique())
print("\\nFirst 3 rows:")
display(df.head(3))""",

    'q2_text': """### Q2. Clean the Text, Remove Duplicates and Fix Wrong Values
**[4 Marks]** · *Coding + Written*""",
    'q2_a': """# (a) Strip whitespace and convert to Title Case
df['city'] = df['city'].str.strip().str.title()
df['name'] = df['name'].str.strip().str.title()
print("Clean unique cities:", df['city'].unique())""",
    'q2_b': """# (b) Count exact duplicates and remove them
print("Duplicate rows count:", df.duplicated().sum())
print("Shape before removing duplicates:", df.shape)
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)""",
    'q2_c': """# (c) Filter impossible age (> 50) and remove
print("Impossible student age records:")
display(df[df['age'] > 50])
df = df[df['age'] <= 50]
print("Shape after removing invalid age record:", df.shape)""",
    'q2_d': """_Written answer (part d):_

Duplicate rows artificially skew the distributions of grades, scores, and attendance. Removing duplicates prior to imputation guarantees that median, mean, and mode reflect authentic student achievements rather than duplicate records.""",

    'q3_text': """### Q3. Handle the Missing Values
**[4 Marks]** · *Coding*""",
    'q3_a': """# (a) Check missing values per column and view rows with missing age
print("Missing values per column:\\n", df.isnull().sum())
print("\\nRows with missing age:")
display(df[df['age'].isnull()].head())""",
    'q3_b': """# (b) Impute missing values
# Age with median
df['age'] = df['age'].fillna(df['age'].median())

# Exam score with median (preferred over mean because extreme outliers like 980 distort the mean)
df['exam_score'] = df['exam_score'].fillna(df['exam_score'].median())

# Grade with mode (most frequent categorical value)
df['grade'] = df['grade'].fillna(df['grade'].mode()[0])""",
    'q3_c': """# (c) Convert age to int and check missing counts
df['age'] = df['age'].astype(int)
print("Missing values in age and exam_score:\\n", df[['age', 'exam_score']].isnull().sum())""",

    'q4_text': """### Q4. Filter, Create a Column and Sort
**[4 Marks]** · *Coding*""",
    'q4_a': """# (a) Filter branch == 'Computer' and cgpa >= 8.0
comp_cgpa = df[(df['branch'] == 'Computer') & (df['cgpa'] >= 8.0)]
print("Total matching students:", len(comp_cgpa))
display(comp_cgpa[['name', 'branch', 'exam_score', 'cgpa']].head())""",
    'q4_b': """# (b) Create performance_tier column using function and .apply()
def get_performance_tier(val):
    if val < 50:
        return 'Low'
    elif val <= 75:
        return 'Medium'
    return 'High'

df['performance_tier'] = df['exam_score'].apply(get_performance_tier)
display(df[['name', 'exam_score', 'performance_tier']].head(5))""",
    'q4_c': """# (c) Sort by exam_score descending and filter cities with isin()
print("Top 5 highest exam scores:")
display(df.sort_values('exam_score', ascending=False)[['name', 'branch', 'exam_score']].head(5))

print("\\nStudents from Pune, Mumbai, or Nagpur:")
display(df[df['city'].isin(['Pune', 'Mumbai', 'Nagpur'])].head())""",

    'q5_text': """### Q5. Summary Insights and Interpretation
**[4 Marks]** · *Coding*""",
    'q5_a': """# (a) Branch counts, city counts, and Grade A share
print("--- Branch Counts ---")
print(df['branch'].value_counts())
print("\\n--- City Counts ---")
print(df['city'].value_counts())

grade_a_share = df['grade'].value_counts(normalize=True).get('A', 0)
print(f"\\nPercentage of Grade A students: {grade_a_share * 100:.2f}%")""",
    'q5_b': """# (b) Median exam_score comparison and hostel resident CGPA comparison
comp_med = df[df['branch'] == 'Computer']['exam_score'].median()
mech_med = df[df['branch'] == 'Mechanical']['exam_score'].median()
print(f"Median Exam Score - Computer: {comp_med}")
print(f"Median Exam Score - Mechanical: {mech_med}")

hostel_cgpa = df[df['hostel'] == 'Yes']['cgpa'].mean()
dayscholar_cgpa = df[df['hostel'] == 'No']['cgpa'].mean()
print(f"\\nAverage CGPA - Hostel Residents: {hostel_cgpa:.2f}")
print(f"Average CGPA - Day Scholars: {dayscholar_cgpa:.2f}")"""
}

# Run execution for Set B
create_and_execute_solution('EDA_Test-3_Set_B_Solution.ipynb', 'Python for Data Science — Lab Test-2 |  SET B (SOLUTIONS)', 'B', 'customer_orders.csv', None, q_data_b)

# Run execution for Set C
create_and_execute_solution('EDA_Test-3_Set_C_Solution.ipynb', 'Python for Data Science — Lab Test-2 |  SET C (SOLUTIONS)', 'C', 'student_records.csv', None, q_data_c)

