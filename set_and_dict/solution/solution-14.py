first = {"a": 10, "b": 20}
second = {"b": 5, "c": 15}
merged = first.copy()

for key, value in second.items():
    merged[key] = merged.get(key, 0) + value

print(merged)
