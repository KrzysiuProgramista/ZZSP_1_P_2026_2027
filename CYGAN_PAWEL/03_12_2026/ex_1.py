def two_largest(numbers):
    largest = numbers[0]
    second = float("-inf")                  # poprawka

    for n in numbers:
        if n > largest:
            second = largest                # porawka 
            largest = n
        elif n > second and n != largest:   # poprawk
            second = n

    return largest, second

print(two_largest([10, 12, 11, 15])) 
