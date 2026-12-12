people = [
    {"name": "Anna", "age": 17},
    {"name": "Piotr", "age": 19},
    {"name": "Ola", "age": 18},
]

for item in people:
    print(item["name"])

ages = 0
for item in people:
    ages += item["age"]
print(ages / len(people))

for item in people:
    if item["age"] >= 18:
        print(item["name"])

people.append({"name": "Bartek", "age": 20})
