records = [
    {"id": i, "value": i * 2}
    for i in range(1000)
]
records[737]["value"] = None

adjusted_records = []
for i, record in enumerate(records):
    val = record.get("value")
    if not isinstance(val, (int, float)) or isinstance(val, bool):
        continue
    adjusted_records.append({"id": record["id"], "adjusted": val + 1})

print(len(adjusted_records))
