student = {
    "name": "John Doe",
    "age": 22,
    "major": "Computer Science",
    "courses": ["Math", "History", "Programming"]
}

print(student)
print(len(student))

print(student["name"])
print(student["major"])
print(student["courses"][1])

print(student.get("email"))
print(student.get("email", "not provided"))

student["age"] = 23
student["email"] = "johndoe123@wp.pl"
student["courses"].append("Geography")

del student["major"]
print(student)

age_val = student.pop("age")
print(age_val)

print("name" in student)
print(student.keys())
print(student.values())

for k, v in student.items():
    print(k, "-", v)
