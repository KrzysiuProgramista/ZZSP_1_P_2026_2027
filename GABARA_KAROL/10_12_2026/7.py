people = [
    {"name": "Anna", "age": 17},
    {"name": "Piotr", "age": 19},
    {"name": "Ola", "age": 18},
]

for person in people:
    print(person["name"])

total = 0

for person in people:
    total += person["age"]

average = total / len(people)
print(average)

for person in people:
    if person["age"] >= 18:
        print(person["name"])

people.append({"name": "Kasia", "age": 20})

print(people)
