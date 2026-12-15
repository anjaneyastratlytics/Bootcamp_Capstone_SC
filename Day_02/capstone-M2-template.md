# Capstone milestone M2: Strategy fit, BOM requirement and lead-time/capacity profile

**Analyst:** _Anjaneya_  **Date:** _14/12/2026_  **Data:** Day 2 release (Norvane, fictional; Year 1)

## 1. Strategy fit (Task 1)

| DC | Make-to-stock fits | Order-driven candidates | Insufficient history / no demand |
|---|---|---|---|
| AUS | 7 |	9 |	2|
|EDC|	11	|17| 1|
|JHB|	7	|12	|1|
|PDC|	14	|17	|1|
|PUN|	6	|12	|2|	
|SDC	|12	|15	|1|	
|SHA	|10	|7	|0|	

What you would need to know before moving an item away from make-to-stock:
- Customer wait tolerance and downtime criticality
- Holding-cost rate and margin trade-off

## 2. MRP grid: MED-HYD at QMP, m² (Task 2)

| Week | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|
| Gross requirement |97.65	|213.75	|425.25	|800.55	|276.3	|547.65	|408.15 |
| Scheduled receipts |0.00	|500.00	|0.00	|0.00	|0.0	|0.00	|0.00|
| Projected on hand |167.35	|453.60	|28.35	|27.80	|251.5	|203.85	|295.70|
| Net requirement |0.00	|0.00	|0.00	|772.20	|248.5	|296.15	|204.30|
| Planned receipt |0.00	|0.00	|0.00	|800.00	|500.0	|500.00	|500.00|
| Planned order release (week) |38	|39	|40	|41	|42	|43	|44|

Past-due releases (if any): None. Current week is 41 and first planned release is also in week 41.

## 3. Transit and capacity (Tasks 3–4)

| Lane | Planned mean (d) | Actual mean (d) | Actual SD (d) | Share over planned weeks |
|---|---|---|---|---|
| QMP-PDC	|5	|4.97	|1.44	|4.47|
|PDC-AUS	|38	|37.88	|7.13	|25.11|
|PDC-JHB	|26	|25.72	|5.92	|31.31|
|PDC-PUN	|30	|30.33	|7.94	|24.76|
|PDC-SHA	|34	|34.10	|5.73	|37.94|
|CKV-SDC	|4	|3.95	|1.23	|0.73|
|CKV-EDC	|3	|3.01	|0.99	|0.00|
|SLP-SDC	|6	|5.89	|2.01	|21.15|
|SLP-EDC	|8	|7.71	|2.54	|1.17|
|SDC-EDC	|3	|2.67	|0.58	|0.00|
|EDC-SDC	|3	|2.50	|1.29	|0.00|

| Plant | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
|CKV	|81.00	|87.98	|66.46	|54.6|
|QMP	|84.25	|93.06	|68.34	|57.3|
|SLP	|65.15	|83.45	|75.62	|61.1|

## 4. Manager-ready bullets (three, one line each)

1. Strategy: Across all seven DCs, 89 SKU-DC pairs fit an order-driven model, 67 fit make-to-stock, and 8 have insufficient history or no demand.
2. Materials: MED-HYD at QMP has zero past-due releases and requires planned order releases of 800.00 m² in Week 41 and 500.00 m² per week in Weeks 42–44 to meet requirements.
3. Lead time and capacity: Actual transit averages match planned means across all 11 lanes, though 21.15%–37.94% of shipments exceed planned weeks on SLP-SDC and the four PDC export lanes, while plant utilization peaks in Q2 (QMP at 93.06%, CKV at 87.98%, and SLP at 83.45%).

## 5. Hypothesis register update

Carry your M1 hypotheses forward. Today's data can add evidence about planned lead times and capacity in Year 1 only. Keep every status honest: **untested**, **supported** or **rejected**, each with its evidence.

## 5. Hypothesis register update

Carry your M1 hypotheses forward. Today's data can add evidence about planned lead times and capacity in Year 1 only. Keep every status honest: **untested**, **supported** or **rejected**, each with its evidence.

| ID | Hypothesis | Evidence added in Day 2 | What is still needed to confirm or reject | Status |
|---|---|---|---|---|
| H1 |All international DCs are single sourced through QMP or PDC, thus making them critical nodes for the entire market. If either fails or causes delay, can impact the entire international market and a large share of the entire structure. | The `QMP-PDC` corridor carries USD 15.20M (54.2%) of Norvane's USD 28.02M list-price demand. While `QMP-PDC` lane showed only 4.47% of actual transit delays, the sea lanes from PDC to international DCs showed a high (24.47% to 37.94%) transit delay pattern. QMP hit 93.06% utilisation in Q2*and ran at >=99% capacity in 22 of 52 weeks. | Weekly fill rates and backorders at QMP, PDC, and AUS/JHB/PUN/SHA to test if QMP high utilization caused international shortages. | **untested** |
| H2 | North American DCs (SDC, EDC) have hidden SKU-level single-source exposure. Any disruption at either plant can cause shortages at both DCs. | sku_master confirms 0 dual-sourced SKUs in NA, CKV exclusively supplies all 22 `HYD`/`AIR` catalog SKUs and SLP exclusively supplies all 18 `PRO`/`FUE` catalog SKUs, declining the "negligible demand" rejection condition. Both plants hit Q2 peaks (CKV 87.98%,SLP 83.45%; 17 and 16 weeks >= 99\% capacity). | Weekly SKU-level stockouts and backorders at SDC and EDC to test whether CKV/SLP capacity peaks caused simultaneous shortages across both DCs. | **untested** |
| H3 | International DCs will show worst service levels or high inventory costs compared to other North American DCs, based on absolute SD even though the CVs are low. | Actual transit SDs match high planned SDs rather than coming in lower, and 24.76%–37.94% of shipments exceeded `planned_transit_weeks × 7` days . | Weekly fill rates, backorder  and stockouts, and on-hand inventory at international DCs to measure actual service degradation. | **untested** |
| H4 | North American plants are highly stable or lateral transfers are not done properly, as shown from low shipments using the lateral lanes. | NA plants experienced Q2 capacity tightness (CKV 87.98%, SLP 83.45%) 16/17 (>=99%) of 52 weeks, refuting smooth plant stability. Lateral lane SDs (`0.58 d` on `SDC-EDC`, `1.29 d` on `EDC-SDC`) are based on only n = 3 and n = 4 shipments and are too small to rely. | Weekly local stockout events at SDC and EDC to see if local stockouts occurred while partner stock sat unused. | **untested** |
