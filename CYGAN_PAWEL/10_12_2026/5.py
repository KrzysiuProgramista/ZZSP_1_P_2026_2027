
prices = {"bread": 4.50, "milk": 3.20, "butter": 8.90, "eggs": 12.00}

# 1
print(prices["milk"])

# 2
prices["cheese"] = 15.50

# 3
for key in prices:
    prices[key] *= 1.10

# 4
most_expensive = max(prices, key=prices.get)
print(most_expensive)

# 5
print(sum(prices.values()))

