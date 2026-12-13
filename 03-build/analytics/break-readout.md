# Field-week readout

Started from `Lab-8/templates/break-readout.md`. Counts, never percentages. Counted on 1 Dec, 20:30 Tbilisi, in PostHog (US project, internal filter on) and in the Neon SQL editor (`alerts` table). Times are Tbilisi (UTC+4).

**Our state:** B: live, nobody came. The gate passed on 30 Nov (GG's phone walk, `03-build/sprints/sprint-2.md`), but no field-week owner reached an alert: Owner-1's camera was not installed (mid-week line in `sprint-2.md`), and from 27 Nov 14:03 until the fix on 1 Dec the plain live link could not raise an alert for anyone (section 3). No message to Director-4 or New-1 is recorded either: the "Opened?" column in `sprint-2.md` is empty, so we count the link as delivered to 0 owners.

## 1. Is it real?

| Source | Count of `owner_resolves_alert` | Window | How it was counted |
|---|---|---|---|
| PostHog | 0 | 27 Nov 00:00 to 1 Dec 20:30 | Trends insight on the dashboard, internal filter on: hides `site_test`, `site_gg_walk`, `site_demo`, and hosts containing `localhost` or `127.0.0.1` |
| Database | 0 | same | `select site_id, status, count(*) from alerts group by site_id, status;` returns `site_demo` open 1, `site_gg_walk` resolved 1, `site_test` resolved 2: no resolved alert outside our own sites |

**Match:** yes, 0 = 0. Without the filter it also matches: PostHog 3 `owner_resolves_alert` = 3 resolved rows (2 on `site_test`, 1 on `site_gg_walk`), and 4 `system_detects_violation` = 4 rows, one per alert.

## 2. Prediction against reality

**Our prediction, pasted from `sprint-2.md` exactly as committed:** "**By Lab 8:** 3 `owner_resolves_alert` events from real people, not our team, all from Owner-1's site, because it is the only site with our camera. Also: 5 `system_detects_violation` on Owner-1's site."

| What we predicted | Predicted | Real |
|---|---|---|
| `owner_resolves_alert` from real people, Owner-1's site | 3 | 0 |
| `system_detects_violation` on Owner-1's site | 5 | 0 |

**Did "we are wrong if" fire?** No, it could not: "Owner-1 opens fewer than half of his alerts" needs at least one alert on his site, and there were 0 `system_sends_alert` there. The prediction failed one step earlier than the rule we wrote: the camera never reached his site.

## 3. Where people stop

Nobody outside the team can be told apart in our events before 1 Dec: every visitor to the plain link shared the same codes (`o_demo` / `site_demo`). So this table counts every visitor to the plain production link, `https://web-inky-five-8pqepadzuq.vercel.app`, with our own walks on `site_test` and `site_gg_walk` left out.

| Journey step (event name, pasted) | Count, plain link, 27 Nov to 1 Dec |
|---|---|
| `owner_opens_invite_link` | 37 |
| `system_detects_violation` | 1 |
| `system_sends_alert` | 1 |
| `owner_views_alert` | 0 |
| `owner_resolves_alert` | 0 |

**Widest drop:** between `owner_opens_invite_link` and `system_detects_violation`: 37 to 1.

## 4. Who is standing at the drop

**The actor:** the system. The one alert on the plain link (27 Nov 14:03, `a_mwytd3bkl1dy`) was never opened or resolved, and the database allows one open alert per site and camera. Because every visitor shared `site_demo`, that one open alert blocked every later visitor from getting an alert at all. Our team is the second actor: the field-week link did not reach the owners on time.

| Person or group (code names) | What reached them | What they did | What they did not do |
|---|---|---|---|
| Visitors to the plain link (unknown; 25 opens from data-centre cities in the US, Australia, Estonia, the UK and South America, likely link previews; 12 from Georgia, which we cannot tell apart from our own) | The start screen | Opened the page | Got an alert: after 27 Nov 14:03 none was possible |
| Owner-1, owner, Tbilisi | Nothing: the C220 was not installed (F1 did not happen) | | Received the link |
| Director-4, founder, Kutaisi | Nothing recorded: no message with the link is logged | Nothing we can see in our events | Got the link. He gets a personal link on the experiment 1 call (14 to 20 Dec) |
| New-1, owner or director | Nothing recorded: no message with the link is logged | Nothing we can see in our events | Got the link. He gets a personal link on the experiment 1 call (14 to 20 Dec) |

**One timing or count that sizes the drop, and the query or insight it came from:** 35 of the 37 plain-link opens came after the alert that blocked the site (27 Nov 14:03), 10 of them from Georgia; 0 new alerts were created on the plain link after it. PostHog SQL: `select countIf(timestamp > toDateTime('2026-11-27 10:03:36')) as after_block, countIf(timestamp > toDateTime('2026-11-27 10:03:36') and properties.$geoip_country_code = 'GE') as after_block_ge, count() as total from events where event = 'owner_opens_invite_link' and properties.site_id = 'site_demo' and properties.$host = 'web-inky-five-8pqepadzuq.vercel.app'` returned 35, 10, 37. Fixed on 1 Dec: each phone now gets its own random codes (`app/web/js/events.js` on `main`, live since 1 Dec).

## 5. What the data refuses to say

| Question | Who we ask (code name) | Asked by, and by when |
|---|---|---|
| Did he open the link, and what did he expect to see when he did? | Director-4 | LK, on the experiment 1 call, by 20 Dec |
| Can our camera go on his site this week, or would he try TEMPO first on a video of his own site? | Owner-1 | LK, on the experiment 1 call, by 20 Dec |
| Would an owner who has never met us try it on a video at all, or only with his own site's camera? | New-1 | GG, on the experiment 1 call, by 20 Dec |

Every conversation is logged in `01-discovery/interview-logs/`, numbered on from log 07.

## 6. Claims

**Direction (two claims our counts support):** (1) The journey works end to end on production: on GG's walk the alert opened at 23:24:15, was viewed 6 seconds later and resolved 5 seconds after that, and PostHog matched the database at every step. (2) One shared default site breaks the product for everyone after the first alert nobody resolves: 35 opens and 0 new alerts after 27 Nov 14:03.

**Not yet (one claim we are tempted to make, and who we must ask first):** "Owners will open and resolve TEMPO alerts." No owner has seen one yet; ask Director-4 and Owner-1 first.

## 7. What changes

Decided from the counts (LK):

**Comes off the plan:** the Telegram bot this sprint (S2, S4): 0 owners reached the alert screen we already have, so a second channel cannot move the north star yet.

**Goes on:** putting the plain link and one construction video into 3 owners' hands, with a call: link delivered to 0 field-week owners so far. This is experiment 1: `03-build/experiments/experiment-1.md`.

Added to `DECISIONS.md`:

`Wk8 · Field-week read: predicted 3, real 0; widest drop at owner_opens_invite_link to system_detects_violation (37 to 1), actor: the system (one shared site blocked new alerts after one unresolved alert, fixed 1 Dec); Telegram bot comes off this sprint, link plus video to 3 owners goes on · evidence: 03-build/analytics/break-readout.md · owner: LK`

## 8. Who is next

**Our field table as a funnel:** asked 3 · link delivered 0 recorded in `sprint-2.md` · opened 0 · did the first step 0 · reached the north star 0. We count only what is recorded.

| Next person (code name, role) | Channel, and our evidence for it | Sent by | Sent in the lab? |
|---|---|---|---|
| Director-4, founder, Kutaisi | Phone call, then the link on WhatsApp: we reached him by phone for log 04 | LK (was TT; moved in issue #47) | No: no message is recorded from the lab. The link goes out on the experiment 1 call, 14 to 20 Dec |
| Owner-1, owner, Tbilisi | In person: log 02 and test-plan session 1 were face to face | LK | No: same, on the experiment 1 call |
| New-1, owner or director | Facebook message, where we found him (Georgian construction groups, test plan) | GG | No: same, on the experiment 1 call |

**The exact message we sent:** none is recorded from the lab. The message that goes with each personal link on the experiment 1 call, written in Georgian on WhatsApp right after the call: "We are the KIU student team you talked with about helmet fines this autumn. On our test, the helmet alert reached the phone, was opened and was marked fixed within 11 seconds. Here is your own link and a short site video: could you try it once, open the alert and tap Resolved, by Friday 18 Dec?" Whoever sends it pastes the exact text here if it changes. Do not promise Telegram or say photos are deleted after 30 days: the alert shows on screen only, and the snapshot never leaves the phone.

**Target before Lab 10:** 3 new people holding a working link.
