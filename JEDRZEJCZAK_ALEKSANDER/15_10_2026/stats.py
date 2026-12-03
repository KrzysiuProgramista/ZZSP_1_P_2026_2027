numbers = []

for i in range(5):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)

total = 0
largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    total += num
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

average = total / 5

print("Sum:", total)
print("Average:", average)
print("Largest:", largest)
print("Smallest:", smallest)
