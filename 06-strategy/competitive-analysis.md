# Competitive analysis

Started from `Lab-11/templates/competitive-analysis.md`. The source is `01-discovery/competitive-landscape-seed.md` (17 workarounds from logs 01 to 07).

**Rules for this file:** every row names the log it comes from. Quotes from logs 01, 04 and 06 are exact. Logs 02, 03 and 05 are reconstructed from notes, and log 07 is translated from notes, so their lines are not presented as word for word. Answers marked *(assumption)* or *(from Interview 2)* in logs 03 and 05 are not counted.

## 1. What they use today

Strongest first. Kind: **direct** (does the same job the same way), **indirect** (does the same job another way), **workaround** (something people stitch together), **nothing** (the job is left undone).

| What they use | Kind | What it does, and where it falls short | Logs |
|---|---|---|---|
| **The visiting safety specialist, plus the engineer's word on the days between** | Indirect | The owner pays a specialist who rotates between sites and comes to each one about once every 4 days (log 02), or every 4 to 5 days or once a week (log 01). He points out violations and, in one company, leaves a checklist (02). Between his visits everything rests on the engineer: "Until the next visit, monitoring that issue relies solely on my verbal oversight." (01) and "I can't chase every worker every minute to keep their helmets on." (01) | 01, 02, 03, 04 |
| **The owner's own checks: phone calls, weekly syncs, random site visits, bonuses** | Workaround | The director holds weekly syncs with engineers and safety officers, sends executives on random site visits every two weeks, pays foremen monthly bonuses, and spends 4 hours a week phoning engineers before audits. He still says: "As the founder, I have no idea whether workers on-site are actually wearing helmets and harnesses today, until the Labor Inspection arrives." (04). The owner in log 02 tries to be strict; nothing is automated. | 02, 04 |
| **Workers reminding each other, or helmets on only when someone is watching** | Workaround | On one site, workers urge each other: "we control even each other. It is very encouraged to urge each other to put on our helmets" (06). On a small crew, helmets go on when someone is watching, and a crew member at the gate signals when an inspector arrives so everyone puts them on in time (07). | 06, 07 |
| **The labor inspector** (not chosen, but it is how violations get found today) | Nothing | Inspectors come about once or twice a year per site, unannounced (01, 04). They find the violation by warning or fining the company, then set a deadline to fix it (01). The safety log is "done by hand at the last minute right before an inspector arrives" (04). | 01, 02, 04 |
| **viAct** (Hong Kong): AI video monitoring for safety, researched on its own website | Direct | Connects to a site's existing cameras and watches them all the time for many violation types, PPE among them, and sends alerts to a safety team. Built for large companies across construction and other heavy industries; pricing by quote. **Nobody mentioned it.** No interviewee named any software, app or AI product (seed, "Not mentioned yet"). | nobody mentioned |

viAct facts, checked 21 Dec 2026: viact.ai home page; Verdantix product listing (more than 200 pre-built AI safety modules, construction and other high-risk industries); Robotics 24/7 case study with Alliad (PPE module: helmet, vest, shoes, gloves, on existing camera feeds); a&s Magazine (any site camera of 2 MP or more connects through an RTSP link); G2 and SpotSaaS (no public price, quote-based); The AI Insider (US$7.3M Series A, 2025). If viAct changes its offer, update this row.

## 2. The table

Rows are jobs in our users' words, not our features. Columns are the first column of section 1, the researched product, and TEMPO.

| Job | Logs | The specialist + the engineer's word | viAct | TEMPO today |
|---|---|---|---|---|
| Know whether workers are wearing helmets today | 01, 04 | Only on the day he visits; otherwise a phone call to the engineer | Yes, all day, on the site's cameras | Yes, on a phone camera or a video. No camera on a real site yet |
| Find a violation before the inspector does | 02, 03, 04 | Only what he sees on his visit | Yes, many types | Helmets only |
| Get a violation fixed between visits | 01, 02 | Rests on the engineer's word | Alerts go to a safety team | Open and Resolved work, but "Resolved" is only the owner's word |
| Put the edge fence back after lifting | 03, 05 | **Wins:** he sees it on his visit and can tell the crew | Sells fall and edge monitoring | **Lost:** we don't detect fences |
| Keep the site free of litter | 02, 05 | **Wins:** he sees it on his visit | Not checked | **Lost:** we don't detect it |
| Have the safety log ready for the inspector | 04 | Paper log, filled in at the last minute | Sells dashboards and reports | **Lost:** we have no log or report |

**Rows we lose: 3 of 6** (fence, litter, safety log). On site, the specialist wins those three: he sees everything at once and can talk to the people who fix it.

## 3. What each lost row means

| Lost row | Next work or refusal | Where it is written |
|---|---|---|
| Put the edge fence back after lifting | **Next work.** Fences are the most common violation named (03, 05), but no ready model detects them, so helmets test the same idea first. Fences come back after owners resolve helmet alerts for 2 weeks. | `03-build/mvp-boundary.md`, cut list, row "Fence, harness and litter detection" |
| Keep the site free of litter | **Next work, later.** Lower cost so far (02, 05). Comes back as its own category if "other" becomes a large share of alerts. | `03-build/mvp-boundary.md`, cut list, rows "Litter and site-order as a separate category" and "Fence, harness and litter detection" |
| Have the safety log ready for the inspector | **Next work, as a hypothesis.** An alert history page is how a log could start, and it is our switching-cost hypothesis. Not in the build yet. | `03-build/mvp-boundary.md`, cut list, row "Reports dashboard"; `06-strategy/moat-statement.md`, Claim 3 |

## 4. The one to beat

The visiting safety specialist. On the day he is there he sees fences, PPE and litter at once and can tell the crew to fix them, and every owner we spoke to keeps him. What we must do better is the 3 or 4 days in between, when "monitoring that issue relies solely on my verbal oversight" (log 01) and the founder has "no idea whether workers on-site are actually wearing helmets and harnesses today" (log 04). We work alongside him, not instead of him.
