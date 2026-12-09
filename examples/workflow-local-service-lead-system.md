# Multi-Agent Workflow: Local Service Lead System (CFME Marketing)

> Turn a local home-service business's ad spend into booked, completed, repeat jobs — using 4 agents over 90 days.

## The Scenario

CFME Marketing is launching a local lead-system service. Advertising creates inquiries; the full system turns those inquiries into revenue. The plan is to start with **one business type in one market**, prove results, then expand:

- **First market**: residential cleaning in Montgomery County, Maryland
- **First service**: move-out or deep cleaning, in 3–5 nearby ZIP codes the client can serve profitably
- **Later**: plumbing and electrical, once tracking and follow-up are proven

## Agent Team

| Agent | Role in this workflow |
|-------|---------------------|
| 🏠 [Local Service Lead System Architect](../marketing/marketing-local-service-lead-system-architect.md) | Owns the system, scope, economics, and 90-day rollout |
| 🔎 [Local Agency Prospector](../sales/sales-local-agency-prospector.md) | Finds and signs the pilot client |
| 📍 [Local Services Search Specialist](../paid-media/paid-media-local-services-search-specialist.md) | Google Search, local pay-per-lead, Business Profile |
| ⏱️ [Speed-to-Lead Coordinator](../sales/sales-speed-to-lead-coordinator.md) | Response, follow-up, pipeline, retention |

Supporting agents when needed: [Tracking & Measurement Specialist](../paid-media/paid-media-tracking-specialist.md) (call/form tracking), [Content Creator](../marketing/marketing-content-creator.md) (landing page copy, 3 weekly posts), [Frontend Developer](../engineering/engineering-frontend-developer.md) (landing page build).

Toolkit: [lead tracker template and unit-economics calculator](./local-lead-system/).

---

## Days 1–7 — Choose the niche and build the list

**Step 1 — Activate Local Service Lead System Architect**

```
Activate Local Service Lead System Architect.

Agency: CFME Marketing. Niche: residential cleaning. Market: Montgomery County, MD.
Build the pilot definition:
1. Pick the first service to promote (move-out vs. deep cleaning) and explain why
2. Propose 3–5 candidate ZIP clusters to test with a client
3. Draft the qualified-lead definition we will sign with the client
4. Draft our offer: setup fee + monthly management, client pays ad platforms
5. List what we must confirm with the client before any promotion
```

**Step 2 — Activate Local Agency Prospector**

```
Activate Local Agency Prospector.

Build a researched list of 50 residential cleaning businesses in Montgomery County, MD.
For each: website, Google profile, review count/rating, and 2–3 VERIFIED findings
(broken/confusing quote forms, mobile navigation, missing service pages, weak CTAs,
outdated hours/contact info, no clear estimate booking process).
Prioritize established businesses with good service quality and room to grow.
Draft audit snapshots for the top 15. Use only publicly visible evidence.
```

**Milestone**: prospect list and clear pilot scope.

## Days 8–14 — Sign a pilot client

**Step 3 — Prospector runs outreach (5 owners per business day)**

```
Write first-touch emails for these 5 prospects using their verified findings:
[paste rows]
Include truthful sender info, CFME Marketing's postal address, and a clear opt-out
(CAN-SPAM applies to B2B email). One follow-up maximum.
```

**Step 4 — Architect runs the discovery call checklist** — capacity, minimum job price, service area, licensing/insurance, who answers inquiries, budget.

**Milestone**: signed scope, authorized access (client-owned accounts), agreed $600–$1,200 ad test budget, signed qualified-lead rules.

## Days 15–21 — Build the conversion foundation

**Step 5 — Architect + Content Creator + Frontend Developer: landing page**

```
Activate Local Service Lead System Architect.
Produce the landing-page brief for [client], move-out cleaning, ZIPs [list].
Use the landing page checklist. Real photos and permissioned reviews only;
no unverified license/insurance claims; no "available today" or "lowest price".
Form fields: name, phone, ZIP, service, preferred date. Include privacy notice.
```

**Step 6 — Speed-to-Lead Coordinator: response process**

```
Activate Speed-to-Lead Coordinator.
Client staffed hours: [hours]. Lead owner: [name]; backup: [name].
Set up: lead tracker (use examples/local-lead-system/lead-tracker-template.csv),
form and call alerts, the 7-day follow-up cadence, message templates in the
client's voice, and the qualification call script. Mark which messages are
transactional vs. marketing and what consent each needs.
```

**Step 7 — Search Specialist: audit and tracking**

```
Activate Local Services Search Specialist.
Audit [client]'s Google Business Profile for completeness and accuracy.
Check eligibility for Google's local pay-per-lead offering in their current dashboard.
Spec call and form conversion tracking that passes source into the tracker.
```

**Milestone**: a test inquiry and a test call reach the right person and get logged with a source.

## Days 22–30 — Launch one paid channel

**Step 8 — Search Specialist launches**

```
Build one Search campaign: move-out cleaning, ZIPs [list], presence-based location,
call ads only during staffed hours, matching landing page, starter negatives
(jobs, salary, training, DIY, out-of-area cities). Budget: $[x]/day.
```

**Step 9 — Architect starts referral and social routines** — five partner contacts per week (realtors, apartment managers, movers); three posts per week (proof / education / offer), each naming the service area and one next action.

**Milestone**: every inquiry has a source and an outcome.

## Days 31–60 — Improve

Weekly review, run by the Architect with inputs from both specialists:

```
Activate Local Service Lead System Architect.
Here is this week's tracker export and ad report: [paste]
Report inquiries → qualified → booked → completed → revenue by source.
Flag response-time problems, wasted search terms, capacity limits, and lost reasons.
Recommend: scale, fix, or pause — with the reason.
```

Run the numbers:

```bash
python3 examples/local-lead-system/unit_economics.py tracker tracker-export.csv --spend 900 --fees 750
```

**Milestone**: measured cost per qualified lead and per customer.

## Days 61–90 — Expand what's profitable

- Add a second service or more ZIPs **only** where completed-job economics support it
- Turn on retention: recurring-cleaning offers, review requests, referral asks
- Write a case study **with the client's written permission**

**Milestone**: a repeatable process and a credible case study — ready to reuse for plumbing (call-first) and electrical (estimate-first) clients.

---

## Ground Rules for Every Agent

- Manage only the client's real Google Business Profile, with authorization; never create agency or fictional listings
- No ranking, lead-volume, or revenue guarantees; label every pre-data number as hypothetical
- Client owns domain, ad accounts, profile, phone numbers, and customer data
- Consent before marketing texts; honor every opt-out
- Pause or narrow promotion when the business is at capacity
