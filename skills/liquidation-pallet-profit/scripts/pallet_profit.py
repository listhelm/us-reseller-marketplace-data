#!/usr/bin/env python3
"""Profit on a liquidation pallet, and the most you can bid. Standard library only.

    python3 pallet_profit.py --bid 400 --premium 10 --freight 180 --units 60 \
        --sellable 70 --avg-price 22 --selling-fees 15 --target-margin 25
"""
import argparse
import json


def pallet(bid, premium, freight, other, units, sellable, avg_price, selling_fees, per_item):
    sold = units * sellable / 100
    sales = sold * avg_price
    fees = sales * selling_fees / 100
    handling = sold * per_item
    landed = bid * (1 + premium / 100) + freight + other
    profit = sales - fees - handling - landed
    return {
        "items_sold": round(sold, 1),
        "sales": round(sales, 2),
        "selling_fees": round(fees, 2),
        "packing_and_labels": round(handling, 2),
        "landed_cost": round(landed, 2),
        "landed_cost_per_sold_item": round(landed / sold, 2) if sold else None,
        "profit": round(profit, 2),
        "margin_percent": round(profit / sales * 100, 1) if sales else None,
        "return_percent": round(profit / landed * 100, 1) if landed else None,
    }


def max_bid(premium, freight, other, units, sellable, avg_price, selling_fees, per_item, target_margin):
    """The bid that leaves exactly `target_margin` percent of sales as profit."""
    sold = units * sellable / 100
    sales = sold * avg_price
    room = sales * (1 - selling_fees / 100 - target_margin / 100) - sold * per_item - freight - other
    return round(max(0.0, room / (1 + premium / 100)), 2)


def main():
    p = argparse.ArgumentParser(description="Profit on a liquidation pallet, and the most you can bid.")
    p.add_argument("--bid", type=float, required=True, help="winning bid in dollars")
    p.add_argument("--premium", type=float, default=0, help="buyer's premium, percent of the bid")
    p.add_argument("--freight", type=float, default=0)
    p.add_argument("--other", type=float, default=0, help="other one-off costs, such as liftgate or dump fees")
    p.add_argument("--units", type=float, required=True, help="items on the pallet")
    p.add_argument("--sellable", type=float, required=True, help="percent of items you expect to sell")
    p.add_argument("--avg-price", type=float, required=True, help="average price of the ones that sell")
    p.add_argument("--selling-fees", type=float, default=0, help="marketplace fees, percent of sales")
    p.add_argument("--per-item", type=float, default=0, help="packing and labels you pay for, per item sold")
    p.add_argument("--target-margin", type=float, default=0, help="profit you want, percent of sales")
    a = p.parse_args()
    percents = (a.premium, a.sellable, a.selling_fees, a.target_margin)
    if min(a.bid, a.freight, a.other, a.units, a.avg_price, a.per_item, *percents) < 0:
        p.error("numbers can't be negative")
    if a.sellable > 100 or a.selling_fees > 100 or a.target_margin > 100:
        p.error("sellable, selling fees and target margin are percents, up to 100")
    shared = dict(premium=a.premium, freight=a.freight, other=a.other, units=a.units, sellable=a.sellable,
                  avg_price=a.avg_price, selling_fees=a.selling_fees, per_item=a.per_item)
    out = pallet(bid=a.bid, **shared)
    out["max_bid_for_target_margin"] = max_bid(target_margin=a.target_margin, **shared)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
