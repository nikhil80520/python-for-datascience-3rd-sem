---
name: ipl-eda-project
description: Follow the repository's beginner-friendly pandas IPL analysis workflow, notebook structure, and validation rules.
---

# IPL Pandas Project Workflow

Use this skill when creating or updating the IPL exploratory data analysis notebooks in this repository.

## Before editing

1. Read the root `COPILOT_INSTRUCTIONS.md`; it is the authoritative task specification.
2. Read `pandas/pandas_dataframe.ipynb` for the project's teaching style.
3. Use the existing root-level `matches.csv` and `deliveries.csv`. Do not download or replace the data.
4. Inspect the source columns and values before making assumptions. In particular, verify date/season formats, missing data, match outcomes, and over numbering.

## Project flow

Create and work through the notebooks in order so later steps use earlier outputs:

1. `01_data_exploration.ipynb` — inspect the raw tables and document every source column without changing data.
2. `02_data_cleaning.ipynb` — explain missing-value choices, standardize names and types, create analysis columns, and write `matches_clean.csv` and `deliveries_clean.csv`.
3. `03_univariate_analysis.ipynb` — describe important columns one at a time and identify distributions and outliers.
4. `04_bivariate_analysis.ipynb` — compare factors and outcomes, record patterns, and use those patterns to motivate questions.
5. `05_questions_and_deep_analysis.ipynb` — answer exactly five data-motivated questions with readable groupby/pivot/rank analyses.
6. `06_insights_and_conclusion.ipynb` — summarize numerical findings, strength, limitations, and a short report outline.

Keep raw files unchanged. Keep ties and no-result matches identifiable and exclude them explicitly where a decisive winner is required. State sample-size rules whenever reporting percentages. Do not silently fill outcome values or treat missing values as zeros.

## Notebook conventions

- Start with a markdown title and `Flow`, `Dataset`, and `Prerequisite` blockquote lines.
- Follow with an `Import Libraries` heading and a version-printing code cell.
- Use numbered sections separated by `---`; end with a `Quick Revision Table`.
- Keep one idea per code cell. Begin each code cell with a short comment describing its operation.
- Introduce concepts with brief markdown, then display results directly or label scalar results with `print`.
- Use consistent beginner-friendly names: `matches`, `deliveries`, `m`, and `d`.
- Prefer explicit assignments over `inplace=True`; remove helper columns only when no longer needed.
- Put a short plain-English insight after each chart. Include a title, axis labels, and readable sizing.

## Scope and dependencies

Use beginner-level pandas operations and matplotlib/seaborn charts. Avoid statistical tests, machine learning, classes, complicated helper functions, and clever one-line expressions. Keep plots selective rather than charting every column.

## Completion checks

- Execute each notebook from top to bottom after editing it; resolve execution errors before moving on.
- Confirm saved notebooks contain cell outputs and that each cleaned CSV is produced by notebook 02.
- Check that notebook 05 contains exactly five questions, and that reported values in notebook 06 match the computed results.
- Review chart count and markdown insights against the root instructions.
