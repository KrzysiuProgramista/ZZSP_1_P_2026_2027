student = {
    "name": "John Doe",
    "age": 22,
    "major": "Computer Science",
    "courses": ["Math", "History", "Programming"]
}

print("EXERCISE 1")
print("student")
print(len(student))

print("\nEXERCISE 2")
print(student["name"])
print(student["major"])
print(student["courses"][1])

print(student.get("email"))
print(student.get("email", "not provided"))

print("\nEXERCISE 3")
student["age"] = 23
student["email"] = "john@example.com"
student["courses"].append("Physics")

del student["major"]
print(student)

removed_age = student.pop("age")
print(removed_age)

print("\nEXERCISE 4")
print("name" in student)

print(student.keys())
print(student.values())

for key, value in student.items():
    print(f"{key}: {value}")
