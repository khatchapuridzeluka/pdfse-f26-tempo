# TEMPO Safety: web version (iPhone, Android, laptop)

The same helmet check as the Android app, in the browser. Open the link, tap **Start camera**, point at people.

- **Live:** https://rubikg6.github.io/tempo-helmet-web/
- Works in Safari on iPhone and in Chrome on Android. Must be opened over `https` (the camera is blocked otherwise).
- First start downloads about 40 MB of models; after that the browser caches them.
- Everything runs on the phone. No video or photo is uploaded anywhere.

Same boxes as the app: solid green helmet, dashed amber checking, dashed red "NO HELMET?" while it confirms, solid red + banner + beep once a person has been helmet-less for 1.5 s, dashed grey when the head is out of view. **Save photo** opens the share sheet on phones ("Save Image") and downloads elsewhere. Vibration works on Android only; iPhone gets the beep.

## How it is built

No build step: plain HTML, CSS and JavaScript modules.

| File | Mirrors (Android) | What it does |
|---|---|---|
| `js/app.js` | `MainActivity.kt`, `OverlayView.kt` | Camera, overlay, status bar, alarm, snapshot |
| `js/pipeline.js` | `PersonDetector.kt`, `HelmetClassifier.kt`, `SafetyAnalyzer.kt` | Person detection, then helmet check per person crop |
| `js/tracker.js` | `PersonTracker.kt` | Frame-to-frame tracking, voting, 1.5 s confirmation |

Constants are copied one for one from the Kotlin files; change both together.

| Runtime | Model | Loaded from |
|---|---|---|
| [MediaPipe Tasks Vision](https://www.npmjs.com/package/@mediapipe/tasks-vision) 0.10.20 (WASM) | `models/efficientdet_lite0.tflite` (people) | jsDelivr CDN |
| [ONNX Runtime Web](https://www.npmjs.com/package/onnxruntime-web) 1.20.1 (WASM, 1 thread) | `models/gear_guard_net.onnx` (helmet, vest) | jsDelivr CDN |

`gear_guard_net.onnx` is Qualcomm's float ONNX export of the same GearGuardNet model the Android app uses (BSD-3-Clause), with its external weights merged into one file. Its outputs match the TFLite version to within 1e-4.

## Run locally

```bash
cd app/web
python -m http.server 8123
```

Open http://localhost:8123 (localhost counts as secure, so the camera works). To test with a clip instead of the camera, put it in `app/web/testvideos/` (git-ignored) and open `http://localhost:8123/?video=testvideos/<file>.mp4`.

## Deploy

The live site is this folder pushed to the `main` branch of `rubikg6/tempo-helmet-web`, served by GitHub Pages:

```bash
git subtree split --prefix app/web -b web-deploy
git push https://github.com/rubikg6/tempo-helmet-web.git web-deploy:main --force
```

## Gate build: alert, Resolved, PostHog, database

For the Lab 7 gate, the demo is also the product: a confirmed "no helmet" opens an **alert card** with a snapshot; **Open** shows the alert, **Resolved** closes it. Events follow `03-build/analytics/event-schema.md`.

| Journey step | What the owner sees | Event | Fired by (Vercel) | Fired by (any static host) |
|---|---|---|---|---|
| Opens the page | intro screen | `owner_opens_invite_link` (source from `?src=`) | browser | browser |
| Violation confirmed (1.5 s) | alert card appears | `system_detects_violation`, `system_sends_alert` (channel `screen`) | server, after the row is inserted | browser |
| Taps Open | full alert with snapshot | `owner_views_alert` (source `list`) | browser | browser |
| Taps Resolved | "Resolved at HH:MM" | `owner_resolves_alert` ★ | server, after the row is updated | browser |

- **No site nearby:** tap **Use a video instead** and pick a construction video saved on the phone (MP4 or WebM). Footage is never uploaded.
- **Ids:** `?owner=o_…&site=site_…` in the URL. Our test record is `?owner=o_test&site=site_test` (filtered out in PostHog). Without them, each phone gets its own random codes (`o_…` / `site_…`), made on the first visit and kept in the browser, so an alert one visitor leaves open never blocks another. (Until 1 Dec everyone shared `o_demo` / `site_demo`; one alert from 27 Nov is still open there.)
- **One open alert per camera**, enforced by the database (`one_open_alert_per_camera` index). A retried or repeated create inserts nothing and fires nothing; resolving twice fires once.
- **Snapshots stay on the device.** No photo, name or URL ever goes into an event or the database.

### Deploy on Vercel (rungs 1 to 4)

1. **PostHog:** create a project, copy the Project API key (`phc_…`) into `js/config.js` → `POSTHOG_KEY`, and set `POSTHOG_HOST` to your region.
2. **Neon:** create a free Postgres database and copy its connection string.
3. **Vercel:** New Project → import the team repo → **Root Directory `app/web`**, Framework "Other", no build command. Environment variables (names in `.env.example`): `DATABASE_URL`, `POSTHOG_KEY`, `POSTHOG_HOST`. Deploy.
4. Open `https://<project>.vercel.app/api/health` → `{"ok":true}` means server mode. The table is created on the first call.
5. On a phone on mobile data: open the production URL with `?owner=o_test&site=site_test`, **Use a video instead**, wait for the alert, Open, Resolved.

### Reconcile (rung 4) and dashboard (rung 5)

- PostHog: Trends, total count of `owner_resolves_alert` for the window.
- Neon SQL editor: `select count(*) from alerts where status = 'resolved' and resolved_at >= '[start]' and resolved_at < '[end]';`
- Dashboard: Trends on `owner_resolves_alert`; Funnel `system_sends_alert` → `owner_views_alert` → `owner_resolves_alert`; Retention on `owner_resolves_alert`. Internal filter: `site_id` is not `site_test`, Host does not contain `localhost`. Share → public link → README.

### Tested (26 Nov, desktop Chrome, local mode)

- Public-domain interview clip (Wikimedia Commons): alert card after the violation was confirmed, Open, Resolved; all five events fired in order with the schema's properties.
- `api/` against an in-memory Postgres: 13 checks pass, including the retry guard, one open alert per camera, resolve-twice, and PostHog 1 = database 1.
- **Limits found:** on a wide building-site shot (workers far from the camera) the detector found **0 or 1 of the 4 to 5 workers**: a person must be at least 10% of the frame height. On a close-up of a bare head, the label flipped to "HELMET" after a few seconds. Use clips with workers at medium distance, and count false alarms before trusting the numbers.
- Not tested: the Vercel/Neon deploy itself (needs the team's accounts), and phones.
