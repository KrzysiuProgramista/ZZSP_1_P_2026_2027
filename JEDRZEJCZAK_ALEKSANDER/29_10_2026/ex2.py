"ESCAPE THE TEMPLE II: THE INNER SANCTUM"

STARTING_ENERGY = 20
CRYSTAL_POWERS = [3, 8, 5, 2]
REQUIRED_ARTIFACTS = ["Bronze Key", "Sun Crystal", "Temple Seal"]

ROOMS = {
    "1": {"id": "library", "name": "The Forgotten Library", "distance": 2, "difficulty": 1, "requires": [], "artifact": "Bronze Key"},
    "2": {"id": "crystal", "name": "The Crystal Chamber", "distance": 2, "difficulty": 2, "requires": ["Bronze Key"], "artifact": "Sun Crystal"},
    "3": {"id": "bridge", "name": "The Broken Bridge", "distance": 3, "difficulty": 2, "requires": ["Bronze Key", "Sun Crystal"], "artifact": "Temple Seal"},
}

CLUES = {
    "library": "I speak without a mouth and hear without ears. What am I?",
    "crystal": "Add only the ODD crystal powers: [3, 8, 5, 2]. What is the total?",
    "bridge": "Enter a palindrome with at least 3 letters. Ignore spaces and case.",
}


def show_status(inventory, energy):
    print("Energy:", energy)
    print("Artifacts:", ", ".join(inventory) or "(none)")


def calculate_energy_cost(distance, difficulty):
    return distance * difficulty


def can_enter_room(room, inventory, energy, completed_rooms):
    if room["id"] in completed_rooms:
        return False
    if any(a not in inventory for a in room["requires"]):
        return False
    return energy >= calculate_energy_cost(room["distance"], room["difficulty"])


def sum_odd_crystals(values):
    return sum(v for v in values if v % 2 != 0)


def is_palindrome(text):
    t = "".join(ch for ch in text.lower() if ch.isalnum())
    return t == t[::-1]


def solve_puzzle(puzzle_id, answer):
    normalized = answer.strip().lower()
    if puzzle_id == "library":
        return normalized == "echo"
    if puzzle_id == "crystal":
        return normalized == str(sum_odd_crystals(CRYSTAL_POWERS))
    if puzzle_id == "bridge":
        cleaned = "".join(ch.lower() for ch in answer if ch.isalnum())
        return len(cleaned) >= 3 and is_palindrome(cleaned)
    return False


def update_inventory(inventory, artifact):
    if artifact not in inventory:
        inventory.append(artifact)
    return inventory


def is_final_gate_unlocked(inventory):
    return all(a in inventory for a in REQUIRED_ARTIFACTS)


def room_clue(room_id):
    return CLUES.get(room_id, "Unknown room.")


def main():
    inventory, completed_rooms, energy = [], [], STARTING_ENERGY
    print("ESCAPE THE TEMPLE II: THE INNER SANCTUM")

    while True:
        print("\n1 - The Forgotten Library\n2 - The Crystal Chamber\n3 - The Broken Bridge"
              "\n4 - Status\n5 - Try final gate\n6 - Quit")
        choice = input("Choose an option: ").strip()

        if choice == "4":
            show_status(inventory, energy)

        elif choice == "5":
            if is_final_gate_unlocked(inventory):
                print("The great gate grinds open. YOU ESCAPED THE TEMPLE!")
                break
            still_needed = [a for a in REQUIRED_ARTIFACTS if a not in inventory]
            print("The gate is sealed. Still needed:", ", ".join(still_needed))

        elif choice == "6":
            print("You slip away into the jungle. Goodbye.")
            break

        elif choice in ROOMS:
            room = ROOMS[choice]

            if not can_enter_room(room, inventory, energy, completed_rooms):
                if room["id"] in completed_rooms:
                    print("You have already cleared this room.")
                else:
                    missing = [a for a in room["requires"] if a not in inventory]
                    if missing:
                        print("Locked! You still need:", ", ".join(missing))
                    else:
                        print("You are too tired to enter. Not enough energy.")
                continue

            cost = calculate_energy_cost(room["distance"], room["difficulty"])
            energy -= cost
            print(f"You enter {room['name']} and spend {cost} energy.")
            print("Puzzle:", room_clue(room["id"]))

            if solve_puzzle(room["id"], input("Your answer: ")):
                print("Correct! You found:", room["artifact"])
                inventory = update_inventory(inventory, room["artifact"])
                completed_rooms.append(room["id"])
            else:
                print("Wrong... the room stays sealed, and your energy was spent.")

            if energy <= 0 and not is_final_gate_unlocked(inventory):
                print("Out of energy with the gate still sealed. GAME OVER.")
                break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
