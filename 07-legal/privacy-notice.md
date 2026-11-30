# TEMPO privacy notice

TEMPO is a student project at Kutaisi International University (team: Luka Khachapuridze, Tekla Tsitelishvili, Giorgi Gagua). This page says what the live app at https://web-inky-five-8pqepadzuq.vercel.app keeps about you, why, where, and who can see it. It describes the app as it runs today, not the product we plan to build.

## What never leaves your phone

- **The camera video, or the video file you pick.** The helmet detector runs inside your browser. No frame is uploaded.
- **The snapshot on the alert card.** It is made on your phone and stays there. "Save photo" saves it to your own phone only.
- **Names, phone numbers, faces.** The app never asks for them and has nowhere to store them.

## What we keep

### 1. One row per alert, in our database (Neon, Postgres, AWS US East 2, Ohio)

Table `alerts`, exactly these columns:

| Column | What it is |
|---|---|
| `id` | our random alert code, like `a_mx3npmpta0bk` |
| `owner_id` | your owner code from the link (`?owner=`), like `o_demo`; not your name |
| `site_id` | the site code from the link (`?site=`), like `site_demo` |
| `camera_id` | which camera, like `cam_1` |
| `violation_type` | always `no_helmet` today |
| `people_in_view` | how many people the camera saw at that moment |
| `seconds_confirmed` | how long the violation was seen before the alert (1.5) |
| `status` | `open` or `resolved` |
| `created_at`, `resolved_at` | when the alert opened and when you tapped Resolved |

**Why:** to show you the alert, to know it was fixed, and to check that our analytics count matches this table.

### 2. Usage events, in our analytics (PostHog, US cloud)

Events: `owner_opens_invite_link`, `system_detects_violation`, `system_sends_alert`, `owner_views_alert`, `owner_resolves_alert`.

Properties sent with them: `owner_id`, `site_id`, `camera_id`, `alert_id`, `violation_type`, `people_in_view`, `seconds_confirmed`, `channel`, `delivered`, `seconds_since_detect`, `minutes_since_alert`, `source`, `fired_by`, the page address (`$host`, `$current_url`) and the time.

**Added by PostHog itself, not by our code:** the IP address the event came from (your phone's, or our server's in the US), and a country and city looked up from it. We checked this on 30 Nov: our own walk was stored with a Tbilisi IP. We are turning on PostHog's "Discard client IP data" setting (TT, the project admin). After that no IP address is kept, though PostHog may still keep the country and city it looks up before dropping the IP. Events sent before the switch keep their IP until we delete the project.

**Why:** to count how many alerts get opened and resolved each week. That count is how we judge whether TEMPO is useful.

### 3. Hosting logs (Vercel)

Vercel, which serves the app, logs each request (time, address requested, IP address) for its own short retention. We do not export or keep these logs.

### 4. Files your browser downloads from a public CDN

On first start your browser downloads the AI runtime from cdn.jsdelivr.net. That service sees the request the same way any website does. We get nothing from it.

## Who sees it

- **Our team of three** can open the database and the analytics project.
- **Anyone with our public dashboard link** (it is in our project README, and our lecturer uses it to grade us) sees counts only: alerts sent, opened, resolved per week. No codes and no IP addresses.
- **Nobody else.** We do not sell or share data. Our own test data uses `site_test` and is filtered out of the counts.

The owners we work with are known to us by a code name (Owner-1, Director-4). Their real names and phone numbers stay in our team chat and are never put into the app, the database or the analytics.

## How long

Until the course project ends. Then we delete the Neon project and the PostHog project. If you want your alerts deleted earlier, tell the team member who sent you the link; we delete every row and event with your owner code.

## Consent

The line under the Start button on the app says what is recorded. You agree to it by tapping **Start camera** or **Use a video instead**. If you do not agree, close the page: nothing is recorded until you tap one of them, except the one `owner_opens_invite_link` event when the page loads.
