"""Lesson 4, example 5 (optional): Is make-to-stock a good fit?
Norvane is fictional; data are synthetic."""
from statistics import mean, stdev

# 52 weeks of Year 1 demand in units
pdc_hyd_103 = [
    47, 40, 52, 57, 25, 59, 61, 46, 75, 63, 77, 86, 96,
    55, 94, 79, 85, 84, 78, 62, 97, 97, 119, 141, 125, 121,
    125, 74, 78, 100, 108, 77, 95, 80, 23, 68, 64, 81, 81,
    54, 37, 71, 77, 47, 51, 51, 19, 35, 53, 60, 63, 28,
]
pun_pro_109 = [
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 397, 0, 0, 0, 0, 15, 0, 0, 0, 11, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 2, 64, 0, 0, 0, 0, 0, 0, 0, 12,
]

def classify(name, demand):
    share = sum(1 for q in demand if q > 0) / len(demand)
    cv = stdev(demand) / mean(demand)
    if share >= 0.8 and cv < 1:
        result = "Regular: make-to-stock fits"
    elif share < 0.5:
        result = "Infrequent: review before assuming make-to-stock"
    else:
        result = "In between"
    print(f"{name:20s} weeks with demand {share:4.0%}  CV {cv:4.2f}  ->  {result}")

classify("PDC NV-HYD-103", pdc_hyd_103)
classify("PUN NV-PRO-109", pun_pro_109)
