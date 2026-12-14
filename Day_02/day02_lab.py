"""Day 2 lab starter: strategy fit, MRP, transit and utilisation (Norvane, fictional; Year 1 data).
Run from this folder:  python day02_lab.py
"""
import math
import pathlib

import numpy as np
import pandas as pd

DATA = pathlib.Path(__file__).parent / "data"
rd = lambda n: pd.read_csv(DATA / n)  # noqa: E731

dem = rd("year1_customer_demand_weekly.csv")
lanes = rd("lanes.csv")
shp = rd("year1_shipments.csv")
prod = rd("year1_plant_production_weekly.csv")
cap = rd("year1_plant_capacity_weekly.csv")
comp = rd("components.csv").set_index("component")
bom = rd("bom_lines.csv")
plan = rd("qmp_production_plan_weeks41_48.csv")
oh = rd("qmp_component_on_hand_end_week40.csv")
sr = rd("qmp_scheduled_receipts.csv")
sku = rd("sku_master.csv")

# ---------------------------------------------------------------- Task 1 (worked example): strategy fit
g = dem.groupby(["dc_code", "sku"]).demand_qty
t1 = pd.DataFrame({"observed_weeks": g.size(), "share_weeks_with_demand": g.apply(lambda s: (s > 0).mean()),
                   "mean_weekly": g.mean(), "sd_weekly": g.std(ddof=1)}).reset_index()
t1["cv"] = np.where(t1.mean_weekly > 0, t1.sd_weekly / t1.mean_weekly, np.nan)
t1["fit"] = np.select([t1.observed_weeks < 26, t1.mean_weekly == 0,
                       (t1.share_weeks_with_demand >= 0.8) & (t1.cv < 1.0)],
                      ["insufficient history", "no demand", "make-to-stock fits"], "review: order-driven candidate")
print("Task 1: strategy fit by DC (count of DC-SKU series)")
print(t1.groupby(["dc_code", "fit"]).size().unstack(fill_value=0).to_string(), "\n")

# ---------------------------------------------------------------- Task 2: MRP for MED-HYD at QMP
fam = sku.set_index("sku").family
hyd_plan = plan[plan.sku.map(fam) == "HYD"].groupby("week_id").produced_qty.sum().reindex(range(41, 49), fill_value=0)
media_per_cartridge = float(bom[(bom.parent == "CRT-HYD") & (bom.child == "MED-HYD")].qty_per.iloc[0])
on_hand = float(oh.loc[oh.component == "MED-HYD", "on_hand_end_week40"].iloc[0])
sched = sr[sr.component == "MED-HYD"].groupby("due_week_id").qty.sum()
lt, moq, pack = int(comp.loc["MED-HYD", "lead_time_weeks"]), comp.loc["MED-HYD", "moq"], comp.loc["MED-HYD", "pack_qty"]
print(f"Task 2: HYD finished units planned, weeks 41-48: {hyd_plan.to_dict()}")
print(f"  media per cartridge {media_per_cartridge} m2; on hand end week 40 {on_hand} m2; scheduled receipts {sched.to_dict()}")
print(f"  media lead time {lt} weeks; MOQ {moq} m2; pack {pack} m2")
# TODO: for weeks 41-47 build the grid: gross (media for units finished in week w+1), scheduled receipts,
#       projected on hand, net requirement, planned receipt (>= MOQ, whole packs), planned release week (week - lt).
print()

# ---------------------------------------------------------------- Task 3: planned vs actual transit
# TODO: per lane: actual mean and SD of transit_days_actual; share of shipments with
#       transit_days_actual > planned_transit_weeks * 7. Join to lanes for the planned values.

# ---------------------------------------------------------------- Task 4: utilisation
# TODO: produced / capacity_units by plant and quarter (quarter = (week_id - 1) // 13 + 1).
#       Note: a plant-week with no production row produced 0 units; capacity rows exist for every week.
