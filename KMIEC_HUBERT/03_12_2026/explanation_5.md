# Challenge 5: A transfer that partially succeeds

## Bug Explanation
`accounts[sender] -= amount` executed before verifying whether `recipient` existed in `accounts`. When transferring to `"X"`, a `KeyError` crashed the program after deducting `30` from `"A"`, leaving the account state corrupted.

## Fix
Added upfront validation checks (ensuring atomicity) for positive `amount`, existence of both `sender` and `recipient`, and sufficient funds before mutating any state.

## Debugger Screenshot
![Challenge 5 Debugger](screenshot_5.png)
