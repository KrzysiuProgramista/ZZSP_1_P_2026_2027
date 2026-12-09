def sum_digits(number):
    return sum(int(d) for d in str(abs(number)))


def count_vowels(text):
    return sum(ch in "aeiou" for ch in text.lower())


def is_palindrome(text):
    t = text.replace(" ", "").lower()
    return t == t[::-1]


def build_code(digit_sum, vowel_count, palindrome_result):
    return f"{digit_sum % 10}{vowel_count % 10}{int(palindrome_result)}"


def check_code(guess, secret_code):
    return guess.strip() == secret_code


def main():
    print("=" * 40 + "\n         ESCAPE THE TEMPLE\n" + "=" * 40)
    print("Solve the three puzzles to find the\nthree-digit code that unlocks the door!\n")

    number, text, phrase = 341, "Ancient Temple Gate", "never odd or even"
    print(f"Puzzle 1: Add up the digits of {number}.")
    print(f'Puzzle 2: Count the vowels in "{text}".')
    print(f'Puzzle 3: Is "{phrase}" a palindrome? (yes = 1, no = 0)')

    secret_code = build_code(sum_digits(number), count_vowels(text), is_palindrome(phrase))

    if check_code(input("\nEnter the 3-digit code: "), secret_code):
        print("\nThe stone door rumbles open... YOU ESCAPED!")
    else:
        print(f"\nThe door stays sealed. The code was {secret_code}.")


if __name__ == "__main__":
    main()
