# SLO sheet

One promise. Not a list. Started from `Lab-9/templates/slo-sheet.md`.

| | |
|---|---|
| **The promise, in our user's words** | "When the camera sees one of my workers without a helmet, I see it on my phone within a minute, while he is still standing there." The promise is our wording of the moment Director-4 described: "As the founder, I have no idea whether workers on-site are actually wearing helmets and harnesses today, until the Labor Inspection arrives" (log 04), and the safety specialist only comes every 4 to 5 days (logs 01, 02). An alert that arrives after the worker has put his helmet back on, or gone home, is the same as no alert. |
| **Indicator (how we measure it)** | Event `system_sends_alert`, properties `delivered` and `seconds_since_detect` (both in `03-build/analytics/event-schema.md`). A good alert has `delivered = true` and `seconds_since_detect <= 60`; anything else is a miss. Read in PostHog SQL with the internal filter on (query below). |
| **Target and window** | 95 percent of alerts good (delivered within 60 seconds of the detection) over the last 7 days. |
| **Error budget** | 5 in every 100 alerts may miss in a 7-day window. With fewer than 20 alerts in the window, we write "too little data" instead of a percentage. |
| **What we do when the budget is spent** | The next sprint fixes delivery before any new story: no new feature ships while the 7-day number is below 95. GG decides, because GG owns this sheet and the detector side; LK joins once alerts go out by Telegram (his story). |
| **Today, with honest numbers** | 13 Dec: 1 real measurement. A person outside our team, on a personal link, got one alert at 18:07 Tbilisi time: `delivered = true`, `seconds_since_detect = 0`, then opened it 45 seconds later and resolved it at 18:08 (PostHog, internal filter on). The alerts from eval run 1 (8 Dec) were all on `site_test`, which the filter hides. One measurement is far too few to claim 95 percent. On 1 Dec: 0 real measurements. Outside our test site there are 2 `system_sends_alert` events, both ours (GG's phone walk on `site_gg_walk`, 30 Nov, and one on `site_demo`, 27 Nov), and both are now hidden by the internal filter. Both read `seconds_since_detect = 0`. That is far too few, and not from real owners, so we claim nothing yet. |
| **Known risk** | The indicator cannot fail yet. In today's build the alert is shown on the same screen that detected it, so `seconds_since_detect` is always 0 and `delivered` is always true. It becomes a real measure only when alerts go out by Telegram (`channel = telegram`, LK's story S4). Until then the only way the promise breaks is an alert that is never saved: the app shows "Could not save the alert" and no `system_sends_alert` fires, so that miss is invisible here. Next step: fire a `system_alert_failed` event (to be added to the event schema with `Live: no`; owner GG, before the Telegram story ships) and count it as a miss. **Seen in eval run 1 (8 Dec, laptop, `03-build/evals/results/run-1.md`, case 06):** an alert was saved, but its card was not on screen when the script stopped. We do not know why yet. It matters here because the server fires `system_sends_alert` with `delivered = true` right after the database insert, before the card is shown, so a card that never appears would still count as a good alert. |

```sql
-- PostHog SQL, last 7 days; the same sites the internal filter hides
select
  countIf(properties.delivered = true and toFloat(properties.seconds_since_detect) <= 60) as good,
  count() as total
from events
where event = 'system_sends_alert'
  and properties.site_id not in ('site_test', 'site_gg_walk', 'site_demo')
  and properties.$host not like '%localhost%'
  and properties.$host not like '%127.0.0.1%'
  and timestamp > now() - interval 7 day
```

**Owner of this sheet:** GG · **checked:** every Monday, at the weekly look at the dashboard
