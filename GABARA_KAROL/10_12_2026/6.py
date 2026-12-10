sentence = input("Enter a sentence: ")

counts = {}

for letter in sentence.lower():
    if letter.isalpha():
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1

for letter in sorted(counts):
    print(letter, counts[letter])

if counts:
    most_frequent = max(counts, key=counts.get)
    print(most_frequent)
