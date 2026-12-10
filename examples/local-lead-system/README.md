# Local Lead System Toolkit

Working files for [workflow-local-service-lead-system.md](../workflow-local-service-lead-system.md).

| File | Use |
|---|---|
| `lead-tracker-template.csv` | One row per inquiry. Copy into Google Sheets, Airtable, or a CRM import. Columns match the pipeline stages `New → Contacted → Qualified → Estimate scheduled → Quote sent → Won/Lost → Completed`. The sample row is marked `(TEST)` and is ignored by the calculator. |
| `cfme-step-1-pilot-definition.md` | Step 1 output: service choice, ZIP clusters, qualified-lead agreement, offer, pre-launch checklist. |
| `cfme-step-2-prospect-audits.md` | Step 2 output: method, top-15 audit snapshots, first-touch emails, outreach schedule. |
| `cfme-prospect-list-moco-cleaning.csv` | 50 researched Montgomery County cleaning businesses with findings and fit scores. |
| `cfme-step-3-outreach.md` | Step 3 output: verified Day 1–2 emails, contacts, send schedule, reply handling. |
| `unit_economics.py` | Planning math (`plan`) and actuals from the tracker (`tracker`). Python 3, no dependencies. |

```bash
# Hypothetical planning — labeled as such in the output
python3 unit_economics.py plan --spend 900 --cpl 45 --close 0.30 --margin 120 --fees 0

# Actuals from an exported tracker
python3 unit_economics.py tracker lead-tracker.csv --spend 900 --fees 750
```

Formulas used:

- Qualified lead cost = ad spend ÷ qualified leads
- Customer acquisition cost = total acquisition costs ÷ new paying customers
- Lead-to-customer rate = new customers ÷ qualified leads
- Marketing contribution = revenue − direct job costs − acquisition costs
