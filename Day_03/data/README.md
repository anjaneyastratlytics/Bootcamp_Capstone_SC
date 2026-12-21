# Day 3 data release: Norvane Filtration Group (FICTIONAL, synthetic training data)

Year 1 only. Quantities in eaches unless stated; dates ISO yyyy-mm-dd.

| File | Grain | Contents |
|---|---|---|
| review_snapshot_EDC_NV-AIR-101.csv | week | The planner's view of NV-AIR-101 at EDC at each weekly review, **after** that week's receipts and customer shipments and **before** the new order: on hand, backorders, in transit (shipped by CKV, not yet received), on order (requested, not yet shipped), and the order actually raised |
| sku_master.csv | SKU | includes pack size (orders are whole packs) |
| suppliers.csv, components.csv | supplier; component | supplier names; component lead times (weeks), MOQ and pack quantity |
| year1_po_lines.csv | purchase-order line | supplier, plant, component, order date, promised date, ordered quantity |
| year1_goods_receipts.csv | receipt | receipts against PO lines (a line can be received in more than one receipt) |

Replenishment policy for the snapshot SKU: periodic review every week; order-up-to level from the trailing 26 weeks of demand (including the review week), protection period = planned transit weeks of lane CKV-EDC + 1 review week = 2 weeks; cycle-service target 95% (z = 1.645); orders rounded up to whole packs of 4.
