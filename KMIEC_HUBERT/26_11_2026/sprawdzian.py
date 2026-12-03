MEAL_TYPES = ("sandwich", "salad", "soup", "hot meal", "other")
orders = []

def add_order():
    """Add a new order to the list."""
    customer = input("Customer: ")
    print("Meals:", MEAL_TYPES)
    meal = input("Meal: ").strip().lower()
    if meal not in MEAL_TYPES:
        meal = "other"
    orders.append({"customer": customer, "meal": meal, "served": False})

def show_orders(only_done=False):
    """Display all orders or only served ones."""
    for i, item in enumerate(orders, 1):
        if only_done and not item["served"]:
            continue
        print(i, item["customer"], "|", item["meal"], "| Served:", item["served"])

def mark_served():
    """Mark a chosen order as served."""
    show_orders()
    num = input("Number: ")
    if num.isdigit():
        idx = int(num) - 1
        if 0 <= idx < len(orders):
            orders[idx]["served"] = True

running = True
while running:
    print("\n1 - Add | 2 - Show all | 3 - Show served | 4 - Mark served | 0 - Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_order()
    elif choice == "2":
        show_orders(False)
    elif choice == "3":
        show_orders(True)
    elif choice == "4":
        mark_served()
    elif choice == "0":
        running = False
    else:
        print("Invalid choice!")