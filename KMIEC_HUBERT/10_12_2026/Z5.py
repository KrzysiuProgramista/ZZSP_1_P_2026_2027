prices = {"bread": 4.50, "milk": 3.20, "butter": 8.90, "eggs": 12.00}

print(prices["milk"])

prices["cheese"] = 15.50

for item in prices:
    prices[item] = prices[item] + (prices[item] * 0.1)

expensive = max(prices, key=prices.get)
print(expensive)

all_prices = 0
for p in prices.values():
    all_prices += p
print(all_prices)
