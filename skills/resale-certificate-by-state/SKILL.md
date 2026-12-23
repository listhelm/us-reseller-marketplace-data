---
name: resale-certificate-by-state
description: Looks up the resale certificate for any US state or DC - its name and form number, the seller's permit or sales tax license behind it, what it costs, when it expires and the official page for it. Use when someone wants to buy inventory tax free, asks for a reseller permit, reseller license, wholesale license or sales tax exemption for resale, or a supplier or liquidation site asks them for a resale certificate.
license: CC-BY-4.0
compatibility: The lookup script needs Python 3. The JSON file can be read without it.
metadata:
  author: listhelm
  version: "1.0.0"
  data-checked: "2026-11-29"
---

# Resale certificate by state

A resale certificate lets a business buy goods it will resell without paying sales tax on them. In most states you need a sales tax permit first, and the certificate is a form you fill in and give to the supplier.

## Look it up

Ask which state the business is in, if you don't know. Then run:

```bash
python3 scripts/lookup.py Texas
python3 scripts/lookup.py CA FL --json
```

Without Python, search [references/resale-certificates-by-state.json](references/resale-certificates-by-state.json) for the state.

## How to answer

1. Name the certificate and its form number, then the permit that comes first.
2. Give the cost and the expiry if the data has them. A blank means the state pages we read didn't say. Tell the person that instead of filling it in.
3. Link the state's own page, and give the day the row was read.
4. People say "reseller permit", "wholesale license" and "seller's permit" for different things. Say which paper the state uses for each.
5. If the supplier is in another state, tell them to ask the supplier which certificate it takes. States differ on out-of-state forms. `streamlined_member` says whether a state belongs to the Streamlined Sales Tax agreement, whose Form F0003 is accepted by its member states.
6. The certificate is for goods bought to resell. Supplies and anything kept for personal use don't qualify.
7. This is general information. For their own case, send them to the state's tax agency or an accountant.

## Source

The data is kept in [listhelm/us-reseller-marketplace-data](https://github.com/listhelm/us-reseller-marketplace-data). Steps for each state are at https://listhelm.com/reseller-taxes/resale-certificate.
