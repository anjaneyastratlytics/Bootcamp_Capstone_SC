"""Day 3 lab starter: order-up-to hand trace and supplier scorecard (Norvane, fictional; Year 1 data).
Run from this folder:  python day03_lab.py
"""
import math
import pathlib

import pandas as pd

DATA = pathlib.Path(__file__).parent / "data"
snap = pd.read_csv(DATA / "review_snapshot_EDC_NV-AIR-101.csv")
pack = int(pd.read_csv(DATA / "sku_master.csv").set_index("sku").loc["NV-AIR-101", "pack_size"])
P, Z, WINDOW = 2, 1.645, 26

# ---------------------------------------------------------------- Task 2 (worked example for week 40)
i = snap.index[snap.week_id == 40][0]
hist = snap.demand_qty.iloc[i - WINDOW + 1: i + 1]          # 26 weeks ending with week 40
mu, sd = hist.mean(), hist.std(ddof=1)
S = mu * P + Z * sd * math.sqrt(P)
r = snap.loc[i]
ip = r.on_hand_at_review + r.in_transit_at_review + r.on_order_at_review - r.backorder_at_review
order = math.ceil((S - ip) / pack) * pack if S > ip else 0
print(f"Week 40: mean {mu:.2f}, SD {sd:.2f}, S {S:.1f}, IP {ip}, order {order} (pack {pack}); "
      f"simulated order raised: {r.order_raised_qty}")
# TODO: repeat for weeks 41-44 and tabulate; compare with order_raised_qty.

# ---------------------------------------------------------------- Task 3: supplier scorecard
po = pd.read_csv(DATA / "year1_po_lines.csv", parse_dates=["order_date", "promised_date"])
gr = pd.read_csv(DATA / "year1_goods_receipts.csv", parse_dates=["receipt_date"])
print(f"\n{len(po)} PO lines, {len(gr)} receipts")
# TODO: per PO line: first receipt date, quantity received by the promised date, total received.
#       on_time = first receipt <= promised; in_full = total received >= ordered; OTIF = received by promise >= ordered.
#       Then rates per supplier_code.
