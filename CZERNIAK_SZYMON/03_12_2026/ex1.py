def two_largest(numbers):
    largest = 0
    second = 0

    for n in numbers:
        if n > largest:
            largest = n
    for n in numbers:
        if n < largest and n > second:
            second = n

    
    return largest, second


print(two_largest([100,121,131,7]))
