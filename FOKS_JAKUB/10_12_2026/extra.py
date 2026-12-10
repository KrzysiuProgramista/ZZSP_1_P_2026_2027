phone_book = {}

while True:
    print("\n--- PHONE BOOK ---")
    print("1. Add contact")
    print("2. Find a contact by name")
    print("3. Delete a contact")
    print("4. Show all contacts sorted by name")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter phone number: ")

        phone_book[name] = number
        print("Contact added successfully!")

    elif choice == "2":
        name = input("Enter name to find: ")

        if name in phone_book:
            print(f"{name}: {phone_book[name]}")
        else:
            print("Contact not found")

    elif choice == "3":
        name = input("Enter name to delete: ")

        if name in phone_book:
            phone_book.pop(name)
            print("Contact deleted successfully!")
        else:
            print("Contact not found")

    elif choice == "4":
        if phone_book:
            for name, number in sorted(phone_book.items()):
                print(f"{name}: {number}")
        else:
            print("Phone book is empty")

    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option")
