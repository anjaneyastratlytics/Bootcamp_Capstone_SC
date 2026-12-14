# Day 2 data release: Norvane Filtration Group (FICTIONAL, synthetic training data)

Year 1 only (weeks 1-52, 2023-12-04 to 2024-12-01). Quantities in eaches (EA) unless the unit column says otherwise (filter media is in square metres, M2). Transit times are calendar days; `planned_transit_weeks` is the planning value in whole weeks.

| File | Grain | Contents |
|---|---|---|
| nodes.csv, lanes.csv | location; directed lane | as Day 1, plus `planned_transit_weeks` |
| sku_master.csv | SKU | family, unit cost and list price (USD per EA), pack size, MOQ, making plant for North America (`na_make_plant`, supplies SDC and EDC) and for international supply (`intl_make_plant`, supplies PDC and the four international DCs) |
| year1_customer_demand_weekly.csv | week x DC x SKU | customer demand; an explicit 0 is a week with no demand; a missing row means the series did not exist yet |
| year1_shipments.csv | shipment | lane, SKU, ship week, actual transit days, units |
| year1_plant_production_weekly.csv | plant x SKU x week | units produced (no row = nothing produced) |
| year1_plant_capacity_weekly.csv | plant x week | maximum units the plant can produce in the week, all SKUs |
| components.csv, bom_lines.csv | component; parent x child | two-level bill of materials: finished SKU -> cartridge (made) + gasket; cartridge -> media, core, 2 end caps. Lead times in weeks |
| qmp_production_plan_weeks41_48.csv | SKU x week | QMP's production plan (the master production schedule) for weeks 41-48 |
| qmp_component_on_hand_end_week40.csv | component | QMP component stock at the end of week 40 (component base unit) |
| qmp_scheduled_receipts.csv | purchase order | open purchase orders due at QMP, by due week |

**Money fields (USD, one currency, per EA, constant over the three years).**

| Field | Meaning | Use it for | Do not use it as |
|---|---|---|---|
| `unit_cost_usd` | Standard cost of one EA | Inventory value (units on hand x cost) and holding cost | A selling price |
| `unit_price_usd` | List selling price of one EA, before discounts, rebates and freight | Value of demand at list price ("how much revenue depends on it") | Realised revenue: no invoices or discounts are in the data |
| (derived) price - cost | Gross margin per EA at list price | A rough ranking of margin at stake | Realised margin |
