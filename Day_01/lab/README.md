# Day 1 lab: Reading the Norvane network (35 minutes)

**Business question.** Where is Norvane's supply network structurally exposed, and what should we test first?

You are the analyst on a new engagement. Before anyone looks at service KPIs, the engagement lead wants a fact base on
the network structure and a short list of hypotheses to test. Your output is the first capstone milestone (M1). You will
extend it on later days.

> Norvane Filtration Group is a **fictional** company. All data is synthetic training data.

## Inputs (folder `data/`)

| File | What it holds |
|---|---|
| `nodes.csv` | 3 plants and 7 DCs |
| `lanes.csv` | 11 **directed** lanes; planned transit time in calendar days (mean, standard deviation); `lane_role` primary or lateral |
| `sku_dc_sourcing.csv` | Which node supplies each SKU at each DC: priority 1 is the normal source, priority 2 the emergency lateral source |
| `year1_lane_flow.csv` | Year 1 shipments and units shipped per lane |
| `year1_dc_demand.csv` | Year 1 customer demand in units per DC (every SKU is counted in eaches) |

Read `data/README.md` for grain and units.

## Tools

Use the Python starter `day01_network_lab.py`; it needs pandas. Run it with `python day01_network_lab.py` from this folder.
It already loads the data, runs Task 1 as a worked example, and provides two graph helpers. Fill in the `TODO` blocks.

First time? Follow `SETUP.md` to install Python and pandas (about 10 minutes). No database is needed.

An optional SQL track is in `day01_network_lab.sql`. To practise it without installing PostgreSQL, run
`python run_sql.py`: it starts a private practice database on your laptop and loads `data/` (see `SETUP.md`, section 4).
Excel is acceptable for Tasks 4 and 5.

## Tasks

| # | Minutes | Task | Answer this |
|---|---|---|---|
| 1 | 3 | **Check the data** (done for you; read the output) | Are all lane endpoints known nodes? Are any directed lanes duplicated? Which pair of nodes has lanes in both directions, and why are those two separate lanes? |
| 2 | 6 | **Roles and echelons** | For each node, count primary inbound and outbound lanes. Classify each as source (plant), relay (DC with outbound primary lanes) or terminal (DC without). Which node is the only relay? How many echelons does the network have? |
| 3 | 8 | **Dependency** | (a) For each DC, which upstream nodes is it *critical* on? A node is critical if removing it leaves the DC with no primary path from any plant. Use the helper. (b) SDC has two inbound plants. Does each SKU at SDC have an alternative *primary* source? (c) For SDC SKUs with a lateral backup (EDC), does the backup draw that SKU from the same plant? What failure does the lateral link protect against, and what failure does it not? |
| 4 | 6 | **Lead time and variability** | (a) Compute CV = SD / mean for each lane. Which lanes have the highest CV, and do they also have the largest absolute variability? (b) For each plant-to-DC path, compute the mean transit days (add the means) and the SD. Assume independent legs: SD = sqrt(sum of variances), **not** the sum of SDs. |
| 5 | 4 | **Exposure and flow** | What share of Year 1 demand units sits at DCs whose supply depends on the QMP→PDC lane? Which lane carries the most units? Which primary lane carries the fewest units, and is it less critical because of that? |
| 6 | 8 | **Hypotheses (milestone M1)** | Write 3–5 hypotheses in `capstone-M1-template.md`. Each states a *structural* exposure, why the structure makes it plausible, the evidence needed to confirm or reject it (data, metric, grain), and its status: **untested**. |

## Deliverable: capstone milestone M1

Submit `capstone-M1-template.md`, completed with:
1. A network fact base: node and lane counts, roles, echelons, critical upstream nodes, path lead times.
2. A hypothesis register of 3–5 rows.
3. Five manager-ready bullets: structure, the most critical node, the riskiest path, what volume does and does not tell
   us, and what to test first.

## Review checklist (self-check before submitting)

- [ ] Lane direction preserved; SDC→EDC and EDC→SDC treated as two lanes.
- [ ] Lead-time units stated (calendar days); SDs combined through variances.
- [ ] "Connected" not confused with "dependent"; node-level redundancy not confused with SKU-level redundancy.
- [ ] Volume and structural criticality interpreted separately.
- [ ] Every hypothesis is labelled **untested**. Nothing in today's data shows a service failure; structure is
      exposure, not evidence of failure.
