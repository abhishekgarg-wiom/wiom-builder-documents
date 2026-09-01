# Insight — reliability-vs-install-speed (Customer Adoption Doctrine margin note)

**Question** (routed by Ashish, 31 Aug 2026): what does the existing record complain about more — install SPEED (how fast the connection arrives) or RELIABILITY (the connection/promise holding after install)? Backward-looking evidence only; decision owner is Ashish.

**Source**: CSP Frontline Portal, all lanes, refreshed live via `refresh.py --once` on **31 Aug 2026, 5:56 pm IST**. Corpus = **521 tickets** (492 Bug lane, 29 VoC lane; 37 ever in Experience), intake window **19 Jul – 31 Aug 2026**. Every ticket's free-text description was fetched from its individual ticket page (0 missing); the `/api/export` payload alone carries no history, so directional claims about lane moves are limited to the 37 experience-lane rows per the prior audit's method.

---

## Findings (the answer the data supports)

| # | Finding | Evidence | Confidence | Routed to |
|---|---------|----------|------------|-----------|
| F1 | **Within this channel, lived customer pain skews reliability over install speed — 10 vs 5 — and the reliability tickets are harsher.** 7 of the 10 reliability tickets carry the "paid-but-dead" signature (recharge done / plan active, internet not working), at P0×3 + P1×6. The install-speed side has **zero** tickets of a customer waiting days for an install; its 5 tickets are a blocked booking, a 2-hour install process, system-cancelled leads, a stuck lead, and a missing rain-reschedule option. | B1 = 10/521, A1 = 5/521, window 19 Jul–31 Aug 2026; quotes below | Moderate for the within-channel comparison; **low for generalizing to customers** (see lens bias) | Ashish (doctrine call) |
| F2 | **The single largest speed/reliability-related cluster is CSPs disputing the reliability *metrics*, and it is the freshest.** 37 tickets contest Seva Sthiti's peak-time-speed % and optical-power data as wrong, stale, or opaque — 29 of 37 (78%) raised on/after 17 Aug vs a 54% corpus-wide late-window baseline. The experience lane has *accepted* 4 related VoCs (peak-time timestamp missing, no day-wise optical-power trend, no real-time PON data on GX boxes, stale optical-power status). Reliability is already the live battleground; the fight is over whether the numbers are true, not over whether reliability matters. | B2 = 37/521; 29 on/after 17 Aug; VoC outcomes from experience-lane rows | High (large n, sharp recency, multiple accepted VoCs) | Ashish; metric-truth gap → code-truth-agent (VI-EVENT below) |
| F3 | **Install speed never arrives as "customer waited too long"; it arrives as Wiom's own pipeline breaking under the CSP mid-install.** 36 tickets describe the install being blocked or interrupted at or near the customer moment — selfie step stuck, happy-code errors (5 tickets, mostly URGENT), payment option missing in the customer app (3), "net already in use" errors, leads vanishing mid-install (2), NetBox order/accept/inventory blocks (8+). 10 of 36 are URGENT. Directionally: when installs are slow in this record, the recorded cause is tooling/inventory, not CSP unwillingness or customer indifference. | A2 = 36/521; priority mix URGENT×10, P0×2, P1×15 | High for "this is how install pain presents here" | Ashish (context); the tickets themselves are ops/build-side, out of design lanes |
| F4 | **Both speed and reliability are already enforced as metrics, and both metric regimes generate fairness disputes — one ticket stages the doctrine tension literally.** 29 tickets dispute install-side metrics (on-time %, SLA, install counts); 37 dispute reliability-side metrics (F2). BUG-56 (VoC **accepted**, 6 Aug): a CSP doing *line maintenance* (reliability work) could not accept leads and watched the *Delay Count* (speed penalty) rise — the speed-vs-reliability trade-off is already hurting a partner inside today's scoring. The VoC "Seva Sthiti penalizes CSP for customer-caused installation delays" (21 Aug) was closed "resolved" with no accept/reject call. The only ticket voicing install *process length* (BUG-43, ~2-hour install) was **rejected** in the experience lane. | A3 = 29, B2 = 37; VoC outcomes per experience-lane rows | High | Ashish (doctrine); fairness-of-metric items sit with the owning ops/product teams, not a design lane |
| F5 | **Context: 404 of 521 tickets are neither** — payouts (56), ISP claim tickets (46 + 14 cannot-claim), wallet, carry fees, inventory, login. CSP-frontline pain is overwhelmingly money-flow. Speed and reliability together (all five buckets) are 117/521 ≈ 22% of intake. | Bucket N = 404/521 | High | context only |

**Direct answer to the margin note, honestly bounded:** in the only complaint record available, *reliability-not-holding* is the pain customers push through their CSPs (paid-but-dead connections, P0s), while *install speed* never appears as customer impatience — it appears as Wiom-side pipeline breakage and metric disputes. This supports "reliability over speed" **within this lens**, but this data cannot rank what customers themselves would trade (see limits).

