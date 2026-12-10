prices = {
    "bread": 4.50,
    "milk": 3.20,
    "butter": 8.90,
    "eggs": 12.00
}

print(prices["milk"])

prices["cheese"] = 15.50

for product in prices:
    prices[product] *= 1.10

most_expensive = max(prices, key=prices.get)
print(most_expensive)

print(sum(prices.values()))
