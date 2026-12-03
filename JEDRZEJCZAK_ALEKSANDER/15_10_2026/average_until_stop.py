numbers = []

while True:
    value = input("Enter a number (or 'stop' to finish): ")
    if value.lower() == "stop":
        break
    numbers.append(float(value))

if len(numbers) == 0:
    print("No numbers were entered.")
else:
    total = 0
    for num in numbers:
        total += num
    average = total / len(numbers)
    print("Numbers entered:", len(numbers))
    print("Average:", average)
