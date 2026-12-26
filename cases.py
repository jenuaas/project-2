import random

items = ["Blue", "Purple", "Pink", "Red", "Gold (Knife)"]
chances = [79.92, 15.98, 3.20, 0.64, 0.26]

prices = {
    "Blue": 0.20,
    "Purple": 1.50,
    "Pink": 8.00,
    "Red": 45.00,
    "Gold (Knife)": 350.00
}

counts = {"Blue": 0, "Purple": 0, "Pink": 0, "Red": 0, "Gold (Knife)": 0}

cases_count = 1000
case_price = 2.50
total_spent = cases_count * case_price
total_won = 0

for _ in range(cases_count):
    drop = random.choices(items, weights=chances, k=1)[0]
    counts[drop] += 1
    total_won += prices[drop]

net_profit = total_won - total_spent
average_per_case = net_profit / cases_count

print(f"Opened {cases_count} cases:")
for item, count in counts.items():
    print(f"  {item}: {count}")

print(f"\nTotal spent: ${total_spent:.2f}")
print(f"Total won:   ${total_won:.2f}")
print(f"Net profit:  ${net_profit:.2f}")
print(f"Average per case: ${average_per_case:.2f}")
