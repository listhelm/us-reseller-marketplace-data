#!/usr/bin/env python3
"""Work out US marketplace seller fees on one sale. Standard library only.

    python3 seller_fees.py --price 50 --shipping 8
    python3 seller_fees.py --price 50 --shipping 8 --tax 4.13 --market ebay --json

Rates were read from each marketplace's own fee page on November 28, 2026.
They cover clothing or general merchandise, a seller with no store or
subscription, and no ads.
"""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP

CHECKED = "2026-11-28"


def cents(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def pct(base, rate):
    return cents(base * Decimal(str(rate)) / 100)


def tiered(total, top_rate):
    """Clothing referral fee: 5% to $15, 10% to $20, then the top rate."""
    return 5 if total <= 15 else 10 if total <= 20 else top_rate


def d(value):
    return Decimal(value)


# Each rule takes the item price, the shipping the buyer pays, and the sales tax.
RULES = {
    "ebay": ("eBay", lambda p, s, t: pct(p + s + t, 13.6) + (d("0.40") if p + s + t > 10 else d("0.30"))),
    "poshmark": ("Poshmark", lambda p, s, t: min(d("2.95"), p) if p <= 15 else pct(p, 20)),
    "mercari": ("Mercari", lambda p, s, t: pct(p + s, 10)),
    "depop": ("Depop", lambda p, s, t: cents(pct(p + s + t, 3.3) + d("0.45"))),
    "whatnot": ("Whatnot", lambda p, s, t: pct(p, 8) + cents(pct(p + s + t, 2.9) + d("0.30"))),
    "etsy": ("Etsy", lambda p, s, t: d("0.20") + pct(p + s, 6.5) + cents(pct(p + s + t, 3) + d("0.25"))),
    "amazon": ("Amazon", lambda p, s, t: d("0.99") + max(d("0.30"), pct(p + s, tiered(p + s, 17)))),
    "walmart": ("Walmart Marketplace", lambda p, s, t: pct(p + s, tiered(p + s, 15))),
    "tiktok": ("TikTok Shop", lambda p, s, t: pct(p + s, 6)),
    "vinted": ("Vinted", lambda p, s, t: d("0.00")),
    "kidizen": ("Kidizen", lambda p, s, t: cents(pct(p, 12) + d("0.95"))),
    "shopify": ("Shopify (own store)", lambda p, s, t: cents(pct(p + s + t, 2.9) + d("0.30"))),
}


def fees(market, price, shipping=0, tax=0):
    price, shipping, tax = (d(str(v)) for v in (price, shipping, tax))
    name, rule = RULES[market]
    total = cents(rule(price, shipping, tax))
    return {
        "marketplace": name,
        "seller_fees": float(total),
        "percent_of_price": float((total / price * 100).quantize(d("0.1"), rounding=ROUND_HALF_UP)),
        "kept_if_shipping_covers_label": float(cents(price - total)),
    }


def main():
    parser = argparse.ArgumentParser(description="US marketplace seller fees on one sale.")
    parser.add_argument("--price", required=True, help="item price in dollars")
    parser.add_argument("--shipping", default="0", help="shipping the buyer pays")
    parser.add_argument("--tax", default="0", help="sales tax the buyer pays")
    parser.add_argument("--market", choices=sorted(RULES), action="append", help="repeat for more than one; all by default")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if d(args.price) <= 0 or d(args.shipping) < 0 or d(args.tax) < 0:
        parser.error("price must be above 0; shipping and tax can't be negative")
    rows = [fees(m, args.price, args.shipping, args.tax) for m in (args.market or RULES)]
    rows.sort(key=lambda row: row["seller_fees"])
    if args.json:
        print(json.dumps({"rates_checked": CHECKED, "results": rows}, indent=2))
        return
    print(f"Rates checked {CHECKED}. Clothing or general merchandise, no store plan, no ads.")
    print("You keep: the price less fees, when the buyer's shipping covers the label.")
    print(f"{'Marketplace':<22}{'Fees':>9}{'Of price':>10}{'You keep':>11}")
    for row in rows:
        print(f"{row['marketplace']:<22}{row['seller_fees']:>9.2f}{row['percent_of_price']:>9.1f}%{row['kept_if_shipping_covers_label']:>11.2f}")


if __name__ == "__main__":
    main()
