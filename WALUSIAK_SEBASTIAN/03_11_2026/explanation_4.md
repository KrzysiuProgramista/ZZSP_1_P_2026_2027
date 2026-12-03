# Challenge 4: The same room is booked twice

## Bug Description
`create_schedule` creates a single `empty_day` dictionary and assigns the same reference to every day in `schedule`. Because both days and their room lists point to the same objects in memory, appending `"10:00"` to `schedule["Mon"]["A"]` also adds it to `schedule["Tue"]["A"]`.

## Debugging Process
- Placed a breakpoint on `schedule["Mon"]["A"].append("10:00")` and inspected `schedule` before and after the append.
- Checked `schedule["Mon"] is schedule["Tue"]` in Watch, confirming both days referenced the same dictionary object.

## Fix
- Built a new dictionary and fresh room lists inside each loop iteration (`for day in days:`) so every day has its own independent state.
