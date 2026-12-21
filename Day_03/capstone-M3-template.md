# Capstone milestone M3: End-to-end process map and manual reorder logic for a case SKU

**Analyst:** ____________  **Date:** ____________  **Data:** Day 3 release (Norvane, fictional; Year 1)

## 1. Process map: NV-AIR-101 at EDC (Task 1)

| Step | Decision owner | Data used | ERP document created |
|---|---|---|---|
| Weekly review | Demand & supply planning  | review_snapshot_EDC_NV-AIR-101.csv to compute S and IP | Inventory review |
| Replenishment order to CKV | Procurement | max(0, S − IP) rounded up to whole packs of 4  | Replenishment order (or purchase requisition -> approved PO) |
| CKV production | Plant & production scheduling  | Replenishment demand, BOM/component availability, weekly plant capacity | Production / work order and goods issue (components) |
| Ship CKV → EDC | Logistics & outbound warehouse  | DRP, Lanes | Stock allocation / shipment  / Delivery |
| Receive at EDC | Warehouse eceiving  | Incoming shipment, packing list, open replenishment/PO line | Goods receipt (GR)  |
| Serve customers | Customer service | Customer orders, on hand stock  | Ship confirmation, stock allocation, invoice |

## 2. Order-up-to trace (Task 2)

| Week | Mean (26 w) | SD (26 w) | S | IP | Order (packs rounded) | Order raised | Match? |
|---|---|---|---|---|---|---|---|
| 40 | 68.42 | 19.26 | 181.7 | 125 | 60 | 60 | Yes |
| 41 | 66.00 | 17.73 | 173.2 | 138 | 36 | 36 | Yes |
| 42 | 65.42 | 17.87 | 172.4 | 120 | 56 | 56 | Yes |
| 43 | 64.65 | 18.14 | 171.5 | 127 | 48 | 48 | Yes |
| 44 | 63.23 | 18.01 | 168.4 | 128 | 44 | 44 | Yes |

## 3. Supplier scorecard (Task 3)

Grain: PO line. Date basis: promised date. Period: Year 1.

| Supplier | PO lines | On time | In full | OTIF | Mean days late when late |
|---|---|---|---|---|---|
| SUP-MEDIA-EU (Breizh Media Textiles) | 104 | 93.27%  | 100.0%  | 85.58%  | 6.14  |
| SUP-MEDIA-NA (Great Lakes Filter Media) | 104 | 92.31%  | 100.0%  | 85.58%  | 4.00  |
| SUP-METAL (Allied Pressings) | 286 | 75.52%  | 100.0%  | 66.08%  | 9.11  |
| SUP-RUBBER (Sealtec Elastomers) | 208 | 96.15%  | 100.0%  | 93.75%  | 3.12  |

## 4. Manager-ready bullets (three)

1. How replenishment is triggered: `NV-AIR-101` at EDC uses a weekly review based order-upto policy (L+R = 2 wk, 95% CSL, rolling 26-week mean/SD, (S-IP) rounded up to packs of 4).
2. Supplier reliability: Every supplier achieved 100.0% eventual in-full delivery, but overall OTIF is 80.05% due to late and multi-day partial receipts. 
3. What to watch: Escalate SUP-METAL is the primary bottleneck at 66.08% OTIF (9.1 d mean delay when late).

## 5. Hypothesis register update

| ID | Hypothesis (structural exposure) | Evidence added in Day 3 (Year 1 only) | Status |
|---|---|---|---|
| H1 | All international DCs are single sourced through QMP or PDC, thus making them critical nodes for the entire market. If either fails or causes delay, can impact the entire international market and a large share of the entire structure. | QMP relies on SUP-METAL for 130 PO lines with 69.2% OTIF (33 late first receipts, 8.3 d mean delay, 12 splits), including common end cap CAP-STD (69.2% OTIF at QMP). Combined with QMP's 22 binding weeks (Day 2). **International DC fill rates/backorders are still missing.** | **untested** |
| H2 | North American DCs (SDC, EDC) have hidden SKU-level single-source exposure. Any disruption at either plant can cause shortages at both DCs. | NV-AIR-101 (CKV-exclusive) at EDC had 0 backorders in all 52 weeks. However, at the plant-component level, SUP-METAL hit 65.4% OTIF at CKV and 61.5% OTIF at SLP. CAP-STD with 53.8% OTIF at SLP, a shared upstream component vulnerability across both plants. **Broader NA DC-SKU stockout logs are still needed.** | **untested** |
| H3 | International DCs will show worst service levels or high inventory costs compared to other North American DCs, based on absolute SD even though the CVs are low. | None significant | **untested** |
| H4 | North American plants are highly stable or lateral transfers are not done properly, as shown from low shipments using the lateral lanes. | `NV-AIR-101` at EDC logged **0 backorders across all 52 weeks**, consistent with lateral transfers not being needed for this SKU-DC. **Full NA DC-SKU stockout logs remain needed to test transfer need.** | **untested** |