---

## Classification rule

Every ticket's free text (title + description, all 521) was swept by two keyword nets (Hindi/Hinglish + English) plus a wide catch-all and a delay-language sweep; **every hit was then manually read and assigned**; ~230 flagged candidates reviewed in total. Buckets:

- **A1 install-speed, voiced** — the connection isn't arriving or is arriving slowly, said as such: waiting/blocked booking, days-elapsed, technician no-show, slot delay, install process length.
- **A2 install-pipeline friction** — booking→activation flow or supplies broken at/near the customer moment (app step fails mid-install, happy code, payment option missing, lead vanishes, NetBox unavailable/unordered/blocked). Delays installs, but the voiced complaint is the broken tool, not the wait.
- **A3 install metric disputes** — on-time %, SLA, install counts contested as wrong or unfair.
- **B1 reliability, customer-experienced** — service not holding after install/payment: internet not working post-recharge, service cut while plan active, device dead/degraded, install-time promise (14-day internet) not honored.
- **B2 reliability metric disputes** — peak-time-speed % / optical-power data contested as wrong, stale, or opaque; visibility asks.
- **N neither** — payouts, claims, wallet, carry fee, inventory ownership, login, etc.

Notes: "speed issue" in this corpus almost always means *internet* speed (reliability side), never install speed. "Pick time" = peak time. Six BUG refs are shared by two different tickets (BUG-53/88/96/103/121/213); classification was done at ticket-id level, not ref level.

## Counts

| Bucket | n | /521 | Priority mix | On/after 17 Aug | In VoC lane now |
|---|---|---|---|---|---|
| A1 install-speed, voiced | **5** | 1.0% | P1×2, P2×2 | 2 | 2 (1 accepted, 1 rejected) |
| A2 install-pipeline friction | **36** | 6.9% | URGENT×10, P0×2, P1×15, P2×9 | 16 | 1 |
| A3 install metric disputes | **29** | 5.6% | P1×17, P2×11 | 7 | 6 (4 accepted, 1 rejected, 1 resolved-no-call) |
| B1 reliability, customer-experienced | **10** | 1.9% | **P0×3**, P1×6, P2×1 | 5 | 0 |
| B2 reliability metric disputes | **37** | 7.1% | P1×30, P2×3 | **29** | 6 (4 accepted, 1 rejected, 1 resolved-no-call) |
| N neither | 404 | 77.5% | — | 223 | 14 |

Corpus-wide, 282/521 (54%) of tickets fall on/after 17 Aug (intake itself ramped from 20/wk to ~110–153/wk), so B2's 78% late share is genuinely above trend; A3's 24% shows install-metric disputes were an early-window theme now fading, while reliability-metric disputes are the current wave.

## Verbatim evidence (phone numbers masked)

**B1 — reliability, customer-experienced**
- BUG-422 (26 Aug, P1, resolved): "Internet Issues | **Recharge done but internet not working**"
- BUG-307 (19 Aug, P1, resolved): "csp ka kahna hai **plan active hai to customer ki service band kyu gayi hai** pls check & confirm"
- BUG-28 (30 Jul, P1, resolved): "cx ne recharge live aa rha h ping nhi aa rha **cx ka net nhi chal rha** pls check" — logged **Ping delay: 64 Days**
- BUG-202 (14 Aug, P1, resolved): "Installation ke time CX ne ₹800 payment ki thi aur CX ko 14 days ka Internet bhi milna tha. However, CX ki App mein abhi recharge karne ka option aa raha hai" — the install-day promise not holding
- BUG-156 (12 Aug, **P0**, resolved): "CX ne recharge kiya hai, lekin unhe iska isp payout ticket abhi tak nahi mila hai. **cx ka internet band hai**"

**A1 — install-speed, voiced**
- BUG-445 (27 Aug, P1, open): "CX unke office mein hai aur CX booking kar rahe hain, but CX ke app mein aa raha hai ki **is area mein WIOM ka connection available nahi hai**"
- BUG-43 (5 Aug, P1, VoC **rejected**): "ek installation complete karne mein **lagbhag 2 ghante** lag jaate hain aur multiple calls karni padti hain… 'Isse achha to is process ko band hi kar do, main ab installation nahi karunga'"
- BUG-291 (19 Aug, P2, resolved): "jo bhi lead ati hai **wo system se cancel ho jati hai** jiski wajah se installation percentage kaafi down hota ja raha hai"
- VoC (8 Aug, **accepted**): "No lead reschedule option for CSPs during heavy rain, hurting conversion"

