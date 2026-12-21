# Day 3 lab: Planning process map for one SKU-DC (20 minutes)

**Business question.** How does one item at one DC get replenished, step by step? And how reliable are the suppliers behind the plants?

> Norvane Filtration Group is a **fictional** company. All data are synthetic. The data cover Year 1 only.

## Inputs (folder `data/`)

Read `data/README.md` first. It states the replenishment policy for the snapshot SKU, NV-AIR-101 at EDC (Columbus).

## Tasks

| # | Minutes | Task | Answer this |
|---|---|---|---|
| 1 | 5 | **Process map** | Draw the weekly cycle for NV-AIR-101 at EDC: review → order to CKV → CKV produces → ship CKV→EDC → receive → serve customers. For each step, name the decision owner, the data used and the ERP document created. Use the template. |
| 2 | 10 | **Hand-trace the reorder decision for weeks 40–44** | For each week: (a) mean and SD (ddof = 1) of `demand_qty` over the 26 weeks ending with that week; (b) order-up-to level S = mean × P + 1.645 × SD × √P, where P = 2 weeks; (c) inventory position IP = on hand + in transit + on order − backorders, all at review; (d) order = S − IP rounded **up** to whole packs (0 if S ≤ IP). Compare your order with `order_raised_qty`. Why is the order not simply this week's demand? |
| 3 | 5 | **Supplier scorecard** | At PO-line grain and against the **promised** date, compute per supplier: on-time rate (first receipt by the promised date), in-full rate (eventually received in full) and OTIF (the whole ordered quantity received by the promised date), and, over the lines whose first receipt is late, the mean days late. Why do in-full and OTIF differ so much? Which supplier would you raise with procurement, and with what evidence? |

The starter `day03_lab.py` loads the data and computes week 40 of Task 2 as a worked example.

## Deliverable: capstone milestone M3

Complete `capstone-M3-template.md`:

- the process map;
- the trace table for weeks 40–44;
- the supplier scorecard;
- three manager-ready bullets.

## Review checklist

- [ ] IP includes in-transit and on-order stock and subtracts backorders. On hand alone is not the trigger.
- [ ] Rolling window: exactly 26 weeks, ending with the review week.
- [ ] Orders rounded up to whole packs.
- [ ] The scorecard states its grain (PO line), its date basis (promised date) and its denominator (PO lines in Year 1).
- [ ] SLICE perspective: netting is OFF, so SLICE's open supply does not reduce its order quantities. Your hand trace *does* net open supply. Say which one you are describing.

**Sources** (SLICE product documentation): Known Limitations and Holds §2.
