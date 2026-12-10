
sentence = input("Enter a sentence: ")

letters = {}

# 1 and 2
for letter in sentence.lower():
    if letter.isalpha():
        if letter in letters:
            letters[letter] += 1
        else:
            letters[letter] = 1

# 3
for letter in sorted(letters):
    print(letter, ":", letters[letter])

# 4
most_frequent = max(letters, key=letters.get)
print(most_frequent)
