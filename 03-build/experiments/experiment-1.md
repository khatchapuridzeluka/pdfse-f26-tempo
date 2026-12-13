# Experiment 1

Started from `Lab-8/templates/experiment-1.md`. Written before the first day, then frozen. The commit that adds this file is the freeze: after it, only the run log and the result sections change.

**The drop this is about:** between `owner_opens_invite_link` and `system_detects_violation`: 37 to 1 on the plain link, 27 Nov to 1 Dec. The link was delivered to 0 field-week owners (`03-build/analytics/break-readout.md`, sections 3 and 8).

**Baseline, measured before any change:** 0 `owner_resolves_alert` from people outside our team, 27 Nov to 1 Dec. It rests on 3 owners asked and 0 links delivered. Read in PostHog (Trends on `owner_resolves_alert`, internal filter on) and in Neon (`select site_id, status, count(*) from alerts group by site_id, status;`): no resolved alert outside our own sites. The query is in the readout, section 1. The public dashboard still showed 0 on 12 Dec.

## The bet

| Part | Ours |
|---|---|
| Hypothesis | Owners do not reach an alert because nobody has put the link and a construction video in their hands and shown them the first tap. It is not because they do not want the alert. |
| Change | For 7 days, we call each owner and send a personal link plus one construction video on WhatsApp in the same call. Then we stay on the line while he taps "Use a video instead" and picks the video. By hand, no code. LK calls Owner-1 and Director-4, GG calls New-1. **The link:** `https://web-inky-five-8pqepadzuq.vercel.app/?owner=<code>&site=<code>`, with random codes for each owner. The codes are kept in our team chat and not in this public repo, because anyone who has them could fire events as that owner. **The video:** Pexels 39665107 (worker on a ladder in a sun hat), the same for all three. It raised one alert and passed all four checks in eval run 1 (case 13, on a laptop). Other clips of workers without helmets raised no alert there (cases 02, 03, 04). |
| Metric | How many of the 3 owners fire at least one `owner_resolves_alert` on their own `site_id` within 7 days. A tap made by one of us does not count. PostHog Trends on `owner_resolves_alert`, broken down by `site_id`, internal filter on, checked against `select site_id, count(*) from alerts where status = 'resolved' and site_id in (<the three site codes>) group by site_id;` in Neon. |
| Success threshold | 2 or 3 of the 3 owners resolve at least one alert, with the link delivered to all 3. |
| Failure threshold | 0 of 3 resolve an alert although the link reached all 3. |
| Decision rule | **Success:** the call-plus-video start becomes how every new owner joins, and Telegram goes back on the plan for Sprint 3. **Failure:** a video demo is not enough to get an owner to act. LK and Owner-1 put the C220 on his site first, and we test the real camera for a week before anything else. **Exactly 1 of 3, or the link reached fewer than 3:** run 7 more days with the next owners from the readout and claim nothing. |

**Who runs it:** LK (Owner-1 and Director-4, and reads the metric) and GG (New-1) · **Starts:** 14 Dec · **Ends:** 20 Dec (7 days)

**Before day 1:** the reload fix from eval run 1 (PR #48) is deployed, and we play the video on a phone, as it arrives through WhatsApp, with `?owner=o_test&site=site_test`, to see that it still raises an alert.

**What we will not change while it runs:** the live site (nothing is deployed between 14 and 20 Dec, so detector changes from eval run 2 wait), the detector settings in `03-build/evals/prompt-v0.md`, the alert card with Open and Resolved, and the consent line. The Telegram bot stays off. Our own walks keep using `?owner=o_test&site=site_test`, so they stay filtered out.

**What we already suspect:** Our own field plan says "An owner only produces real events if a camera watches his site" (`03-build/sprints/sprint-2.md`). Owner-1 was promised the C220 on his site (F1), so he may only care once it runs on his own site, not on a video. If so, his row fails, and the decision rule already says what we do then.

## Run log

One line each day it runs: what happened, and any owner who did not follow the plan.

No entries yet.

## Result (filled in when it ends, not before)

Not yet.
