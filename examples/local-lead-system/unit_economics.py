#!/usr/bin/env python3
"""Local lead system unit-economics calculator.

Two modes:
  1. Plan:    python3 unit_economics.py plan --spend 900 --cpl 45 --close 0.30 --margin 120
  2. Tracker: python3 unit_economics.py tracker lead-tracker.csv --spend 900 [--fees 500]

All "plan" outputs are hypothetical planning numbers, not market benchmarks.
"""
import argparse
import csv
import sys
from collections import defaultdict


def money(x):
    return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"


def plan(a):
    qualified = a.spend / a.cpl
    customers = qualified * a.close
    ad_cac = a.spend / customers if customers else float("inf")
    total_cac = (a.spend + a.fees) / customers if customers else float("inf")
    print("PLANNING ESTIMATE (hypothetical, not a benchmark)")
    print(f"  Ad spend:                    {money(a.spend)}")
    print(f"  Cost per qualified lead:     {money(a.cpl)}")
    print(f"  Qualified leads:             {qualified:.1f}")
    print(f"  Lead-to-customer rate:       {a.close:.0%}")
    print(f"  New customers:               {customers:.1f}")
    print(f"  Ad cost per customer:        {money(ad_cac)}")
    if a.fees:
        print(f"  Total acq. cost / customer:  {money(total_cac)}  (incl. {money(a.fees)} fees/software)")
    per_job = a.margin - total_cac
    print(f"  First-job margin after direct costs: {money(a.margin)}")
    print(f"  First-job contribution per customer: {money(per_job)}")
    if per_job < 0:
        jobs = total_cac / a.margin if a.margin > 0 else float("inf")
        print(f"  -> LOSES money on the first job. Needs ~{jobs:.1f} jobs per customer to break even.")
        print("     Only justify this with OBSERVED repeat rates, not assumed lifetime value.")
    else:
        print("  -> Profitable on the first job.")


def num(v):
    try:
        return float(str(v).replace("$", "").replace(",", "")) if str(v).strip() else 0.0
    except ValueError:
        return 0.0


def tracker(a):
    with open(a.csv, newline="") as fh:
        rows = list(csv.DictReader(fh))
    rows = [r for r in rows if "(TEST)" not in r.get("name", "")]
    if not rows:
        sys.exit("No non-test rows in tracker.")
    by_source = defaultdict(lambda: defaultdict(float))
    for r in rows:
        s = by_source[r.get("source") or "unknown"]
        s["inquiries"] += 1
        s["qualified"] += r.get("qualified", "").strip().upper() == "Y"
        s["booked"] += bool(r.get("estimate_date", "").strip()) or r.get("won_lost", "").lower() == "won"
        s["won"] += r.get("won_lost", "").strip().lower() == "won"
        s["completed"] += bool(r.get("job_completed_date", "").strip())
        s["revenue"] += num(r.get("revenue_collected"))
        s["job_cost"] += num(r.get("direct_job_cost"))
        m = num(r.get("minutes_to_first_contact"))
        if r.get("minutes_to_first_contact", "").strip():
            s["contacted"] += 1
            s["minutes"] += m
            s["under5"] += m <= 5

    tot = defaultdict(float)
    print(f"{'source':<16}{'inq':>5}{'qual':>6}{'booked':>8}{'won':>5}{'done':>6}{'revenue':>12}{'<=5min':>8}")
    for src, s in sorted(by_source.items()):
        for k, v in s.items():
            tot[k] += v
        u5 = f"{s['under5'] / s['contacted']:.0%}" if s["contacted"] else "-"
        print(f"{src:<16}{s['inquiries']:>5.0f}{s['qualified']:>6.0f}{s['booked']:>8.0f}{s['won']:>5.0f}"
              f"{s['completed']:>6.0f}{money(s['revenue']):>12}{u5:>8}")

    print()
    acq = a.spend + a.fees
    q, won = tot["qualified"], tot["won"]
    print(f"Qualified rate:             {q / tot['inquiries']:.0%} of inquiries")
    if q:
        print(f"Cost per qualified lead:    {money(a.spend / q)}  (ad spend / ALL qualified, incl. free sources)")
        print(f"Lead-to-customer rate:      {won / q:.0%}")
    if won:
        print(f"Customer acquisition cost:  {money(acq / won)}  (spend + fees)")
    contribution = tot["revenue"] - tot["job_cost"] - acq
    print(f"Marketing contribution:     {money(contribution)}  (revenue - direct job costs - acquisition)")
    if tot["contacted"]:
        print(f"Response time:              avg {tot['minutes'] / tot['contacted']:.1f} min, "
              f"{tot['under5'] / tot['contacted']:.0%} contacted within 5 min")
    print("Note: attribute spend by source yourself if more than one paid channel ran.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    pp = sub.add_parser("plan", help="hypothetical planning math")
    pp.add_argument("--spend", type=float, required=True)
    pp.add_argument("--cpl", type=float, required=True, help="cost per qualified lead")
    pp.add_argument("--close", type=float, required=True, help="lead-to-customer rate, e.g. 0.30")
    pp.add_argument("--margin", type=float, required=True, help="first-job revenue minus direct job cost")
    pp.add_argument("--fees", type=float, default=0.0, help="agency fees, software, setup in the period")
    pt = sub.add_parser("tracker", help="actuals from a lead tracker CSV")
    pt.add_argument("csv")
    pt.add_argument("--spend", type=float, required=True)
    pt.add_argument("--fees", type=float, default=0.0)
    a = p.parse_args()
    plan(a) if a.mode == "plan" else tracker(a)


if __name__ == "__main__":
    main()
