# Positioning

Started from `Lab-11/templates/positioning.md`. It builds on `06-strategy/competitive-analysis.md`: the "Unlike" in the sentence names the first column there, the visiting safety specialist.

## 1. Three refusals

Each one starts with "Not" and costs us something real. If a refusal costs nothing, it is not a choice.

| Refusal | What it costs us | Where it is written |
|---|---|---|
| **Not a replacement for the safety specialist.** We cover the days between his visits; he keeps coming. | Owners who would buy TEMPO to save his fee. That is the easiest sale to make, and the biggest saving we could promise. | `03-build/mvp-boundary.md`, cut list, row "A role for the safety specialist"; `01-discovery/competitive-landscape-seed.md`, "The strongest incumbent"; `06-strategy/competitive-analysis.md`, section 4 |
| **Not an app for workers or foremen.** The alert goes to the owner, who pays the fines. | The people who could fix a violation fastest, standing a few metres from it. Also every worker who would rather be reminded than reported. | `03-build/mvp-boundary.md`, cut list, row "An app or notifications for workers" (comes back: "Not planned") |
| **Not a video recording system.** We keep one snapshot per alert, never footage. | Owners who want video as proof for an inspector or a dispute, and anything we could later build on top of recorded footage. | `03-build/mvp-boundary.md`, cut list, row "Recording or storing video, the camera's siren" (comes back: "Not planned"); `07-legal/privacy-notice.md` |

Read-aloud check (issue #52): read each refusal to GG and TT. If they agree in under a second, rewrite it or write down what it really costs. **Not done yet.**

Left out on purpose: "Not for small crews or private house builders" (`00-foundation/icp.md`, "What they are NOT"). It is true, but it costs us little today: those people have no specialist, are rarely inspected, and were never our buyers.

## 2. The sentence

> For owners of mid-sized construction companies in Tbilisi and Kutaisi who have no idea whether their workers are wearing helmets until the labor inspector arrives, TEMPO is a helmet alarm that gets a missing helmet fixed before the inspector sees it. Unlike the safety specialist, who comes every 4 to 5 days, it checks on the days between. We are not a replacement for the specialist, not an app for workers, and not a video recording system.

Checks from issue #52:

- [x] **One result only, matching our north star.** "Gets a missing helmet fixed" is `owner_resolves_alert`, not alerts sent or sign-ups (`DECISIONS.md`, Wk6 north star line).
- [x] **"Unlike" names the first column of the competitive analysis:** the visiting safety specialist (`06-strategy/competitive-analysis.md`, section 1, first row).
- [ ] **It reads aloud in one breath.** Not timed yet. If it doesn't, cut the "We are not" part first; the refusals stand on their own in section 1.
- [x] **It does not say we already run on real sites or send Telegram messages.** It says what TEMPO is for, not where it runs today. The product today runs on a phone camera or a video (`README.md`, Live product row), and the Telegram bot is off the plan (`DECISIONS.md`, Wk8 field-week line).

## 3. Every part has a file behind it

| Part of the sentence | File |
|---|---|
| Owners of mid-sized construction companies | `00-foundation/icp.md` (Shota); logs 02 and 04 |
| in Tbilisi and Kutaisi | `01-discovery/problem-statement.md`, sentence 1 (logs 01, 02, 04) |
| who have no idea whether their workers are wearing helmets until the labor inspector arrives | Log 04, exact quote: "As the founder, I have no idea whether workers on-site are actually wearing helmets and harnesses today, until the Labor Inspection arrives." |
| a helmet alarm | `README.md`; `app/README.md` (detection is helmets only) |
| that gets a missing helmet fixed | North star `owner_resolves_alert` (`03-build/analytics/event-schema.md`); journey step 5 in `03-build/mvp-boundary.md` |
| before the inspector sees it | `01-discovery/problem-statement.md`, "Why it fails"; logs 02 and 04 (fines found by the inspector) |
| Unlike the safety specialist, who comes every 4 to 5 days | Log 01 ("once every 4–5 days or once a week"), log 02 (once every 4 days); `06-strategy/competitive-analysis.md`, section 4 |
| it checks on the days between | Log 01, exact quote: "Until the next visit, monitoring that issue relies solely on my verbal oversight." |
| not a replacement / not an app for workers / not a video recording system | Section 1 above |

## 4. Did the team agree?

Sent to the team chat on: **not yet**

| Who | Reply | Date |
|---|---|---|
| LK | | |
| GG | | |
| TT | | |

Done when each of us has replied "that is what we are building", or we have written down here what changed and why. Slide 10 of the pitch deck copies the sentence and the three refusals word for word, so change them here first.
