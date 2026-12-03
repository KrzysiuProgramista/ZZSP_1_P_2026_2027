checkouts = []
TYPES = ("laptop", "camera", "projector", "tablet", "other")

def add_checkout():
    eq = input("Equipment type: ")
    checkouts.append({
        "borrower": input("Who borrowed: "),
        "equipment": eq if eq in TYPES else "other",
        "returned": False
    })

def show_checkouts(outstanding=False):
    for i, r in enumerate(checkouts, 1):
        if not outstanding or not r["returned"]:
            print(i, r["borrower"], r["equipment"], r["returned"])

def mark_returned():
    num = input("Checkout number: ")
    if num.isdigit() and 0 < int(num) <= len(checkouts):
        checkouts[int(num) - 1]["returned"] = True
    else:
        print("Wrong number.")

while True:
    choice = input("\n1 Add | 2 Show all | 3 Show outstanding | 4 Return | 0 Exit\nChoose: ")
    if choice == "1": add_checkout()
    elif choice == "2": show_checkouts()
    elif choice == "3": show_checkouts(True)
    elif choice == "4": mark_returned()
    elif choice == "0": break
    else: print("Unknown choice.")
