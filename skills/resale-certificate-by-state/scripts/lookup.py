#!/usr/bin/env python3
"""Look up a state's resale certificate. Standard library only.

    python3 lookup.py Texas
    python3 lookup.py CA FL --json
"""
import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "references" / "resale-certificates-by-state.json"
FIELDS = [
    ("certificate_name", "Certificate"),
    ("form", "Form"),
    ("permit_name", "Permit you need first"),
    ("cost", "Cost"),
    ("renewal", "Renewal"),
    ("agency", "Agency"),
    ("certificate_source", "Certificate page"),
    ("permit_source", "Permit page"),
    ("checked", "Read on"),
]


def find(rows, query):
    wanted = query.strip().lower()
    for row in rows:
        if wanted in (row["state"].lower(), row["abbr"].lower()):
            return row
    return None


def main():
    parser = argparse.ArgumentParser(description="Resale certificate and sales tax permit by US state.")
    parser.add_argument("states", nargs="+", help='name or two-letter code; quote names with a space, like "New York"')
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    found = []
    for query in args.states:
        row = find(rows, query)
        if row is None:
            parser.error(f"no state called {query!r}")
        found.append(row)
    if args.json:
        print(json.dumps(found, indent=2, ensure_ascii=False))
        return
    for row in found:
        print(f"{row['state']} ({'has' if row['sales_tax'] else 'no'} state sales tax)")
        print(f"  Streamlined Sales Tax member: {'yes' if row['streamlined_member'] else 'no'}")
        for key, label in FIELDS:
            print(f"  {label}: {row[key] or 'the pages we read did not say'}")


if __name__ == "__main__":
    main()
