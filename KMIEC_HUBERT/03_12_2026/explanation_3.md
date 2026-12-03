# Challenge 3: The disappearing grades

## Bug Explanation
- **Bug A**: Removing elements from `scores` during iteration shifts subsequent items left, causing `-2` to be skipped after `-1` is removed.
- **Bug B**: Reassigning `score = 100` only modifies the local loop variable, not the element inside the list.

## Fix
Created a new `result` list instead of mutating the input list while iterating over it.

## Debugger Screenshot
![Challenge 3 Debugger](screenshot_3.png)
