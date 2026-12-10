student = {
    "name": "Anna Nowak",
    "age": 22,
    "major": "Computer Science",
    "courses": ["Math", "History", "Programming"]
}

print(student)
print(len(student))
print(student["name"])
print(student["major"])
print(student["courses"][1])

print(student["email"])
print(student.get("email"))
print(student.get("email", "not provided"))
student["age"] = 23

student["email"] = "john.doe@example.com"

student["courses"].append("Physics")

del student["major"]

print(student)

removed_age = student.pop("age")

print(removed_age)
print(student)
print("name" in student)

print(student.keys())

print(student.values())

for key, value in student.items():
    print(f"{key}: {value}")
