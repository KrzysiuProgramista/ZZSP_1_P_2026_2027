# Challenge 1: Two largest distinct values

## Bug Explanation
1. When a new `largest` value was found (`n > largest`), the previous `largest` value was overwritten without moving its value into `second`.
2. Initializing both variables to `numbers[0]` failed when `numbers[0]` was already the maximum value (e.g., `[5, 5, 4]`).

## Fix
- Initialized `largest` and `second` to `None`.
- Assigned the previous `largest` to `second` before updating `largest = n`.
- Added distinctness checks (`n != largest`).

## Debugger Screenshot
![Challenge 1 Debugger](screenshot_1.png)
