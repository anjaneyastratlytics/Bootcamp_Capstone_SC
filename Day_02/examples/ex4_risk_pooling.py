"""Lesson 4, example 4 (optional): Why can holding the shared part need less safety stock?
Norvane is fictional; data are synthetic."""
# Weekly demand per SKU at PDC, 52 weeks
demand = {
    "NV-HYD-102": [
        49, 0, 0, 0, 63, 0, 0, 0, 26, 0, 0, 41, 31, 55, 0, 48, 31, 48, 115,
        26, 59, 46, 70, 0, 0, 0, 0, 47, 0, 0, 0, 30, 80, 82, 0, 47, 0, 78, 39,
        0, 0, 65, 56, 0, 0, 0, 0, 54, 76, 44, 45, 0,
    ],
    "NV-HYD-103": [
        47, 40, 52, 57, 25, 59, 61, 46, 75, 63, 77, 86, 96, 55, 94, 79, 85,
        84, 78, 62, 97, 97, 119, 141, 125, 121, 125, 74, 78, 100, 108, 77, 95,
        80, 23, 68, 64, 81, 81, 54, 37, 71, 77, 47, 51, 51, 19, 35, 53, 60,
        63, 28,
    ],
    "NV-HYD-106": [
        61, 11, 6, 1, 24, 43, 5, 95, 119, 11, 44, 17, 10, 28, 103, 4, 71, 59,
        1, 37, 2, 4, 2, 41, 82, 23, 33, 34, 82, 23, 69, 101, 33, 6, 41, 24,
        32, 23, 4, 12, 21, 40, 81, 12, 5, 37, 2, 13, 11, 39, 65, 1,
    ],
    "NV-HYD-107": [
        265, 0, 0, 0, 0, 0, 0, 0, 305, 223, 140, 496, 314, 0, 0, 0, 0, 322, 0,
        238, 0, 312, 258, 0, 0, 203, 0, 0, 0, 0, 294, 0, 320, 0, 241, 0, 0, 0,
        0, 0, 292, 0, 254, 275, 0, 0, 0, 222, 0, 283, 0, 278,
    ],
    "NV-HYD-109": [
        40, 36, 36, 36, 38, 45, 41, 46, 51, 34, 64, 16, 38, 25, 49, 74, 64,
        59, 71, 54, 47, 74, 37, 70, 46, 53, 70, 43, 63, 66, 66, 49, 42, 54,
        64, 60, 47, 44, 49, 30, 39, 43, 17, 52, 31, 36, 28, 31, 31, 31, 30, 2,
    ],
    "NV-HYD-110": [
        39, 38, 29, 140, 24, 49, 67, 53, 9, 74, 15, 70, 16, 111, 51, 16, 76,
        85, 43, 280, 18, 16, 28, 16, 55, 15, 114, 186, 33, 49, 14, 49, 200,
        200, 22, 5, 42, 17, 33, 88, 49, 41, 124, 58, 37, 11, 5, 7, 36, 10, 21,
        10,
    ],
    "NV-HYD-111": [
        0, 0, 0, 0, 0, 0, 340, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 106, 140, 0, 0, 0, 0, 0, 0, 38, 0, 0, 0, 0, 0, 0, 0, 0, 0, 255,
        0, 0, 0, 0, 0, 0, 0, 0,
    ],
    "NV-HYD-112": [
        103, 0, 64, 86, 0, 0, 108, 120, 0, 108, 0, 139, 0, 84, 0, 103, 125,
        74, 0, 0, 0, 0, 0, 0, 95, 83, 85, 122, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 135, 0, 95, 0, 60, 0, 0, 0, 0, 0, 0, 0,
    ],
}

from statistics import stdev

Z = 1.65          # assumption: about a 95% cycle service level if demand were normal
LEAD_WEEKS = 1    # assumption, the same for both options

def safety_stock(series):
    return Z * stdev(series) * LEAD_WEEKS ** 0.5

# Option 1: a separate safety stock for each finished SKU
separate = sum(safety_stock(series) for series in demand.values())

# Option 2: one safety stock of the shared cartridge (1 cartridge per filter)
total_per_week = [sum(week) for week in zip(*demand.values())]
shared = safety_stock(total_per_week)

print(f"Average weekly demand, all SKUs  : {sum(total_per_week) / len(total_per_week):,.0f} units")
print(f"Safety stock, {len(demand)} finished items  : {separate:,.0f} units")
print(f"Safety stock, shared cartridge   : {shared:,.0f} cartridges")
print(f"Reduction                        : {1 - shared / separate:.0%}")
