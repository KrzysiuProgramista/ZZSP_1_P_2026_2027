# Challenge 4: The same room is booked twice

## Bug Explanation
`empty_day` was initialized once outside the loop, meaning both `"Mon"` and `"Tue"` referenced the exact same dictionary object in memory (`schedule["Mon"] is schedule["Tue"]` evaluated to `True`). Modifying one day simultaneously modified all other days.

## Fix
Moved the dictionary comprehension `{room: [] for room in rooms}` inside the loop so each day receives an independent dictionary and independent inner lists.

## Debugger Screenshot
![Challenge 4 Debugger](screenshot_4.png)
