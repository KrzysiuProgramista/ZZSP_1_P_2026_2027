contacts = {}

while True:
    print("1. Add contact")
    print("2. Find contact")
    print("3. Delete contact")
    print("4. Print all")
    print("5. Quit")
    
    opt = input("Select: ")
    
    if opt == "1":
        who = input("Enter name: ")
        phone = input("Enter phone: ")
        contacts[who] = phone
    elif opt == "2":
        who = input("Enter name: ")
        if who in contacts:
            print(contacts[who])
        else:
            print("No contact")
    elif opt == "3":
        who = input("Enter name: ")
        if who in contacts:
            del contacts[who]
    elif opt == "4":
        for who, phone in contacts.items():
            print(who, ":", phone)
    elif opt == "5":
        break
