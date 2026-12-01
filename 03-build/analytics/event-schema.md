# Event Schema

Your metric is only as good as your instrumentation. Every row here becomes one `capture()` call in Week 7 and one dashboard tile. Names are copied from this file, never retyped.

**North star:** Alerts resolved per active owner per week.

**North star event:** `owner_resolves_alert`

**How the north star is computed from events:** count of `owner_resolves_alert`, per owner with at least one `owner_views_alert` in the window, per calendar week (Monday to Sunday). A week covers at least one full gap between the safety specialist's visits (01, 02).

## Events

| Step | Event (actor_verb_object) | Fired by | Properties (never a name, phone, email, photo, or message text) | Owner | Live |
|---|---|---|---|---|---|
| Acquisition | `owner_opens_invite_link` | owner (browser, once on load of the owner page) | owner_id, site_id, source (whatsapp, in_person, other) | LK | yes, 27 Nov (browser, production) |
| Activation (setup) | `owner_connects_telegram` | owner (server, when the bot receives /start with the owner's token) | owner_id, site_id | LK | no: the Telegram bot is not built (slip rule) |
| Journey step 2 | `system_detects_violation` | system (server, after the alert row is inserted) | owner_id, site_id, camera_id, alert_id, violation_type (no_helmet), people_in_view, seconds_confirmed | GG | yes, 27 Nov (server, production, test record) |
| Journey step 3 | `system_sends_alert` | system (server, after the Telegram call returns) | owner_id, site_id, alert_id, channel (telegram, screen), delivered (true, false), seconds_since_detect | LK | yes, 27 Nov, `channel` = `screen` only (server, production, test record) |
| Reliability (SLO miss) | `system_alert_failed` | system (browser, when saving the alert fails and the app shows "Could not save the alert") | owner_id, site_id, camera_id, reason (network, server) | GG | no: not built yet; counts as a miss in `03-build/reliability/slo-sheet.md`; GG, before the Telegram story ships |
| Activation (precursor) | `owner_views_alert` | owner (browser, once on load of the alert page) | owner_id, site_id, alert_id, minutes_since_alert, source (telegram, list) | TT | yes, 30 Nov (browser, production, GG's phone walk on `site_gg_walk`) |
| Activation (north star) ★ | `owner_resolves_alert` | owner (server, after the update returns a row) | owner_id, site_id, alert_id, minutes_since_alert | TT | yes, 27 Nov (server, production, test record) |
| Retention | `owner_resolves_alert` again in a later week | Retention insight on the north star event, no new event | | TT | |

## Rules we are following

- One name per event, one spelling, lowercase with underscores.
- `owner_id` (our own id, like `o_7f3a`) on every event. Nothing that identifies a real person.
- Never on an event: snapshots or their URLs, names, phone numbers, Telegram chat ids, camera IP addresses, RTSP links.
- The north star event is fired by the person who receives the value.

## Reconcile plan

Before we believe the dashboard, we count the north star event a second way.

**Event most likely to fail silently:** `system_detects_violation`
**How it would fail:** double fire: the detector retries a POST that timed out, the server inserts the alert twice, and one violation becomes two alerts and two Telegram messages.
**The check that would catch it:** count the rows in `alerts` for the same window and compare them to the event count; also check that no camera has two `open` alerts at the same time.
**Who runs the check in Week 7:** TT



## Gate reconcile (Lab 7)

**Production URL walked:** https://web-inky-five-8pqepadzuq.vercel.app/?site=site_gg_walk · **walked by:** GG · on a phone, mobile data: yes (5G, Wi-Fi off), 30 Nov, phone camera pointed at a construction clip on a laptop; alert at 23:24:15, Open at 23:24:21, Resolved at 23:24:26 (Tbilisi)

**So far (27 Nov):** one test alert on `o_test` / `site_test` through the live API: created once, the retried create inserted nothing, resolved once, a second resolve changed nothing. PostHog Activity shows one `owner_resolves_alert` from production; the database has one resolved alert. Recount both in the window of the phone walk below.

| Source | Count | Window | Exactly how it was counted |
|---|---|---|---|
| PostHog | 1 | 27 Nov 00:00 to 30 Nov 23:40 (Tbilisi) | Trends insight on the dashboard, total count of `owner_resolves_alert`, internal filter on (`site_test` hidden); the same in SQL: one event, `site_gg_walk`, alert `a_mx3npmpta0bk`, 23:24:26 |
| Database | 1 | same | `select count(*) from alerts where status = 'resolved' and site_id <> 'site_test';` (Neon SQL editor): one row, `a_mx3npmpta0bk`, resolved 23:24:26 |

**Match:** yes, 1 = 1, and it is the same alert id and the same second in both

**If no, first:** not needed. One thing we found on the walk: on the plain URL (`site_demo`) no alert card appeared, because an alert from 27 Nov (`a_mwytd3bkl1dy`) is still open there, and the database allows one open alert per site and camera. The guard works as built; the walk used `?site=site_gg_walk` instead.

**Silent failure we predicted:** double fire of `system_detects_violation` · **Did it happen?** no: PostHog has 3 `system_detects_violation` events (one each on `site_test`, `site_demo`, `site_gg_walk`) and the `alerts` table has 3 rows, one per site · **Guard built in:** the database allows one open alert per camera, so a retried or repeated create inserts nothing and fires nothing (checked on 27 Nov)

**Internal filter set in PostHog:** `site_id is not site_test` and `Host does not contain localhost` · **widened on 1 Dec** to `site_id` is not `site_test`, `site_gg_walk` or `site_demo` (our own walks and tests), and Host does not contain `localhost` or `127.0.0.1`; every team walk from now on uses `?owner=o_test&site=site_test` · **our test record is:** owner `o_test`, site `site_test`

**Checked by:** GG, 30 Nov · **events still not Live, with owner and by when:** `owner_connects_telegram` (LK, needs the Telegram bot)