
people = [
    {"name": "Anna", "age": 17},
    {"name": "Piotr", "age": 19},
    {"name": "Ola", "age": 18},
]

# 1
for person in people:
    print(person["name"])

# 2
average_age = sum(person["age"] for person in people) / len(people)
print(average_age)

# 3
for person in people:
    if person["age"] >= 18:
        print(person["name"])

# 4
people.append({"name": "Jan", "age": 20})
