# Copilot Agent Instructions: IPL EDA Project (SC2023)

Read this whole file first. Follow it exactly. Then start working.

## 0. Your first action

1. Save this file in the project folder as `COPILOT_INSTRUCTIONS.md` (if it is not already there).
2. Look at the project folder. `matches.csv` and `deliveries.csv` are already in it. Use them directly with `pd.read_csv('matches.csv')`. Do not download anything.
3. Open `pandas_dataframe.ipynb` (the reference notebook in this folder) and copy its **coding style** (see section 2).
4. Create the notebooks listed in section 3, one by one, in order. Run every cell so the outputs are visible. Fix errors before moving to the next notebook.

## 1. Project context

- Course: SC2023 Python for Data Science, B.Tech IT (Lateral Entry), Semester 3. Level: **beginner**.
- Dataset: IPL Complete Dataset 2008 to 2024 (Kaggle, by Patrick B, data from Cricsheet).
  - `matches.csv`: about 1,095 rows, 20 columns (one row per match).
  - `deliveries.csv`: about 260,000 rows, 17 columns (one row per ball).
  - Join key: `matches.id` = `deliveries.match_id`.
- Goal (one line, put it at the top of notebook 01): **"Which factors matter in winning an IPL match, and how has the game changed across seasons?"**
- No questions are given. We first explore the data, then **derive our own 5 questions from the patterns** we see (notebook 05).

## 2. Coding style (copy `pandas_dataframe.ipynb`)

The reference notebook is simple and step by step. Match it.

**Notebook layout**
- First cell (markdown): title, then a quote block like this:
  `> **Flow:** ... ` `> **Dataset:** ...` `> **Prerequisite:** previous notebook`, then `---`.
- Second cell: `## Import Libraries` then one code cell with imports and a print of versions.
- Then numbered sections: `## 1. Topic`, `## 2. Topic`, each starting with `---`.
- Last section: `## Quick Revision Table` (small table of the methods used in that notebook).

**Cell rules**
- One idea per code cell. Keep cells short.
- Every code cell starts with a one-line comment saying what it does, like `# isnull().sum() - count of missing values per column`.
- Put a short markdown cell before a new concept. Use small tables and `> **Tip:**` or `> **Common Confusion:**` notes, like the reference.
- Show the result by leaving the variable or expression on the last line (for example `df.head()`), as in the reference. Use `print('Label:', value)` for single numbers.
- Short variable names: `matches`, `deliveries`, `m`, `d`. Keep the same names in every notebook.
- After a cell that creates a helper column, drop it later with a "Cleanup" cell only if it is not needed again.

**Allowed (beginner level)**
- `pandas`, `numpy`, `matplotlib`, `seaborn`.
- `head`, `info`, `describe`, `isnull`, `value_counts`, `groupby`, `sort_values`, `rank`, `pivot_table`, `crosstab`, `apply` with `lambda`, `astype`, `rename`, `replace`, `map`, `merge`, `drop_duplicates`, `dropna`, `fillna`, filtering with `&`, `|`, `~`.
- Plain `for` loops only if really needed.

**Not allowed**
- No chi-square or any other statistical test (no scipy.stats).
- No machine learning, no sklearn, no logistic regression.
- No classes, no big custom functions, no one-line tricks that a beginner cannot read.
- No `inplace` surprises: write the result back clearly, for example `m = m.drop_duplicates()`.

**Charts**
- matplotlib or seaborn only. Every chart needs a title, axis labels and readable font size (`plt.figure(figsize=(8, 5))`).
- One chart = one message. Add a one-line markdown insight under every chart.
- Total across the project: about 8 to 10 main charts. Do not plot every column.

## 3. Notebooks to create (separate notebook for each step)

Create these in the project folder. Each notebook reads the output of the previous one.

### 01_data_exploration.ipynb
- Goal line. Load both files.
- `shape`, `head`, `tail`, `sample`, `info`, `describe`, `describe(include='all')`, `dtypes`, `columns`.
- `isnull().sum()` and missing percentage. `duplicated().sum()`.
- `nunique()` per column.
- A markdown table of **every column**: meaning, type (numeric / categorical / date / ID), and role (outcome or factor).
  - Outcome columns: `winner`, `result`, `result_margin`.
  - Factor columns: `toss_decision`, `venue`, `season`, `team1`, `team2`, etc.
- Notes in markdown on anything strange. Do not change the data here.

