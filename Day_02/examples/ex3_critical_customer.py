"""Lesson 4, example 3 (optional): What if the customer cannot wait?
Norvane is fictional; data are synthetic."""
UNIT_COST = 5000          # USD
HOLDING_RATE = 0.25       # per year
WAIT_DAYS = 21            # make-to-order lead time
STOPPAGE_PER_DAY = 10000  # USD lost by the refinery for each day it is stopped

hold_one_unit = UNIT_COST * HOLDING_RATE
one_stoppage = WAIT_DAYS * STOPPAGE_PER_DAY

# Holding one spare pays off if the chance of a failure in a year is higher than this.
break_even = hold_one_unit / one_stoppage

print(f"Holding one spare for a year : USD {hold_one_unit:,.0f}")
print(f"One 21-day stoppage          : USD {one_stoppage:,.0f}")
print(f"Break-even chance of failure : {break_even:.2%} a year")
