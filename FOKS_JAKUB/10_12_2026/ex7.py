people = [
    {"name": "Anna", "age": 17},
    {"name": "Piotr", "age": 19},
    {"name": "Ola", "age": 18},
]

for person in people:
    print(person["name"])

average_age = sum(person["age"] for person in people) / len(people)
print("Average age:", average_age)

for person in people:
    if person["age"] >= 18:
        print(person["name"])

people.append({"name": "John", "age": 20})

print(people)
