# US reseller marketplace fees and rules: eBay, Poshmark, Mercari, Depop, Whatnot, Etsy and more

What eBay, Poshmark, Mercari, Depop, Whatnot and other US marketplaces take from a sale, what they give back when you refund, what a chargeback, an ad or a fast payout costs, how long a buyer has to file a claim, what liquidation sites add to a winning bid, and which certificate each state uses for tax-free buying. Every row in the data files carries the page it came from and the day we read it.

CSV and JSON, free to reuse with credit. Maintained by [ListHelm](https://listhelm.com), crosslisting and inventory software for resellers.

## Seller fees on a $50 sale

Buyer pays $8 shipping. No sales tax, store subscription or ads. Clothing or general merchandise. Read November 28, 2026.

| Marketplace | Seller fees | Share of price | You keep, if the $8 covers the label |
| --- | --- | --- | --- |
| Vinted | $0.00 | 0.0% | $50.00 |
| Shopify (own store) | $1.98 | 4.0% | $48.02 |
| Depop | $2.36 | 4.7% | $47.64 |
| TikTok Shop | $3.48 | 7.0% | $46.52 |
| Mercari | $5.80 | 11.6% | $44.20 |
| Etsy | $5.96 | 11.9% | $44.04 |
| Whatnot | $5.98 | 12.0% | $44.02 |
| Kidizen | $6.95 | 13.9% | $43.05 |
| eBay | $8.29 | 16.6% | $41.71 |
| Walmart Marketplace | $8.70 | 17.4% | $41.30 |
| Poshmark | $10.00 | 20.0% | $40.00 |
| Amazon | $10.85 | 21.7% | $39.15 |

[data/marketplace-fees.csv](data/marketplace-fees.csv) has the same sale at $10, $25, $50, $100 and $250, with every fee line. Method and charts: https://listhelm.com/research/marketplace-fees

## Do you get your selling fees back when you refund a buyer?

Usually most of them. Depop gives back every fee. Amazon and TikTok Shop keep 20% of the referral fee, up to $5. eBay keeps its per-order fee when something was wrong with the item, and Shopify keeps the whole card fee.

| Marketplace | You get back | It keeps |
| --- | --- | --- |
| [Depop](https://depophelp.zendesk.com/hc/en-gb/articles/360001791127-Seller-fees-and-charges) | Every fee, boosting included. | Nothing, on orders paid through Depop Payments. |
| [Etsy](https://help.etsy.com/hc/en-us/articles/360002089188-How-to-Issue-a-Full-or-Partial-Refund-For-an-Order) | The transaction and processing fees, when you refund in Shop Manager. | The listing fee, unless you also cancel the sale. |
| [eBay](https://www.ebay.com/help/selling/fees-credits-invoices/fee-credits?id=4128) | The final value fee. The fixed per-order fee comes back too if the buyer changed their mind. | The per-order fee, when the item was wrong, damaged or never arrived. If you refund outside eBay, or eBay steps in and closes the case, it keeps everything. |
| [Amazon](https://sellercentral.amazon.com/seller-forums/discussions/t/b6d542f3-98a0-419e-b38f-36d734adedd6) | The referral fee, less a refund administration fee. | 20% of the referral fee, up to $5. |
| [TikTok Shop](https://seller-us.tiktok.com/university/essay?knowledge_id=5982454398175018&lang=en) | The referral fee, less a refund administration fee. | 20% of the referral fee, up to $5 for each SKU in the refund. |
| [Whatnot](https://help.whatnot.com/hc/en-us/articles/26528358542349-Seller-Provided-Support-for-Sellers) | The commission, when you settle it with the buyer yourself. | The payment processing fee. If Whatnot’s support team has to decide the refund, you can be made to cover the commission as well. |
| [Shopify](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/refunds) | Nothing, on Shopify Payments. | The full card fee from the original sale. The refund itself costs nothing extra. |

Read on December 23, 2026, for full refunds on US orders. The Poshmark, Mercari and Walmart pages we read don’t say what happens to the selling fee on every refund, and Vinted charges sellers none.

Data: [CSV](data/refund-fee-credits.csv), [JSON](data/refund-fee-credits.json).

## What does a chargeback cost a seller?

On eBay and Facebook Marketplace it’s a $20 fee, and on Shopify $15, all waived or returned if you win. TikTok Shop charges $10 to fight one and keeps it either way. If you lose, you usually give back the sale too. Whatnot and Etsy deal with the bank for you.

| Marketplace | Fee | What happens |
| --- | --- | --- |
| [eBay](https://www.ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4822) | $20, plus sales tax. You don’t pay it if you win, or if eBay’s seller protection covers the order. | You have 5 days to accept or fight it. Tracking has to show it was delivered, and orders of $750 or more need a signature. |
| [Facebook Marketplace](https://www.facebook.com/legal/checkout_terms) | $20. You don’t pay it if you win. Facebook holds the fee and the order’s money until it’s settled. | You have 10 days to answer. This is for orders paid through Facebook checkout. |
| [Shopify](https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process) | $15, on Shopify Payments. You get it back if you win. | The bank takes the money and the fee from you when the dispute opens. You usually have 7 to 21 days to send proof. |
| [TikTok Shop](https://seller-us.tiktok.com/university/essay?knowledge_id=7989055607670570&lang=en) | $10 to fight it, plus tax. You pay it even if you win. | You have 7 days to answer. TikTok pays for the ones banks mark “Unauthorized Payment”, unless it finds suspicious activity. |
| [Grailed](https://www.grailed.com/about/terms) | Whatever the payment processor charges. Grailed’s terms let it pass that fee on to you, and don’t name an amount. | You owe the buyer a full refund, shipping included. |
| [Walmart Marketplace](https://marketplacelearn.walmart.com/guides/Policies%20&%20standards/Orders%20&%20returns/Credit-Card-Chargeback-policy) | No fee listed. | Walmart pays for card fraud. You pay for the rest, and you can’t appeal. |
| [Amazon](https://sell.amazon.com/blog/chargebacks) | No fee listed. | Amazon handles stolen-card claims. You pay when the item never arrived or came damaged. You have 7 days to answer. |
| [Etsy](https://www.etsy.com/legal/etsy-payments/) | No fee listed. | Etsy answers the bank for you, but it can take the money back from you. Send what it asks for within 5 days. |
| [Whatnot](https://trust.whatnot.com/seller-protection) | No fee listed. | Whatnot deals with the bank for you. It may still split a refund with you when it isn’t clear who’s at fault. |

Read on December 23, 2026, for US sellers. A chargeback is when the buyer goes to their bank instead of the marketplace. We found no chargeback rule for sellers on the Poshmark, Mercari, Depop and Vinted pages we read.

Data: [CSV](data/chargeback-fees.csv), [JSON](data/chargeback-fees.json).

## What does it cost to promote a listing?

On eBay and Depop you pay only if the item sells: a rate you pick from 2% on eBay, and 12% on Depop. Poshmark and Etsy Ads charge for clicks, so you can pay and sell nothing. Etsy’s Offsite Ads take 15% of the order, and big shops can’t turn them off.

| Marketplace | Cost | When you pay |
| --- | --- | --- |
| [eBay](https://www.ebay.com/help/selling/listings/promoted-listings-overview/promoted-listings-standard?id=4164) | You pick an ad rate, from 2% of the sale up. It’s worked out on the whole sale, shipping and tax included. Priority ads charge for each click instead. | Only when the item sells within 30 days of a click on the ad. |
| [Depop](https://depophelp.zendesk.com/hc/en-gb/articles/10110299060753-Boosted-Listings) | 12% of the item price. It’s 12% of the shipping too, if you arrange your own. | Only when someone sees, likes or opens the boosted listing and buys it within 28 days. Turning the boost off doesn’t cancel that. |
| [Etsy](https://help.etsy.com/hc/en-us/articles/360033701174-How-to-Set-Up-and-Manage-an-Etsy-Ads-Campaign) | Etsy Ads: a price per click, from $1 a day. Offsite Ads: 15% of the order, or 12% once your shop has made $10,000 in a year. Never more than $100 an order. | Offsite Ads charge when someone buys within 30 days of clicking. After $10,000 in a year, you can’t turn them off. |
| [Poshmark](https://poshmark.com/promoted-closet/terms) | A price per click, up to the weekly budget you set. | Each time someone opens the listing, likes it or adds it to a bundle, sold or not. |
| [Mercari](https://www.mercari.com/us/help_center/article/347/) | No fee listed. You pay with a lower price. | Promote moves the item up when you cut at least 5%, once every 24 hours. The cut is permanent. |
| [Vinted](https://www.vinted.com/help/452-using-closet-spotlight) | A price for 7 days, shown at checkout. It goes up with how many items you have and what they’re worth. | You pay up front for Showcase, sold or not. You need at least 5 items listed. |
| [Whatnot](https://help.whatnot.com/hc/en-us/articles/34443991672589-Promote-Tools) | An hourly budget you set, or a bid for a boost of up to 15 minutes. | You’re billed after the show ends, for the time or views you got. |
| [OfferUp](https://help.offerup.com/hc/en-us/articles/360031994412-Promote-your-items) | A price for 1 or 3 days, shown in the app. | You pay up front, sold or not. There’s a subscription for 30 days or more. |

Data: [CSV](data/promotion-costs.csv), [JSON](data/promotion-costs.json).

## What does it cost to cash out right away?

Poshmark charges 35¢ to PayPal or Venmo, eBay $2 and Mercari $3. The fee is the same whatever the amount, so cash out once instead of several times. Etsy takes 1%, up to $1. Waiting for the regular payout avoids the fee.

| Marketplace | Right away | Free way |
| --- | --- | --- |
| [Poshmark](https://support.poshmark.com/s/article/redemption-options?language=en_US) | 35¢ to PayPal or Venmo, or $2 to a debit card. All three take 30 minutes or less. The debit card way tops out at $1,000 a day. | Direct deposit, 2 to 3 business days. A mailed check is free too, and takes 2 weeks. |
| [eBay](https://www.ebay.com/sellercenter/payments-and-fees/express-payouts) | $2 for each express payout. It usually lands within 30 minutes, weekends included. Not every bank works with it. | The regular payout to your bank, on the schedule you pick. |
| [Mercari](https://www.mercari.com/us/help_center/article/6004/) | $3 for each Instant Pay. Up to 30 minutes, once a day, and no more than $600 a month. | Direct deposit, up to 5 business days. A rejected one costs $2, so check your bank details first. |
| [Etsy](https://help.etsy.com/hc/articles/360046998234) | 1% of the transfer, from 25¢ to $1. Only some US sellers have it so far. It moves $25 to $500, once a day. | The regular deposit: daily, weekly, every two weeks or monthly. |
| [TikTok Shop](https://seller-us.tiktok.com/university/essay?knowledge_id=4581682470192927) | 0.5% to 1% of the money you get early. Early Settlement pays you once the order ships. Your shop has to be 6 months old. You don’t get the fee back if the order is returned. | Waiting for the regular settlement. |
| [Depop](https://depophelp.zendesk.com/hc/en-gb/articles/9057092334865-How-do-I-get-paid-US) | No quick way on its US page. | A withdrawal to your bank, up to 5 days. The page lists no fee. |
| [Vinted](https://www.vinted.com/help/68-how-to-withdraw-earnings) | No quick way on its page. | A withdrawal to your bank, up to 5 business days. The page lists no fee. |
| [Whatnot](https://help.whatnot.com/hc/en-us/articles/360061604191-Understand-the-earnings-payout-timeline) | No quick way on its page. Early Payout is different: once you qualify, the money reaches your balance when you make the label. | A bank payout, 1 to 4 business days. The page lists no fee. |

Read on December 23, 2026, for US sellers. This is for money already in your balance.

Data: [CSV](data/cash-out-fees.csv), [JSON](data/cash-out-fees.json).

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

## Use it in Claude or another AI agent

The data also comes as three agent skills, so an agent runs the rules instead of guessing:

| Skill | Ask it |
| --- | --- |
| [marketplace-seller-fees](skills/marketplace-seller-fees/SKILL.md) | "What will I keep if this sells for $50 on eBay or Poshmark?" |
| [resale-certificate-by-state](skills/resale-certificate-by-state/SKILL.md) | "What do I need to buy inventory tax free in Texas?" |
| [liquidation-pallet-profit](skills/liquidation-pallet-profit/SKILL.md) | "What's the most I should bid on this pallet?" |

In Claude Code:

```
/plugin marketplace add listhelm/us-reseller-marketplace-data
/plugin install reseller-fees@listhelm
```

For other agents, copy the folders in [skills](skills) into the agent's skills folder. The scripts need Python 3 and nothing else.

### Or connect it over MCP

ListHelm runs a free, read-only MCP server with the same subject: fee calculators for eBay, Poshmark, Mercari, Depop, Etsy, Whatnot, StockX and more, in the US and abroad, and the steps for a resale certificate in each state. No account or key.

```
claude mcp add --transport http listhelm-reseller https://listhelm.com/mcp/reseller
```

Other apps that take a remote MCP server need only the address, `https://listhelm.com/mcp/reseller`. Its tools are `list_fee_calculators`, `calculate_fees` and `get_resale_certificate`. Documentation: https://listhelm.com/mcp-server

## Corrections

Marketplaces change fees often. Open an issue with a link to the official page and we'll update the row and its date.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit ListHelm with a link to https://listhelm.com/research/marketplace-fees.
