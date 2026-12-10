# Day 1 data release: Norvane Filtration Group (FICTIONAL, synthetic training data)

| File | Grain | Contents |
|---|---|---|
| nodes.csv | one row per location | 3 plants and 7 distribution centres (DCs) |
| lanes.csv | one row per **directed** lane | source to destination, role, mode, planned transit time in **calendar days** (mean and standard deviation), source priority |
| sku_dc_sourcing.csv | one row per DC x SKU x source priority | which node supplies each SKU at each DC; priority 1 = normal source, 2 = emergency lateral source; has_local_demand = false means the DC holds the SKU only to supply other DCs |
| year1_lane_flow.csv | one row per lane | Year 1 (weeks 1-52: 2023-12-04 to 2024-12-01): number of shipments and units shipped |
| year1_dc_demand.csv | one row per DC | Year 1 customer demand in units (all SKUs are counted in eaches, EA) |

Rules: codes compare exactly; units are eaches; lead times are calendar days; quantities are units, not value.
This release describes structure and Year 1 volumes only. It contains no service, inventory or backorder data.
