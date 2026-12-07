def transfer(accounts, sender, recipient, amount):
    if recipient not in accounts or amount <= 0:   # poprawka
        return False                               # poprawak
    if accounts[sender] < amount:
        return False

    accounts[sender] -= amount
    accounts[recipient] += amount
    return True

accounts = {"A": 100, "B": 40}
print(transfer(accounts, "A", "X", 30), accounts)   # False {'A': 100, 'B': 40}
