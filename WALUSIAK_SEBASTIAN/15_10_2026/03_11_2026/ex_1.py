def two_largest(numbers):
    largest = numbers[0]
    second = numbers[0]

    for n in numbers:
        if n > largest:
            if largest != n:
                second = largest
            largest = n
        elif n > second and n != largest:
            second = n

    return largest, second


print(two_largest([10, 12, 11, 15]))
