records = [
    {"id": i, "value": i * 2}
    for i in range(1000)
]
records[737]["value"] = None
#the 737 number that i hate >:(

for i, record in enumerate(records):
    adjusted = record["value"] + 1