**A2 — install-pipeline friction (the shape install-speed pain actually takes)**
- BUG-165 (12 Aug, URGENT, resolved): "CSP installation kr rhe hai **Selfie ke aage process nhi ho pa rha hai**"
- BUG-297 (19 Aug, P1, resolved): "CSP installation kar raha hai but **error aa rha hai ki net already in use**"
- BUG-252 (17 Aug, URGENT, resolved): "38 netbox 1 week pahle return kiya hai but netbox order karne ka option nahi aa raha hai… **new connection kaise install karein**"
- BUG-115 (9 Aug, P2, resolved): "CX ki lead install kar rahe the, lekin installation process ke dauraan **lead unke App se automatically remove ho gayi**"

**B2 — reliability metric disputes**
- BUG-369 (23 Aug, P1, rejected): "**GX38002: Customer End – 90 Mbps | CSP App – 59.69 Mbps**… CSP App mein incorrect speed show ho rahi hai, jiski wajah se Seva Sthiti kharab ho rahi hai"
- BUG-435 (27 Aug, P1, open): "**20 mein se 11 CXs ka Optical Power issue fix kar diya hai, phir bhi percentage increase nahi hui**… App mein Speed issue show ho raha hai, lekin CX end par speed bilkul sahi hai"
- BUG-108 (9 Aug, P1, resolved): "Unke **215 active connections** hain, lekin app par 87% show ho raha hai. Sirf 5 CX ki power theek nahi hai, toh percentage itna kam kaise?"
- VoC (30 Aug, **accepted**): "Peak-time speed data lacks exact timestamp, slowing CSP root-cause diagnosis"

**A3 — install metric disputes, incl. the doctrine-tension ticket**
- BUG-324 (20 Aug, P1, resolved): "connection install kardia hai **24 hours k andar phr bhi out of SLA** show ho rahi hai"
- BUG-56 (6 Aug, P2, VoC **accepted**): "woh **line maintenance kar rahe hain**… kisi bhi lead ko accept nahi kar rahe hain. Iske bawajood unke app mein **Delay Count automatically badh raha hai**" — reliability work colliding with the speed metric
- VoC (21 Aug, resolved, no accept/reject call): "Seva Sthiti penalizes CSP for customer-caused installation delays"

## Data quality notes

- **Lens bias, stated loudly**: this is CSP-frontline VoC. CSPs relay customer pain but over-represent operational friction and money-flow, and *under-represent install-wait pain structurally* — a customer angry about a slow install complains to customer care or sales, or silently drops out of the funnel; none of that reaches this portal. The near-zero A1 count is expected from this lens and **must not be read as "customers don't care about speed."** Symmetrically, B1 reaching this channel at all (customers chasing CSPs hard enough that CSPs escalate) is a severity signal.
- **This data cannot answer**: what customers would trade between a faster install and a steadier connection; how many customers churned or never converted due to install delays; actual time-to-install distribution; whether the disputed Seva Sthiti numbers are in fact wrong.
- Category field is unreliable ("Other" = 183/521; "Connectivity / Service" contains carry-fee and payout tickets) — all classification here is from free text, not the category column.
- Portal listing views under-report history; per-ticket history exists only on ticket pages, and lane-move direction was only computed for the 37 experience-lane rows (21 moved in from Bug, 12 direct, 4 migrated; 8 reclassified out as Bug — counted separately from the 13 accepted / 10 rejected).
- Six BUG refs are duplicated across distinct tickets; counts above are ticket-id level.
- Intake volume grew ~5× across the window, so raw week-over-week theme counts partially reflect portal adoption, not incidence; late-window shares were compared against the 54% corpus baseline before being called trends.

## Open flags

- **VI-ACCESS-1**: no direct customer VoC source in this corpus. A customer-care/Kapture export of *customer-raised* tickets (install-delay vs service-down, with timestamps) is the evidence that would settle the margin note; needs an export the operator can pull.
- **VI-ACCESS-2**: no funnel/ops data locally for time-to-install (lead created → activated) or for drop-off between booking and install; the absence of A1 complaints cannot substitute for it.
- **VI-EVENT-1**: the entire B2 cluster (37 tickets) rests on Seva Sthiti's peak-time-speed and optical-power values, whose truth is contested by CSPs with side-by-side readings (e.g., BUG-369: 90 vs 59.69 Mbps; BUG-499: −23.39 vs −34 dBm). Whether app/portal values match device truth is unverified → route to code-truth-agent before any doctrine argument leans on these metrics.
- **VI-SAMPLE-1**: A1 (n=5) and B1 (n=10) are small; the 2:1 ratio is directional texture, not a load-bearing statistic. The doctrine call should rest on VI-ACCESS-1/-2 evidence plus F2–F4's structural signals.

*Prepared by insight-agent, 31 Aug 2026. Snapshot: portal pull 31 Aug 2026 5:56 pm IST; helper: `~/Desktop/Understanding Issues/refresh.py`.*
