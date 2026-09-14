---
name: Python Topic Structure
description: "Use when creating or modifying Python practice problems, topic folders, problem files, or solution files. Enforces numbered topic categories, separate problem and solution folders, and runnable .py solutions."
applyTo: ["python-fundamentals/**/*.py", "python-fundamentals/**/*.md"]
---

# Python Topic Structure

- Organize practice content under `python-fundamentals/<topic>/`.
- Use numbered, descriptive topic folders when the material is organized as a sequence, for example `1_input_output`, `2_datatype`, `3_data_structure`, and `4_algorithm`.
- Every topic folder must contain separate `problem/` and `solution/` directories.
- Store problem statements as Markdown files in `problem/`.
- Store complete runnable solutions as `.py` files in `solution/`; do not store solution code only inside Markdown files.
- Keep matching problem and solution numbers aligned, such as `problem-01.md` and `solution-01.py`.
- Create exactly 10 problem/solution pairs for each requested topic unless the user explicitly requests a different count.
- Do not mix files from different topics in one topic folder.
- Before writing, inspect the target topic folder and preserve existing user changes; do not overwrite an existing set without confirmation.
