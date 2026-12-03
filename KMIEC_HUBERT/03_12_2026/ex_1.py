def two_largest(numbers):
    largest = None
    second = None

    for n in numbers:
        if largest is None or n > largest:
            if n != largest:
                second = largest
                largest = n
        elif n != largest and (second is None or n > second):
            second = n

    return largest, second

print(two_largest([10, 12, 11, 15]))
print(two_largest([3, 9, 1, 7]))
print(two_largest([5, 5, 4]))
print(two_largest([-8, -2, -4]))
