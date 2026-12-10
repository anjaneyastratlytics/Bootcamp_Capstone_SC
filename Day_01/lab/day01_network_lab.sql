-- Day 1 lab: optional SQL track (PostgreSQL). Norvane Filtration Group is fictional; the data is synthetic.
-- Run from the lab's data/ folder so the copy paths resolve:
--   psql -v ON_ERROR_STOP=1 -f ../day01_network_lab.sql -d <your local practice database>
-- Creates schema day01 in your own local database. Never run this against a shared or product database.

DROP SCHEMA IF EXISTS day01 CASCADE;
CREATE SCHEMA day01;
SET search_path = day01;
CREATE TABLE nodes (node_code text PRIMARY KEY, node_name text, node_type text, country text, region text);
CREATE TABLE lanes (lane_id text PRIMARY KEY, from_node text, to_node text, lane_role text, transport_mode text,
                    lt_mean_days numeric, lt_sd_days numeric, source_priority int);
CREATE TABLE sku_dc_sourcing (dc_code text, sku text, family text, source_node text, source_priority int, has_local_demand boolean);
CREATE TABLE year1_lane_flow (lane_id text, from_node text, to_node text, shipments int, shipped_units int);
CREATE TABLE year1_dc_demand (dc_code text, skus_with_demand_records int, demand_units int);
\copy nodes FROM 'nodes.csv' WITH (FORMAT csv, HEADER true)
\copy lanes FROM 'lanes.csv' WITH (FORMAT csv, HEADER true)
\copy sku_dc_sourcing FROM 'sku_dc_sourcing.csv' WITH (FORMAT csv, HEADER true)
\copy year1_lane_flow FROM 'year1_lane_flow.csv' WITH (FORMAT csv, HEADER true)
\copy year1_dc_demand FROM 'year1_dc_demand.csv' WITH (FORMAT csv, HEADER true)

-- Task 1 (worked example): lanes whose reverse direction also exists. They are two separate lanes.
SELECT a.lane_id, b.lane_id AS reverse_lane_id
FROM lanes a JOIN lanes b ON a.from_node = b.to_node AND a.to_node = b.from_node
ORDER BY a.lane_id;

-- Task 2 (worked example): echelon = 1 + fewest primary lanes from any plant
WITH RECURSIVE hop AS (
  SELECT node_code, 0 AS hops FROM nodes WHERE node_type = 'PLANT'
  UNION ALL
  SELECT l.to_node, h.hops + 1 FROM hop h JOIN lanes l ON l.from_node = h.node_code AND l.lane_role = 'primary'
)
SELECT node_code, min(hops) + 1 AS echelon FROM hop GROUP BY node_code ORDER BY echelon, node_code;

-- Task 2: TODO count primary inbound and outbound lanes per node and classify source / relay / terminal

-- Task 3b: TODO for each DC, count SKUs with more than one priority-1 source

-- Task 4a: TODO lane CV = lt_sd_days / lt_mean_days (guard against a zero mean with NULLIF)

-- Task 4b: TODO two-lane paths plant -> PDC -> DC: mean = sum of means; SD = sqrt(sum of squared SDs)

-- Task 5: TODO share of Year 1 demand units at DCs that depend on the QMP-PDC lane
