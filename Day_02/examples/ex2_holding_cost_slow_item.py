"""Lesson 4, example 2 (optional): What does it cost to hold a slow item?
Norvane is fictional; data are synthetic."""
# Pune DC, NV-PRO-109, 52 weeks of Year 1 demand in units
demand = [
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 397, 0, 0, 0, 0, 15, 0, 0, 0, 11, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 2, 64, 0, 0, 0, 0, 0, 0, 0, 12,
]

UNIT_COST = 117.76     # USD, case data
LIST_PRICE = 205.62    # USD, case data
HOLDING_RATE = 0.25    # assumption: 25% of stock value per year

weeks_with_demand = sum(1 for q in demand if q > 0)
total = sum(demand)
largest_week = max(demand)

stock_held = largest_week          # assumption: enough for the biggest week seen
holding_cost = stock_held * UNIT_COST * HOLDING_RATE
margin_at_stake = total * (LIST_PRICE - UNIT_COST)

print(f"Weeks with demand : {weeks_with_demand} of {len(demand)}")
print(f"Units in the year : {total}")
print(f"Largest single week: {largest_week} units")
print(f"Value of stock held: USD {stock_held * UNIT_COST:,.0f}")
print(f"Holding cost a year: USD {holding_cost:,.0f}")
print(f"Gross margin at list price on the year's demand: USD {margin_at_stake:,.0f}")
