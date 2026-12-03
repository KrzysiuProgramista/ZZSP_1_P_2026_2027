def create_schedule(days, rooms):
    schedule = {}
    for day in days:
        schedule[day] = {room: [] for room in rooms}
    return schedule

schedule = create_schedule(["Mon", "Tue"], ["A"])
schedule["Mon"]["A"].append("10:00")
print(schedule)
