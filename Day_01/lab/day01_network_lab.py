"""Day 1 lab starter: Reading the Norvane network (fictional company, synthetic data).

Run from this folder:  python day01_network_lab.py
Needs: pandas. Fill in each TODO. Task 1 is done as a worked example.
"""
import math
import pathlib

import pandas as pd

DATA = pathlib.Path(__file__).resolve().parent / "data"
nodes = pd.read_csv(DATA / "nodes.csv")
lanes = pd.read_csv(DATA / "lanes.csv")
sourcing = pd.read_csv(DATA / "sku_dc_sourcing.csv")
flow = pd.read_csv(DATA / "year1_lane_flow.csv")
demand = pd.read_csv(DATA / "year1_dc_demand.csv")

node_type = dict(zip(nodes.node_code, nodes.node_type))
primary = lanes[lanes.lane_role == "primary"]
primary_edges = list(zip(primary.from_node, primary.to_node))      # directed: (from, to)


# ---------------------------------------------------------------- helpers (graph utilities, already written)
def reachable_from_plants(edges, removed=None):
    """Nodes reachable along directed edges from any plant, optionally with one node removed."""
    plants = [n for n, t in node_type.items() if t == "PLANT" and n != removed]
    seen, stack = set(plants), list(plants)
    while stack:
        u = stack.pop()
        for a, b in edges:
            if a == u and b != removed and b not in seen:
                seen.add(b)
                stack.append(b)
    return seen


def hops_from_plants(edges):
    """Fewest directed lanes from any plant to each node (plants = 0)."""
    hops = {n: 0 for n, t in node_type.items() if t == "PLANT"}
    frontier = list(hops)
    while frontier:
        nxt = []
        for u in frontier:
            for a, b in edges:
                if a == u and b not in hops:
                    hops[b] = hops[u] + 1
                    nxt.append(b)
        frontier = nxt
    return hops


# ---------------------------------------------------------------- Task 1 (worked example): check the data
print("Task 1: data checks")
pairs = set(zip(lanes.from_node, lanes.to_node))
print("  nodes:", len(nodes), "| plants:", (nodes.node_type == "PLANT").sum(), "| DCs:", (nodes.node_type == "DC").sum())
print("  lanes:", len(lanes), "| primary:", len(primary), "| lateral:", (lanes.lane_role == "lateral").sum())
print("  unknown endpoints:", (~lanes.from_node.isin(nodes.node_code)).sum() + (~lanes.to_node.isin(nodes.node_code)).sum())
print("  duplicate directed lanes:", lanes.duplicated(["from_node", "to_node"]).sum())
print("  lanes whose reverse also exists:", sorted(f"{a}->{b}" for a, b in pairs if (b, a) in pairs))

# ---------------------------------------------------------------- Task 2: roles and echelons
print("\nTask 2: roles and echelons")
hops = hops_from_plants(primary_edges)
# TODO: build one row per node with primary_in, primary_out, echelon (= hops + 1) and role
#       role: 'source' for plants, 'relay' for DCs with primary_out > 0, otherwise 'terminal'
roles = None
print(roles)

# ---------------------------------------------------------------- Task 3: dependency
print("\nTask 3: dependency")
# (a) TODO: for each DC, list the nodes v for which  dc not in reachable_from_plants(primary_edges, removed=v)
critical = None
print(critical)
# (b) TODO: for SDC, count SKUs with more than one priority-1 source
# (c) TODO: for SDC SKUs with a priority-2 (lateral) source, compare the lateral DC's own priority-1 source
#           with SDC's priority-1 source for the same SKU. How many are the same plant?

# ---------------------------------------------------------------- Task 4: lead time and variability
print("\nTask 4: lead time")
# (a) TODO: add a column cv = lt_sd_days / lt_mean_days and sort descending
# (b) TODO: for each plant -> DC path (one or two lanes), mean = sum of means; sd = sqrt(sum of sd**2)
#           Also compute the (wrong) sum of SDs to see the difference.

# ---------------------------------------------------------------- Task 5: exposure and flow
print("\nTask 5: exposure and flow")
# TODO: share of Year 1 demand units at DCs whose supply depends on the QMP->PDC lane (PDC itself and every DC
#       that is critical on PDC); busiest lane by units; lowest-volume primary lane

# ---------------------------------------------------------------- Task 6: write your hypotheses in capstone-M1-template.md
