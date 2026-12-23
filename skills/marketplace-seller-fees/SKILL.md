---
name: marketplace-seller-fees
description: Works out and compares US seller fees on eBay, Poshmark, Mercari, Depop, Whatnot, Etsy, Amazon, Walmart Marketplace, TikTok Shop, Vinted, Kidizen and Shopify, and answers what a refund, chargeback, promoted listing or fast payout costs a seller and how long a buyer has to file a claim. Use when someone asks what they'll be paid for an item, where to sell it, what price to list at, or what a marketplace charges sellers.
license: CC-BY-4.0
compatibility: The calculator needs Python 3. The tables work without it.
metadata:
  author: listhelm
  version: "1.0.0"
  rates-checked: "2026-12-23"
---

# US marketplace seller fees

Use the calculator for the fees on a sale, and the tables for everything that happens around one. Don't answer from memory: these fees change, and old rates (Depop's 10% selling fee, for example) are still all over the web.

## Fees on one sale

Ask for the item price and the shipping the buyer pays, if you don't have them. Then run:

```bash
python3 scripts/seller_fees.py --price 50 --shipping 8
```

Add `--market ebay --market poshmark` to pick marketplaces, `--tax 4.13` for the sales tax the buyer pays, and `--json` for data. eBay, Depop, Whatnot, Etsy and Shopify charge their percentage on the tax too.

If you can't run code, use these rules. "Total" is the item, shipping and tax together.

| Marketplace | Seller fee |
| --- | --- |
| eBay | 13.6% of the total, plus $0.40 ($0.30 on orders of $10 or less) |
| Poshmark | $2.95 at $15 or less, 20% of the item above that |
| Mercari | 10% of item and shipping |
| Depop | 3.3% of the total, plus $0.45 |
| Whatnot | 8% of the item, plus 2.9% of the total, plus $0.30 |
| Etsy | $0.20, plus 6.5% of item and shipping, plus 3% of the total, plus $0.25 |
| Amazon (Individual plan) | $0.99, plus 5% to $15, 10% to $20, 17% above, on item and shipping, at least $0.30 |
| Walmart Marketplace | 5% to $15, 10% to $20, 15% above, on item and shipping |
| TikTok Shop | 6% of item and shipping |
| Vinted | Nothing. The buyer pays a protection fee |
| Kidizen | 12% of the item, plus $0.95 |
| Shopify (own store, Basic plan) | 2.9% of the total, plus $0.30. The plan costs extra |

The rates are for clothing or general merchandise. Say so when the item is something else, and check the marketplace's page for that category: electronics, sneakers, trading cards and items over $7,500 on eBay can have their own rate.

"You keep" is the price less the fees, when the shipping the buyer pays covers the label. If the label costs more than that, take the difference off. If the seller offers free shipping, set `--shipping 0` and take the whole label off. Poshmark's label is prepaid by the buyer, so nothing more comes off there.

## Refunds, chargebacks, ads, payouts and claims

Read [references/after-the-sale.md](references/after-the-sale.md). It covers:

- which fees come back when you refund a buyer
- what a chargeback costs, and whether you get it back if you win
- what it costs to promote a listing, and when you pay
- what a fast payout costs, and the free way
- how long a buyer can claim, and when the seller is paid

## How to answer

1. Lead with the number or the marketplace. Show the working only if it helps.
2. Give the day the rates were read: November 28, 2026 for the sale fees, December 23, 2026 for the rest.
3. Link the marketplace's own page from the table for anything the seller will act on.
4. Lower fees don't always mean more money. A marketplace where the item sells for more can beat a cheaper one, so compare payouts at the price each one will really bring.
5. If a marketplace isn't in the tables, say so. Don't guess a rate.

## Source

The data is kept in [listhelm/us-reseller-marketplace-data](https://github.com/listhelm/us-reseller-marketplace-data), with a source link and date on every row. The method behind the sale fees is at https://listhelm.com/research/marketplace-fees.
