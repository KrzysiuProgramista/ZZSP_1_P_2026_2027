def two_largest(numbers):
    largest = numbers[0]
    second = numbers[0]

    for n in numbers:
        if n > largest:
            largest = n

    for x in numbers:
        if x > second:
            if x == largest:
                continue
            second = x

    return largest, second

print(two_largest([10, 12, 11, 15]))

##the debugged version
