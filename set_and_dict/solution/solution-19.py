students = {"Raj": 85, "Priya": 92}
query = "Raj"
marks = students.get(query)

print(f"Marks = {marks}" if marks is not None else "Not Found")
