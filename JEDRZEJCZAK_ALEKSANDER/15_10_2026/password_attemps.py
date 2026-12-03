correct_password = "secret"
attempts_left = 3

while attempts_left > 0:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted!")
        break
    else:
        attempts_left -= 1
        if attempts_left > 0:
            print(f"Wrong password. Attempts left: {attempts_left}")
        else:
            print("Wrong password. No attempts left. Locked out!")
