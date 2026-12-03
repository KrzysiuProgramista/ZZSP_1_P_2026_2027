# Challenge 2: Stop at the one bad record

## Bug Explanation
At index `737`, `record["value"]` is `None`. Executing `record["value"] + 1` raises a `TypeError` because an integer cannot be added to `None`.

## Debugging & Fix
- Used a conditional breakpoint (`i == 737`) to pause execution directly at the corrupted record.
- Added an `isinstance` validation check to skip malformed records safely.

## Debugger Screenshot
![Challenge 2 Debugger](screenshot_2.png)
