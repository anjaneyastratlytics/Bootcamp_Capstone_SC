# Capstone milestone M1: Network fact base and structural hypothesis register

**Analyst:** ____________  **Date:** ____________  **Data:** Day 1 release (Norvane Filtration Group, fictional; Year 1)

## 1. Network fact base

| Item | Value |
|---|---|
| Nodes (plants / DCs) | 10 total (3 plants / 7 DCs) |
| Directed lanes (primary / lateral) | 11 total (9 primary / 2 lateral) |
| Echelons | 3 (Echelon 1: QMP, SLP, CKV; Echelon 2: PDC, SDC, EDC; Echelon 3: AUS, JHB, PUN, SHA) |
| Relay node(s) | PDC (1 primary inbound, 4 primary outbound) |
| DCs with a single primary inbound source | 5 (PDC, AUS, JHB, PUN, SHA) |
| Critical upstream nodes per DC (from Task 3a) | PDC: [QMP]; AUS, JHB, PUN, SHA: [QMP, PDC]; SDC, EDC: [] |
| Longest plant-to-DC path: mean days, SD days | QMP→PDC→AUS: 43.0 mean days, 7.16 SD days |
| Share of Year 1 demand units dependent on QMP→PDC | 51.47% (covering PDC, AUS, JHB, PUN, SHA) |

## 2. Structural hypothesis register

Structure shows **exposure**, not failure. Every hypothesis starts as *untested*. Later days add evidence.

| ID | Hypothesis (structural exposure) | Why the structure makes it plausible | Evidence needed to confirm or reject (data, metric, grain, period) | What result would reject it | Status |
|---|---|---|---|---|---|
| H1 | All international DCs are single sourced through QMP or PDC, thus making them critical nodes for the entire market. If either fails or causes delay, can impact the entire international market and a large share of the entire structure. | DCs not reachable from Plants without PDC: {'JHB', 'AUS', 'PUN', 'SHA'}. DCs not reachable from Plants without QMP: {'JHB', 'PDC', 'SHA', 'AUS', 'PUN'}. Share of Year 1 demand units at DCs whose supply depends on the QMP->PDC lane:  51.46731066704549. Share of Year 1 shippped units via the QMP->PDC lane:  60.51687184747164 | Historical service levels and lane transit delays at QMP, PDC, and international DCs | QMP→PDC demonstrates high reliability with minimal delays, and PDC/international DCs maintain target service levels | untested |
| H2 | North American DCs (SDC, EDC) have hidden SKU-level single-source exposure. Any disruption at either plant can cause shortages at both DCs. | Even though both DCs connect to both plants, 0 SKUs are dual-sourced (21 SKUs exclusive to CKV, 16 exclusive to SLP), and the lateral backups share the same upstream plant. | SKU-level demands and shipments records at SDC, EDC, CKV, and SLP | Exclusive SKUs represent negligible demand volume, or plant disruptions at CKV/SLP do not cause stockouts for SDC and EDC | untested |
| H3 | International DCs will show worst service levels or high inventory costs compared to other North American DCs, based on absolute SD even though the CVs are low. | International paths have the highest absolute lead-time variability (SD 6.18–8.14 days) despite lower CVs (0.16–0.23 vs 0.30–0.33 on NA lanes). | Actual transit-time history and service levels | International DCs maintain service levels or actual transit-time SD is lower than planned SD. | untested |
| H4 | North American plants are highly stable or lateral transfers are not done properly, as shown from low shipments using the lateral lanes. | Lateral lanes (SDC→EDC and EDC→SDC) recorded only 3 and 4 shipments (108 units each) in Year 1 | Stockout events at SDC and EDC | SDC and EDC have very low local stockouts (meaning lateral transfers weren't needed) | untested |

## 3. Manager-ready interpretation (five bullets, one line each)

1. Structure: Norvane operates a 3-echelon, 10-node network split into two major markets one home at North America (2 Plants and 2 DCs) and one International (1 plant, 1 relay DC, and 4 terminal DCs).
2. Most critical node and why: PDC (along with QMP) is the most critical node because it is the only relay for four international DCs, with 51.47% of demand units and 60.52% of shipped units in Year 1.
3. Riskiest path (lead time and variability): QMP→PDC→AUS has the longest mean transit time (43.0 days, SD 7.16 days), while QMP→PDC→PUN carries the highest absolute variability (35.0 days, SD 8.14 days)
4. What volume tells us, and what it does not: QMP→PDC is the busiest lane (174859 units) and PDC with 100537 demand units is the most relied DC. It doesn't tell us the associated financial value or the performance quality (order fulfilling).
5. What to test first, and with which data: Test QMP→PDC reliability and international lane performance using actual transit times and service levels.

## 4. Assumptions and limitations

- Lane transit times are planned values (mean and SD, calendar days). Actual transit history is not yet analysed.
- Path SD assumes independent legs.
- Units are eaches summed across SKUs. This is a volume indicator, not value.
