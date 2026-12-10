# CFME Marketing — Step 1: Pilot Definition

> Produced by 🏠 Local Service Lead System Architect · Niche: residential cleaning · Market: Montgomery County, MD · Draft of 2026-12-10

Status: **draft for CFME review**. Items marked **[CONFIRM]** must be checked with the pilot client. All dollar figures are planning assumptions, not market benchmarks.

---

## 1. First service to promote: Move-out cleaning

**Decision: lead with move-out cleaning. Offer deep cleaning on the same page as a second option, but don't run separate ads for it yet.**

| Factor | Move-out cleaning | Deep cleaning |
|---|---|---|
| Search intent | Specific and time-bound ("move out cleaning Rockville"). The person has a lease end or closing date. | Broader. Mixes serious buyers with people comparing prices or researching. |
| Urgency | High, because there is a fixed deadline (deposit, walkthrough, closing) | Low to moderate, easy to postpone |
| Job size | Usually a full empty-home clean, so typically a larger ticket than a standard clean **[CONFIRM client pricing]** | Also larger than a standard clean, with more variation in scope |
| Quote clarity | Easy to scope: empty unit, bedrooms and bathrooms, appliances in or out | Harder to scope: clutter, condition and add-ons vary |
| Referral partners | Natural partners: realtors, property managers, apartment leasing offices, movers | Weaker partner fit |
| Repeat potential | Lower with the person moving out. The real repeat source is **partners** (agents and property managers send jobs every month). | Higher: good path into recurring service |
| Risk | Seasonal (peaks with spring and summer moves and month-end) | Steadier year-round, but more price shopping |

**Why move-out wins for a pilot:** the clearest intent, the clearest scope and built-in referral partners. All three make results measurable within 30 days. Deep cleaning becomes the follow-on offer for customers moving *into* a home and the path into recurring cleaning after Day 60.

**Seasonality note:** a December–January launch hits a slower moving period. Treat the first 30 days as a test of the system (routing, response, tracking, cost per qualified lead), not of peak volume. Plan to have it working smoothly before the spring moving season.

---

## 2. Candidate ZIP clusters (test 3–5 ZIPs with one client)

Pick **one** cluster, chosen by where the client's crews are based and can reach profitably. Before committing, check every cluster against the client's actual travel time and minimum job price.

| Cluster | ZIPs | Why it fits move-out | Watch out for |
|---|---|---|---|
| **A. Rockville / North Bethesda** | 20850, 20851, 20852, 20853 | Many apartments and condos along the Rockville Pike corridor, so lots of lease turnovers. Central to the county. | Many cleaning businesses compete here; expect higher click costs |
| **B. Gaithersburg / Montgomery Village** | 20877, 20878, 20879, 20886 | Large rental and townhouse stock, frequent turnover, often less ad competition than closer-in areas | Lower prices may squeeze margin; check the minimum job price |
| **C. Germantown / Clarksburg** | 20874, 20876, 20871 | Newer townhomes and apartments with many renters; good if the client is upcounty | Farther from down-county crews; travel time matters |
| **D. Silver Spring / Wheaton** | 20901, 20902, 20910, 20906 | Dense apartment stock and high turnover near Metro | Parking and building access (elevators, move-out booking windows) add job time |
| **E. Bethesda / Chevy Chase** | 20814, 20815, 20816, 20817 | Higher home values and realtor-driven sales, so a strong realtor-partner angle | Highest competition and click costs; customers expect premium service |

**Default recommendation:** **Cluster A (Rockville / North Bethesda)** if the client is based mid-county; **Cluster B** if price competition in A proves too expensive in the first two weeks. Use ZIP codes in Google Ads and on the landing page, and state service areas accurately on the Business Profile.

**[CONFIRM]** with the client: the crew base address, the maximum drive time they accept, and any ZIPs they refuse to serve.

---

## 3. Qualified-lead definition (to be signed with the client)

> **Qualified Lead Agreement — [Client Business Name] × CFME Marketing**
>
> A **qualified lead** is an inquiry (call of 60+ seconds, form, or message) that meets **all** of these conditions:
>
> 1. **Real and reachable.** A real person with a working phone number or email address that reaches them.
> 2. **In area.** The service address is in an approved ZIP code: `_____, _____, _____, _____, _____`.
> 3. **In scope.** The person asks for a service the business provides: move-out cleaning, deep cleaning, or another listed service: `__________`.
> 4. **Realistic timing.** The person wants service within **60 days**, or on a specific date the business can schedule.
> 5. **New.** Not a duplicate of an inquiry from the same person or address in the last **30 days**.
>
> **Not qualified:** spam or robocalls; job applicants; vendors or solicitations; wrong numbers; out-of-area addresses; services not offered; existing customers calling about a booked job; duplicates; inquiries the customer withdrew before contact.
>
> **Disputes:** the client marks a lead as not qualified in the lead tracker with a reason within **7 days** of receiving it. CFME reviews it within **3 business days**. A lead the client could not reach is **not** automatically unqualified: it counts as qualified if the contact details were valid and the client made the agreed follow-up attempts (Day 0, 1, 3, 7).
>
> **What gets reported**, every week and every month, as separate numbers: inquiries → qualified leads → appointments or estimates → completed jobs → revenue collected.
>
> **No guarantees.** CFME does not guarantee lead counts, rankings, or revenue during the pilot.
>
> Signed: __________ (Client) Date: ______  Signed: __________ (CFME) Date: ______

