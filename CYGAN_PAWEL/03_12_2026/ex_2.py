records = [
    {"id": i, "value": i * 2}
    for i in range(1000)
]
records[737]["value"] = None

for i, record in enumerate(records):
    if record["value"] is None:         # poprawka
        continue                        # poprawka
    adjusted = record["value"] + 1
