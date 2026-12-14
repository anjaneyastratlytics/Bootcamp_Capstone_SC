"""Lesson 4, example 1 (optional): How long must the customer wait?
Norvane is fictional; data are synthetic."""
# Stage times in weeks.
BUY = {"filter media": 3, "core": 2, "end caps": 2, "gasket": 1}   # case data
MAKE_CARTRIDGE = 1                                              # case data
ASSEMBLE = 1                                                    # assumption
DELIVER = 1                                                     # assumption
TOLERANCE = 2                                                   # what the customer accepts

# Parts are bought at the same time, so we wait for the SLOWEST one, not the total.
buy = max(BUY.values())

strategies = {
    "MTO, materials bought after the order": buy + MAKE_CARTRIDGE + ASSEMBLE + DELIVER,
    "MTO, materials already in stock":       MAKE_CARTRIDGE + ASSEMBLE + DELIVER,
    "ATO, cartridge and gasket in stock":    ASSEMBLE + DELIVER,
    "MTS, finished filter in stock":         DELIVER,
}

for name, weeks in strategies.items():
    verdict = "fits" if weeks <= TOLERANCE else "TOO SLOW"
    print(f"{name:40s} {weeks} wk  {verdict}")
