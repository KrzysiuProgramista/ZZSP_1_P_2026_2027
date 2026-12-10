sentence = input("Enter a sentence: ")

letter_counts = {}

for letter in sentence.lower():
    if letter.isalpha():
        letter_counts[letter] = letter_counts.get(letter, 0) + 1

for letter, count in sorted(letter_counts.items()):
    print(f"{letter}: {count}")

if letter_counts:
    most_frequent = max(letter_counts, key=letter_counts.get)
    print("Most frequent letter:", most_frequent)
