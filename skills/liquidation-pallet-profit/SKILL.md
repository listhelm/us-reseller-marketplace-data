---
name: liquidation-pallet-profit
description: Works out the profit on a liquidation or return pallet, truckload or auction lot, and the most to bid for a target margin, counting the buyer's premium, freight, unsellable items and selling fees. Also gives the buyer fees, payment deadlines and claim windows on B-Stock, Liquidation.com, GovDeals, Direct Liquidation, Via Trading, 888 Lots and PalletFly. Use when someone asks if a pallet is worth it, what to bid, or what a liquidation site charges.
license: CC-BY-4.0
compatibility: The calculator needs Python 3.
metadata:
  author: listhelm
  version: "1.0.0"
  data-checked: "2026-12-23"
---

# Liquidation pallet profit

The bid is only part of what a pallet costs. Count the premium, the freight and the items that won't sell before you call it a deal.

## Run the numbers

```bash
python3 scripts/pallet_profit.py --bid 400 --premium 10 --freight 180 --units 60 \
  --sellable 70 --avg-price 22 --selling-fees 15 --target-margin 25
```

It prints the landed cost, cost per item sold, profit, margin, and the highest bid that still leaves the target margin. `--other` adds one-off costs and `--per-item` adds packing or labels.

The numbers above only show the format. Use the person's own, and ask for the ones that move the answer most:

- **Freight.** Get a real quote to their address.
- **Percent sellable.** It depends on the condition grade: untested returns lose more than overstock. If they don't know, run a low and a high case and show both.
- **Average selling price.** Use sold prices for that kind of item. The retail value on the manifest isn't what it sells for used.
- **Selling fees.** Take the rate for their marketplace. The marketplace-seller-fees skill in this repo works it out.

## What each site charges

Read [references/liquidation-sites.md](references/liquidation-sites.md) for the buyer's premium, payment deadline and claim window on eight sites. Many auctions set their own premium, so check the listing too.

## How to answer

1. Say whether it makes money at that bid, and the most they should pay.
2. Name the assumption that would flip the answer, usually freight or percent sellable.
3. Tell them how long they have to report a shortage or damage on that site. Liquidation.com gives 3 business days, and a GovDeals sale is final once they take the item away.
4. Sales tax can apply to the purchase unless they give the site a resale certificate.

## Source

The site fees are kept in [listhelm/us-reseller-marketplace-data](https://github.com/listhelm/us-reseller-marketplace-data) with a source and date on every row. A pallet calculator you can use in the browser is at https://listhelm.com/pallet-roi.
