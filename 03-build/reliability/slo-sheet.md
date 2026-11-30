# SLO sheet

One promise to the owner, how we measure it, and the target.

## The promise, in Shota's words

> "When the camera sees one of my workers without a helmet, I see it on my phone within a minute, while he is still standing there."

Why this one: today an owner has "no idea" until the inspector arrives (log 04), and the specialist only comes every 4 to 5 days (logs 01, 02). An alert that arrives after the worker has put his helmet back on, or gone home, is the same as no alert.

## How we measure it

| | |
|---|---|
| **Event** | `system_sends_alert` |
| **Properties** | `delivered` (true or false) and `seconds_since_detect` |
| **Good alert** | `delivered = true` and `seconds_since_detect <= 60` |
| **Bad alert** | `delivered = false`, or `seconds_since_detect > 60` |
| **Where we read it** | PostHog SQL, internal filter on (`site_id != 'site_test'`, host not `localhost`) |

```sql
select
  countIf(properties.delivered = true and toFloat(properties.seconds_since_detect) <= 60) as good,
  count() as total
from events
where event = 'system_sends_alert'
  and properties.site_id != 'site_test'
  and timestamp > now() - interval 7 day
```

## Target

**95 of every 100 alerts are good, over the last 7 days.** With fewer than 20 alerts in the window we write "too little data" instead of a percentage.

## Where we stand (30 Nov)

- 1 alert outside `site_test` in the last 7 days that the owner saw (GG's walk) plus 1 on `site_demo` that nobody opened: too little data.
- **Known gap:** in today's build the alert is shown on the same screen that detected it, so `seconds_since_detect` is always 0 and `delivered` is always true. The measure only becomes real when alerts go out by Telegram (`channel = telegram`, LK's story). Until then this SLO can only fail if the alert is never saved: the app then shows "Could not save the alert" and no `system_sends_alert` fires, so a missing alert is invisible here. Next step: count those failures as their own event.

**Owner of this sheet:** GG · **checked:** every Monday, at the weekly look at the dashboard
