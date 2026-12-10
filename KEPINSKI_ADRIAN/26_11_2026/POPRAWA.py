import time

checkouts = []
equipment_types = ("laptop", "camera", "projector", "tablet","other")


def add_checkout():
    print("Add a new checkout")

    name = input("Who is borrowing the item? ")

    count = 1

    for equipment in equipment_types:
        print(count, "=", equipment)
        count = count + 1

    choice = int(input("Choose an equipment number: "))

    if choice >= 1 and choice <= len(equipment_types):
        selected_equipment = equipment_types[choice - 1]

        checkout = {
            "name": name,
            "equipment": selected_equipment,
            "returned": False
        }

        checkouts.append(checkout)

        print(name, "borrowed", selected_equipment)
    else:
        print("That is not a valid choice.")

def show_checkouts():
    count = 1

    for equipment in checkouts:
        print(count, "=", equipment)
        count = count + 1

    if count == 1:
        print("No items in checkout")
    
def mark_returned():

    count = 1
    print("0 - Back")

    for equipment in checkouts:
        print(count, "=", equipment)
        count = count + 1
    
    if count == 1:
        print("no items in checkout!")
        return

    choice = int(input("Choose an equipment number to mark as returned: "))

    if choice >= 1 and choice <= len(checkouts):
        selected_equipment = checkouts[choice - 1]

        selected_equipment["returned"] = True


        print(selected_equipment, " succesflyy returned")
    else:
        print("That is not a valid choice")
    
running = True

def main_menu():
    print("0 - Exit")
    print("1 - Add checkout")
    print("2 - Display checkouts")
    print("3 - Mark return")
    print("////////////////////")
    choice = input("Select from list : ")
    print("choice : ", choice)
    if choice == "0":
        return False
    elif choice == "1":
        add_checkout()
    elif choice == "2":
        show_checkouts()
    elif choice == "3":
        mark_returned()
    return True


while running == True:
   running = main_menu()