### 02_data_cleaning.ipynb
- Load raw files. Print shape before cleaning.
- Missing values: check `winner`, `city`, `player_of_match`, `result_margin`, `target_runs`. Decide `dropna` vs `fillna` for each and explain in markdown. Keep no-result and tie matches in a separate DataFrame if they are needed later.
- Duplicates: `drop_duplicates`.
- Data types: convert `date` to datetime with `pd.to_datetime`. Make `season` a clean year.
- Standardize team names with `replace`:
  - Delhi Daredevils to Delhi Capitals
  - Kings XI Punjab to Punjab Kings
  - Royal Challengers Bangalore to Royal Challengers Bengaluru
  - Rising Pune Supergiants / Rising Pune Supergiant to one name
  - Apply to `team1`, `team2`, `toss_winner`, `winner` in `matches`, and `batting_team`, `bowling_team` in `deliveries`.
- Standardize venue names (same stadium with different spellings) and fix city names.
- New columns (explain each in markdown):
  - `toss_win_match = (toss_winner == winner)`
  - `chasing_win` (True when the winner batted second, from `toss_decision` and `toss_winner`/`winner`)
  - In `deliveries`: `phase` = 'Powerplay' for overs 0 to 5, 'Middle' for 6 to 14, 'Death' for 15 to 19. First check whether `over` starts at 0 or 1 and say so.
- Print shape after cleaning. Show a before/after table of counts.
- Save: `matches_clean.csv` and `deliveries_clean.csv` (`index=False`).

### 03_univariate_analysis.ipynb
- Load clean files. Analyse **one column at a time**, important columns only.
- `matches`: `season` (matches per season), `toss_decision`, `winner`, `venue` (top 10), `result`, `result_margin` (histogram + boxplot + outliers).
- `deliveries`: `batsman_runs` (frequency of 0, 1, 2, 4, 6), `over` (average runs per over), `dismissal_kind`.
- Numeric: `describe`, histogram, boxplot, outlier check (IQR with simple code).
- Categorical: `value_counts`, `value_counts(normalize=True)`, bar chart, rare categories.
- Skip useless columns (`umpire1`, `umpire2`, `method`, `fielder`) except one line on why.
- Markdown insight after every chart.

### 04_bivariate_analysis.ipynb
- Compare **two columns at a time**, against the outcome.
- Categorical vs categorical: `pd.crosstab` and stacked bar (for example `toss_decision` vs `winner`, `toss_win_match` by `season`).
- Numeric vs categorical: `groupby().mean()` and boxplot (for example runs per over by `phase`, `result_margin` by `toss_decision`).
- Numeric vs numeric: scatter plot and `corr()` (for example first-innings score vs target/second-innings result margin).
- Time trends: average runs per match by `season`, toss-winner match win % by `season`.
- No statistical tests. Compare with percentages and charts only.
- Markdown insight after every chart. End with a list of "interesting patterns" to turn into questions.

### 05_questions_and_deep_analysis.ipynb
- Start with a markdown list of **exactly 5 questions** taken from the patterns found in notebook 04. For each: the question and why it is interesting. Suggested directions (change them if the data shows something better):
  1. Does winning the toss help win the match, season by season?
  2. At which venues do teams win more when chasing? (only venues with 15+ matches)
  3. Which teams are the most consistent across seasons? (std of season win %)
  4. Top 10 run scorers and top 10 wicket takers of all time. (for wickets, exclude run out, retired hurt, obstructing the field)
  5. How do runs in the powerplay compare with the last 5 overs, and has it changed over the years?
- One section per question: `groupby`, `pivot_table`, `sort_values`, `rank`, one chart, one plain-English answer.
- Mention the minimum sample size rule wherever percentages are used.

### 06_insights_and_conclusion.ipynb
- Mostly markdown. A short summary table: Question, Finding (with numbers), How strong, Limitation.
- Overall conclusion (5 to 8 lines).
- Limitations: small sample at some venues, team renames merged, no-result matches removed, etc.
- A short report outline: Problem, Dataset, Cleaning, EDA, Questions and Findings, Conclusion, Limitations.

## 4. Quality checks before you finish

- Every notebook runs top to bottom with **Restart and Run All** and no errors.
- Every notebook has the same header style, imports section, numbered sections and Quick Revision Table.
- Notebook 03 and 04 together have a sensible number of charts (not one per column).
- All numbers in markdown insights match the printed outputs.
- Files are named exactly as in section 3. Cleaned CSVs exist after notebook 02.
- If something in the data looks different from this file (column names, over numbering, season format), **trust the data**, note it in markdown, and continue.

## 5. How to report back

When finished, give a short list of: notebooks created, charts made, the 5 questions chosen, and any assumption you made.
