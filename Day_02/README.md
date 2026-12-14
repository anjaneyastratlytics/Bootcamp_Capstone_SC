# Day 2 lab: Manufacturing strategy and supply dependency profile (20 minutes)

**Business question.** Which Norvane items suit make-to-stock, what does the plan ask of QMP's suppliers, and how far can we trust planned lead times and plant capacity?

> Norvane Filtration Group is a **fictional** company. All data are synthetic. The data cover Year 1 only (weeks 1–52).

## Inputs (folder `data/`)

Read `data/README.md` first; it gives the grain and units of every file.

## Tools

Run `python day02_lab.py` from this folder; it needs pandas. Task 1 is done as a worked example. Fill in the `TODO` blocks. Excel is fine for Task 2.

## Tasks

| # | Minutes | Task | Answer this |
|---|---|---|---|
| 1 | 3 | **Strategy fit** (done for you; read the output) | Each DC-SKU series is classed by this course rule: make-to-stock fits if demand occurs in at least 80% of observed weeks and CV < 1.0; fewer than 26 observed weeks is *insufficient history*; otherwise *review: order-driven candidate*. How many series at each DC fall outside make-to-stock? What would you need to know before moving any of them to make-to-order? |
| 2 | 8 | **MRP for filter media `MED-HYD` at QMP** | Use `qmp_production_plan_weeks41_48.csv` and the BOM. Each finished HYD unit needs one cartridge, and each cartridge needs 0.45 m² of media. The cartridge takes one week to make, so media for units finished in week *w* is needed in week *w − 1*. For weeks 41–47 compute gross requirements, scheduled receipts, projected on hand (start from `qmp_component_on_hand_end_week40.csv`; the current week is 41), net requirements, planned receipts (at least the MOQ, in whole packs) and planned order releases (offset by the media lead time). Is any release already past due? |
| 3 | 5 | **Planned vs actual transit** | For each lane compute the actual mean and SD of `transit_days_actual`, and the share of shipments that took longer than `planned_transit_weeks` × 7 days. Which lanes are planned well in days but badly in weeks? Why? |
| 4 | 4 | **Plant utilisation** | Utilisation = units produced ÷ capacity units, by plant and quarter. Which plant ran closest to capacity, and when? Why would utilisation computed from *shipments* be only a proxy? |

## Deliverable: capstone milestone M2

Complete `capstone-M2-template.md`:

- the strategy-fit summary;
- your MRP grid;
- the transit and utilisation tables;
- three manager-ready bullets.

## Review checklist

- [ ] Units stated: EA for finished goods, m² for media, days vs weeks for transit.
- [ ] MRP offsets applied twice: once for the cartridge (1 week) and once for the media purchase (3 weeks).
- [ ] Planned receipts respect the MOQ and the pack quantity.
- [ ] Missing rows are not read as zero demand: a series that started late has fewer observed weeks.
- [ ] SLICE does not do MRP or BOM explosion. Today's MRP is domain practice, not a product feature.

**Sources** (SLICE product documentation): Product Overview §2.
