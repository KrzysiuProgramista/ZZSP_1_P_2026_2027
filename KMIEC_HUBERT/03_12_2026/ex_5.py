def transfer(accounts, sender, recipient, amount):
    if amount <= 0:
        return False
    if sender not in accounts or recipient not in accounts:
        return False
    if accounts[sender] < amount:
        return False

    accounts[sender] -= amount
    accounts[recipient] += amount
    return True

accounts = {"A": 100, "B": 40}
print(transfer(accounts, "A", "X", 30))
print(transfer(accounts, "A", "B", -10))
print(transfer(accounts, "A", "B", 500))
print(accounts)
