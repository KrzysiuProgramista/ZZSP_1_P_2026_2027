# Challenge 3: The disappearing grades

## Bug Description
- Removing items with `scores.remove(score)` while iterating over `scores` shifts remaining elements left, causing the loop to skip `-2`.
- Reassigning `score = 100` only updates the local loop variable, not the element inside `scores`, leaving `105` unchanged.

## Debugging Process
- Placed breakpoints inside `normalize_scores` and inspected `score` and `scores` across iterations.
- Confirmed `-2` was skipped after `-1` was removed, and `scores` still contained `105` even after `score` became `100`.

## Fix
- Appended valid and normalized values into a new list instead of mutating `scores` during iteration or reassigning only the loop variable.
