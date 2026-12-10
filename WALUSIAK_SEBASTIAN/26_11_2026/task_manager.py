tasks = []
categories = ("school", "home", "other")


def add_task(tasks, categories):
    """Add a new task to the task list."""
    title = input("Enter task title: ").strip()
    print("Available categories:", ", ".join(categories))
    chosen_category = input("Enter task category: ").strip().lower()

    # Check if the category is valid; otherwise set to "other"
    if chosen_category in categories:
        category = chosen_category
    else:
        category = "other"

    task = {
        "title": title,
        "category": category,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully.")


def show_tasks(tasks, show_completed=False):
    """Display all tasks or completed tasks only."""
    if not tasks:
        print("No tasks available.")
        return

    found = False
    for index, task in enumerate(tasks, start=1):
        if show_completed and not task["completed"]:
            continue
        status = "Completed" if task["completed"] else "Not completed"
        print(f"{index}. {task['title']} | Category: {task['category']} | Status: {status}")
        found = True

    if not found:
        print("No completed tasks found.")


def complete_task(tasks):
    """Mark a selected task as completed."""
    if not tasks:
        print("No tasks available to complete.")
        return

    show_tasks(tasks)
    user_input = input("Enter the number of the task to mark as completed: ").strip()

    # Validate numeric input and range without crashing
    if not user_input.isdigit():
        print("Invalid input. Please enter a valid task number.")
        return

    task_index = int(user_input) - 1
    if 0 <= task_index < len(tasks):
        tasks[task_index]["completed"] = True
        print("Task marked as completed.")
    else:
        print("Task number out of range.")


def main():
    """Run the main menu loop for the Personal Task Tracker."""
    running = True

    while running:
        print("\n--- Personal Task Tracker ---")
        print("1 - Add a new record")
        print("2 - Display all records")
        print("3 - Display completed records only")
        print("4 - Mark a record as completed")
        print("0 - Exit the application")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks, categories)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks, show_completed=True)
        elif choice == "4":
            complete_task(tasks)
        elif choice == "0":
            print("Exiting application.")
            running = False
        else:
            print("Unknown menu choice. Please try again.")


if __name__ == "__main__":
    main()

