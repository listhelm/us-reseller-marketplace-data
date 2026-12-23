# US reseller marketplace data: seller fees, buyer claim windows, liquidation buyer fees and resale certificates

What eBay, Poshmark, Mercari, Depop, Whatnot and other US marketplaces take from a sale, how long a buyer has to file a claim, what liquidation sites add to a winning bid, and which certificate each state uses for tax-free buying. Every row in the data files carries the page it came from and the day we read it.

CSV and JSON, free to reuse with credit. Maintained by [ListHelm](https://listhelm.com), crosslisting and inventory software for resellers.

## Seller fees on a $50 sale

Buyer pays $8 shipping. No sales tax, store subscription or ads. Clothing or general merchandise. Read November 28, 2026.

| Marketplace | Seller fees | Share of price | Paid out, before the shipping label |
| --- | --- | --- | --- |
| Vinted | $0.00 | 0.0% | $58.00 |
| Shopify (own store) | $1.98 | 4.0% | $56.02 |
| Depop | $2.36 | 4.7% | $55.64 |
| TikTok Shop | $3.48 | 7.0% | $54.52 |
| Mercari | $5.80 | 11.6% | $52.20 |
| Etsy | $5.96 | 11.9% | $52.04 |
| Whatnot | $5.98 | 12.0% | $52.02 |
| Kidizen | $6.95 | 13.9% | $51.05 |
| eBay | $8.29 | 16.6% | $49.71 |
| Walmart Marketplace | $8.70 | 17.4% | $49.30 |
| Poshmark | $10.00 | 20.0% | $48.00 |
| Amazon | $10.85 | 21.7% | $47.15 |

[data/marketplace-fees.csv](data/marketplace-fees.csv) has the same sale at $10, $25, $50, $100 and $250, with every fee line. Method and charts: https://listhelm.com/research/marketplace-fees

## How long a buyer can claim, and when the seller is paid

For an item that arrived but isn't as described. Read 2026-12-23.

| Marketplace | Claim window | Exception | Seller is paid |
| --- | --- | --- | --- |
| [eBay](https://www.ebay.com/help/policies/ebay-money-back-guarantee-policy/ebay-money-back-guarantee-policy?id=4210) | 30 days after the estimated or actual delivery date, or the seller’s own return window if that is longer. | Trading cards, coins, bullion and items sold for parts with no returns: 3 days after delivery. | Daily payouts start within 2 business days after the buyer’s payment is confirmed. Banks usually take 1 to 3 more. |
| [Poshmark](https://support.poshmark.com/s/article/417290978?language=en_US) | 3 days after delivery. | With no case opened by then, the order is accepted automatically. | When the buyer accepts the order, or within 3 days of delivery. |
| [Mercari](https://www.mercari.com/us/help_center/article/67/) | 72 hours after the carrier confirms delivery. | Rating the order ends the window early. | When the buyer rates the order, or after the 72 hours. |
| [Depop](https://depophelp.zendesk.com/hc/en-gb/articles/360038461713-Depop-Protection-for-buyers) | 30 days from the day of purchase, not delivery. |  | 2 business days after delivery, or 10 business days after the sale, whichever comes first. |
| [Whatnot](https://help.whatnot.com/hc/en-us/articles/360061194552-Whatnot-Buyer-Protection) | 14 days from delivery or 30 days from purchase, whichever comes first. | Sports and trading cards, coins, sneakers, streetwear and luxury: 7 days. Plants and fresh food: 2 days. Suspected fakes: 30 days from receipt. | 1 to 4 business days after you ask for a payout, once the earnings are available. |
| [Etsy](https://help.etsy.com/hc/en-us/articles/5745586898199-How-to-Open-a-Case) | 30 days from the estimated delivery date. | The buyer has to ask the shop for help first, then wait 48 hours before opening a case. | Every Monday by default for a new shop. Deposits can take 1 to 5 business days to show up. |
| [Facebook Marketplace](https://www.facebook.com/legal/merchant_policies) | 7 days after delivery, on orders paid through checkout. | The buyer has to contact the seller within 3 days of delivery, and the seller has 2 days to answer. An unauthorized payment can be claimed for 60 days. | 15 days after you mark the item shipped, or 5 days after delivery is confirmed, plus up to 5 days for the bank. |
| [Vinted](https://www.vinted.com/help/1349/1356-item-is-significantly-not-as-described) | 2 days after Vinted tells the buyer the package should have arrived. | Pressing “Everything is OK” ends the window early. | When the buyer presses “Everything is OK”, or after the 2 days. |

Data: [CSV](data/buyer-claim-windows.csv), [JSON](data/buyer-claim-windows.json).

## What liquidation sites add to a winning bid

Read 2026-12-23. The B-Stock Supply row comes from saved copies of its pages, because its site was down that day. Each B-Stock storefront sets its own terms, so don't apply one's fee to another.

| Site | Buyer fee | Note | Claim window |
| --- | --- | --- | --- |
| [B-Stock Supply](https://bstock.com/supplystore/how-to-buy/) | 10% buyer’s premium on every auction. | If the seller arranges shipping, a flat rate is added. | 5 business days from delivery. |
| [Liquidation.com](https://www.liquidation.com/c/HowToCalculateAuctionCosts) | 5% to 10% buyer’s premium, set by seller and listing. | Paying late costs 15% of the lot price or $200, whichever is more. | 3 business days after delivery, if the site arranged the shipping. |
| [GovDeals](https://www.govdeals.com/en/content/termsandconditions/1?companyName=GovDeals) | Set by each auction. Any buyer’s premium is shown in the bid box. | Each agency selling there writes its own terms. The deadlines here are for GovDeals’ own sales. | Before you take the item away. After that the sale is final. |
| [Direct Liquidation](https://help.directliquidation.com/hc/en-us/articles/360045571132-Are-there-any-fees-associated-with-the-different-payment-methods) | 3% on credit card payments. Its terms name no buyer’s premium. |  | Normally 5 business days after receipt. Arrange your own shipping and you give up the right to dispute. |
| [Via Trading](https://www.viatrading.com/how-it-works/payment-options) | 3% on credit card and PayPal payments. | If an auction has a buyer’s premium, the listing shows it. | 7 days after you receive it. |
| [Walmart on B-Stock](https://docserv.bstock.com/v1/documents/665627b20cf8b3936343004b) | Its purchase terms name no buyer’s premium. | Win and don’t pay, and getting your account back costs $100 to $1,000. | 5 calendar days after the load leaves Walmart’s site. |
| [888 Lots](https://888lots.com/pages/faq) | Its FAQ names no buyer’s premium. | Lots ship at a flat $12 a box. | 3 business days after you receive it, for shortages and shipping errors. |
| [PalletFly](https://www.palletfly.com/article/customer-faq) | Its FAQ names no buyer’s premium. | Its warehouse can charge for prep and labels. | 30 days from delivery, with proof within 7 days of opening the claim. |

Data: [CSV](data/liquidation-buyer-fees.csv), [JSON](data/liquidation-buyer-fees.json). Pallet profit calculator: https://listhelm.com/pallet-roi

## Resale certificates by state

All 50 states and DC: the certificate's name and form number, the permit behind it, its cost and whether it expires. A blank cell means the pages we read didn't say.

Data: [CSV](data/resale-certificates-by-state.csv), [JSON](data/resale-certificates-by-state.json). Steps for each state: https://listhelm.com/reseller-taxes/resale-certificate

## Corrections

Marketplaces change fees often. Open an issue with a link to the official page and we'll update the row and its date.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit ListHelm with a link to https://listhelm.com/research/marketplace-fees.
