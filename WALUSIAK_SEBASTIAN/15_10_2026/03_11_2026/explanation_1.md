# Challenge 1: Two largest distinct values

## Bug Description
The original function starts with `largest` and `second` set to `numbers[0]` and only updates `second` inside `elif n > second`. When a new larger number is found, the previous `largest` value is not moved to `second`, and equal values are not excluded so the two largest distinct values are returned.

## Debugging Process
- Placed breakpoints inside the loop and watched `n`, `largest`, and `second`.
- Noticed that when `largest` updated to `12` and then `15`, `second` stayed at `10` instead of receiving the previous maximum.

## Fix
- Moved the previous `largest` value into `second` when a new distinct maximum is found, and checked `n != largest` in `elif` to keep the two largest values distinct.