---

## 4. CFME offer: setup + monthly management (client pays ad platforms directly)

| Component | What's included | Proposed price |
|---|---|---|
| **Pilot setup** (one-time) | Business audit; offer definition; one service landing page with a 5-field form; Business Profile audit and cleanup; call routing; conversion tracking for calls and forms; lead tracker; follow-up schedule and message templates; test inquiry | **$_____** (suggested range to evaluate: $750–$1,500) |
| **Monthly management** | Google Search campaign management; weekly search-term and lead-quality review; checks that follow-up is happening; Business Profile updates; 3 social posts per week (proof, education, offer); weekly one-page report; monthly review call | **$_____/mo** (suggested range to evaluate: $500–$900) |
| **Ad budget** | Paid by the client straight to Google; CFME never holds ad funds | **$600–$1,200** test over 30 days after launch |
| **Term** | 90-day pilot (setup + 30-day build/launch + 60 days of improving), then month to month | — |

The price ranges are starting points for CFME to decide on, not market research. Set the final numbers based on your own costs and hours. Also run the economics check below, so the client can afford the fees plus the ads.

**What the client keeps, always:** the domain, Google Ads account, Business Profile, phone numbers, and all customer data, in the client's name. CFME works through authorized access.

**Not in the pilot:** pay-per-lead pricing, performance guarantees, automated marketing texts (added only after proper consent and texting registration), a second service or more areas (Days 61–90, only if the economics support it).

### Economics check before signing (hypothetical numbers)

```bash
python3 examples/local-lead-system/unit_economics.py plan \
  --spend 900 --cpl 45 --close 0.30 --margin 120 --fees 1500
```

Replace with the client's real **first-job margin** (move-out price minus labor and supplies). If the first job loses money after ads and fees, the pilot only makes sense if partner referrals or recurring cleaning cover the gap. Track both from Day 1. Don't assume them.

---

## 5. Confirm with the client before any promotion

### Capacity and operations
- [ ] Open move-out slots per week right now, and in the spring season
- [ ] Who answers calls during staffed hours; who covers as backup; what the staffed hours are
- [ ] Can someone call new form leads back within 5 minutes during staffed hours?
- [ ] Process for after-hours and weekend inquiries
- [ ] Typical lead time to book a move-out job

### Pricing and scope
- [ ] Minimum job price, and the move-out price structure (by bedrooms and bathrooms, square footage, or hourly)
- [ ] Average direct job cost (labor + supplies + travel)
- [ ] What's included and excluded (inside appliances, cabinets, windows, walls, carpets, garage)
- [ ] Policy on unit condition (heavy soil, pet hair, post-renovation)
- [ ] Payment terms, deposits, cancellation policy

### Area
- [ ] Crew base address and maximum drive time
- [ ] Final list of 3–5 approved ZIPs

### Credentials and claims
- [ ] Business registration in good standing
- [ ] General liability insurance (and bonding, if claimed): get a certificate before saying it on the site
- [ ] Any licenses or registrations required locally **[CONFIRM: the client confirms with the county; CFME does not assume]**
- [ ] Rights to the photos and reviews we plan to use (genuine work, permission from customers)

### Accounts and access
- [ ] Domain and website: who owns them, and our access
- [ ] Google Business Profile: verified, in the client's name; manager access for CFME
- [ ] Google Ads account in the client's name (create it if none exists); client's payment method
- [ ] Phone system: can it forward calls and track them? Is call recording legal and disclosed?
- [ ] Where leads are tracked today (if anywhere)

### Agreement
- [ ] Qualified Lead Agreement (Section 3) signed
- [ ] Setup and monthly fee agreed; ad budget agreed
- [ ] Rules for pausing ads when the schedule is full
- [ ] Written permission to use results in a CFME case study (requested now, used only after Day 90)

---

## Handoff

- **→ Local Agency Prospector (Step 2):** build the list of 50 businesses, starting with cleaning companies based in or serving **Clusters A and B**. Rank highest the ones that list move-out cleaning but have no dedicated page for it.
- **→ Discovery call (Step 4):** use Section 5 as the call agenda.
