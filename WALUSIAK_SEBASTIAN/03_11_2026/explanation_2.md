# Challenge 2: Stop at the one bad record

## Bug Description
`records[737]["value"]` is explicitly set to `None`. When the loop reaches index `737`, evaluating `record["value"] + 1` attempts to add an integer to `None`, raising a `TypeError`.

## Debugging Process
- Set a conditional breakpoint on `adjusted = record["value"] + 1` with condition `i == 737` so the debugger pauses directly on the bad record without stepping through hundreds of iterations.
- Inspected `i`, `record`, and `record["value"]` at `i == 737`, confirming `record` is `{'id': 737, 'value': None}` and `record["value"]` is `None`.

## Fix
- Added validation before arithmetic so non-numeric or missing (`None`) values are safely skipped or handled instead of crashing the loop with a `TypeError`.
