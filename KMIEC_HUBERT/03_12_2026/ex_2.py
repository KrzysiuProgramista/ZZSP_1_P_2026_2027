records = [
    {"id": i, "value": i * 2}
    for i in range(1000)
]
records[737]["value"] = None

for i, record in enumerate(records):
    if record.get("value") is None or not isinstance(record["value"], (int, float)):
        print(f"Skipping malformed record at index {i}: {record}")
        continue
    adjusted = record["value"] + 1
