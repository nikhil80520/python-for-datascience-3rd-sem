def merge_dicts(first, second):
    merged = first.copy()
    for key, value in second.items():
        merged[key] = merged.get(key, 0) + value
    return merged


print(merge_dicts({"a": 10, "b": 20}, {"b": 5, "c": 15}))
