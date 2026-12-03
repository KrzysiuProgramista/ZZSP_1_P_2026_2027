# Challenge 5: A transfer that partially succeeds

## Bug Description
`transfer` deducts `amount` from `accounts[sender]` before verifying that `recipient` exists or that `amount` is valid. When `recipient` is missing (`"X"`), `accounts[recipient] += amount` raises a `KeyError`, leaving `accounts[sender]` permanently reduced even though the transfer failed.

## Debugging Process
- Stepped through `transfer` in the debugger and inspected `accounts` line by line.
- Observed `accounts["A"]` change from `100` to `70` before `accounts["X"] += 30` crashed with `KeyError`.
- Tested invalid cases including a missing recipient, negative amount, and insufficient funds.

## Fix
- Validated `amount > 0`, existence of both `sender` and `recipient` in `accounts`, and sufficient balance before mutating any account balance.
