# Capstone milestone M2: Strategy fit, BOM requirement and lead-time/capacity profile

**Analyst:** _Anjaneya_  **Date:** _14/12/2026_  **Data:** Day 2 release (Norvane, fictional; Year 1)

## 1. Strategy fit (Task 1)

| DC | Make-to-stock fits | Order-driven candidates | Insufficient history / no demand |
|---|---|---|---|
| AUS | 7 |	9 |	0 | 2 |
|EDC|	11	|17|	1|	1|
|JHB|	7	|12	|1	|1|
|PDC|	14	|17	|1	|1|
|PUN|	6	|12	|2|	2|
|SDC	|12	|15	|1|	1|
|SHA	|10	|7	|0|	0|

What you would need to know before moving an item away from make-to-stock:

## 2. MRP grid: MED-HYD at QMP, m² (Task 2)

| Week | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|
| Gross requirement |97.65	|213.75	|425.25	|800.55	|276.3	|547.65	|408.15 |
| Scheduled receipts |0.00	|500.00	|0.00	|0.00	|0.0	|0.00	|0.00|
| Projected on hand |167.35	|453.60	|28.35	|27.80	|251.5	|203.85	|295.70|
| Net requirement |0.00	|0.00	|0.00	|772.20	|248.5	|296.15	|204.30|
| Planned receipt |0.00	|0.00	|0.00	|800.00	|500.0	|500.00	|500.00|
| Planned order release (week) |38	|39	|40	|41	|42	|43	|44|

Past-due releases (if any):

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

1. Strategy: Across all seven DCs, 89 SKU-DC pairs fit an order-driven model, 67 fit make-to-stock, and 14 have insufficient history or no demand.
2. Materials: MED-HYD at QMP has zero past-due releases and requires planned order releases of 800.00 m² in Week 41 and 500.00 m² per week in Weeks 42–44 to meet requirements.
3. Lead time and capacity: Actual transit averages match planned means across all 11 lanes, though 21.15%–37.94% of shipments exceed planned weeks on SLP-SDC and the four PDC export lanes, while plant utilization peaks in Q2 (QMP at 93.06%, CKV at 87.98%, and SLP at 83.45%).

## 5. Hypothesis register update

Carry your M1 hypotheses forward. Today's data can add evidence about planned lead times and capacity in Year 1 only. Keep every status honest: **untested**, **supported** or **rejected**, each with its evidence.
