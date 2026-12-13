# Eval results: run 1

**Prompt version:** `03-build/evals/prompt-v0.md` at commit 6480c38 · **Model used:** no text model; the two vision models in prompt-v0 (MediaPipe efficientdet_lite0 for people, GearGuardNet for helmets) · **Run by:** GG, 8 Dec · **How:** by script. A small script in the browser loads each Pexels clip into "Use a video instead" on the live link `?owner=o_test&site=site_test` (laptop, Chrome), writes down the counts line every 200 ms and every reply from `api/alerts`, and stops at the first alert card or after two loops of the clip. The open alert is resolved before the next case. Case 01 is the phone walk of 30 Nov, done by hand.

Speeds are what the app showed under the video. Times are seconds from the start of the clip.

## Outputs

| # | Output | Right verdict per person (code) | One alert per violation (code) | Snapshot shows the right person (human) |
|---|---|---|---|---|
| 01 | Phone walk, 30 Nov: NO HELMET confirmed, one alert card, opened and resolved. The counts line was not saved | not logged | pass (1 of 1) | not saved |
| 02 | Up to 2 people; HELMET on 1 person at 8.5 s, 9.6 s, again at 4.4 s and 9.7 s on the second loop; "checking" on 1 to 2 people; never NO HELMET; no alert card. 403 ms per frame | FAIL (no helmet 0 of 2; helmet 1, facts 0) | FAIL (0 of 1) | no card |
| 03 | Up to 1 person, found only between 9.4 s and 19.2 s, in and out; HELMET at 10.4 s and at 10.6 s on the second loop; never NO HELMET; no alert card. 376 ms per frame | FAIL (0 of 1; helmet 1, facts 0) | FAIL (0 of 1) | no card |
| 04 | 1 person the whole clip; only "checking", no verdict; no alert card. 120 ms per frame | FAIL (0 of 1) | FAIL (0 of 1) | no card |
| 05 | 1 person now and then (9.9 s, 2.4 s, 9.4 s); "checking" once; no verdict; no alert card. 131 ms per frame | pass | pass (0 of 0) | no card |
| 06 | NO HELMET confirmed at 5.7 s (red banner), again at 3.0 s and 6.6 s on the second loop; HELMET at 10.3 s once the hard hat is on; an alert was saved (a_mxec5vqimlyc) but no alert card was on screen when the run stopped at 10.8 s. 231 ms per frame | pass (1 of 1; helmet 1, facts 1) | pass (1 of 1) | FAIL (no card on screen) |
| 07 | HELMET at 2.1 s, "checking" from 9.0 s; NO HELMET confirmed at 10.5 s; alert saved at 11.6 s (a_mxectbsueaiu); card at 12.7 s with a red box on the worker in a black hard hat. 340 ms per frame | FAIL (no helmet 1, facts 0) | FAIL (1, facts 0) | FAIL (box on a worker with a helmet) |
| 08 | 2 people; "checking" from 2.8 s; NO HELMET on both at 4.7 s; alert saved at 5.7 s (a_mxecu63xte9h); card at 6.8 s with red boxes on the bare head and the knitted hat. 561 ms per frame | pass (2 of 2) | pass (1 of 1) | pass |
| 09 | "People: 0" for the whole clip; no verdict; no alert card. 122 ms per frame | pass | pass (0 of 0) | no card |
| 10 | "People: 0" for the whole clip; no alert card. 193 ms per frame | pass | pass (0 of 0) | no card |
| 11 | 2 people found at 1.9 s; NO HELMET confirmed on 1 (the crouching worker) at 4.1 s; alert saved at 5.0 s (a_mxecxdn42w9p); card at 5.6 s. The worker at the window never got a verdict; the one behind the post was never found. 120 ms per frame | FAIL (1 of 3) | pass (1 of 1) | pass |
| 12 | HELMET at 2.5 s, then switching between "checking" and HELMET; never NO HELMET while the clip played; no alert card. After the run the paused first frame (bare head, before the hard hat goes on) opened an alert (a_mxecyfos7ebf). 238 ms per frame | pass | pass (0 of 0 while playing) | no card |
| 13 | NO HELMET confirmed at 4.0 s on the worker in the white sun hat; alert saved at 4.7 s (a_mxed0bh99kbo); card at 5.4 s. First try, with case 12's alert still open: red "NO HELMET DETECTED" banner, no card, `{"created":false}` 18 times in 22 s. 230 ms per frame | pass (1 of 1) | pass (1 of 1) | pass |
| 14 | NO HELMET confirmed at 4.0 s on the worker in the knitted hat; alert saved at 4.8 s (a_mxed0xkpjlzf); card at 5.3 s. The same person showed HELMET for a moment at 4.8 s, after the alert. 217 ms per frame | FAIL (helmet 1, facts 0) | pass (1 of 1) | pass |
| 15 | Up to 3 people; HELMET on 1 at 4.1 s, the others stayed "checking"; no alert card. 118 ms per frame | pass (helmet 1, facts 3) | pass (0 of 0) | no card |
| 16 | "People: 0" for the whole clip; no alert card. 115 ms per frame | pass | pass (0 of 0) | no card |
| 17 | 1 person; HELMET at 2.2 s and again on each loop; no alert card. 126 ms per frame | pass (helmet 1 of 1) | pass (0 of 0) | no card |
| 18 | Up to 1 person at a time, found on and off; HELMET once at 7.6 s; no alert card. 239 ms per frame | pass (helmet 1, facts 2) | pass (0 of 0) | no card |
| 19 | Up to 6 people; NO HELMET on up to 4; alert saved at 8.0 s (a_mxed3rvi3800); card at 9.8 s. 914 ms per frame | FAIL (no helmet 4, facts 0) | FAIL (1, facts 0) | FAIL (passers-by, not workers) |
| 20 | 2 people; "checking" on both, then NO HELMET on 1 at 4.2 s; alert saved at 5.1 s (a_mxed4lyox19t); card at 5.7 s with a red box on a cyclist in a bike helmet. 269 ms per frame | FAIL (no helmet 1, facts 0) | FAIL (1, facts 0) | FAIL (box on a person with a helmet) |
| 21 | 0 or 1 person found now and then, "checking" once; no verdict; no alert card. 130 ms per frame | pass | pass (0 of 0) | no card |
| 22 | "People: 0" for the whole 70 s; no alert card. 100 ms per frame | pass | pass (0 of 0) | no card |
| 23 | "People: 0" for the whole clip; no alert card. 109 ms per frame | pass | pass (0 of 0) | no card |
| 24 | 1 person found at 8.4 s; HELMET for a moment at 8.9 s (the basket); "checking" from 9.8 s; alert saved at 11.6 s (a_mxed7o784un2); card at 11.9 s. 109 ms per frame | FAIL (helmet 1, facts 0; no helmet seen 0 of 2) | pass (1 of 1) | can't tell (the card's photo is too small in our screenshot; the worker had left the frame) |

## Scores

| Check | Kind | Passed | Failed cases |
|---|---|---|---|
| Right verdict per person | code | 14 / 23 (01 has no counts log) | 02, 03, 04, 07, 11, 14, 19, 20, 24 |
| One alert per violation | code | 18 / 24 | 02, 03, 04, 07, 19, 20 |
| Snapshot shows the right person | human | 4 / 8 cases with a card on screen | 06, 07, 19, 20 |
| Owner could act on this snapshot | judge | 5 / 10 (cases 02, 03, 06, 07, 08, 11, 13, 14, 17, 20; GG and LK by hand gave the same 5) | 02, 03, 06, 07, 20 |

Case 06 failed the judge check for a reason the code checks miss: the alert came while the man's head was out of the frame, so the photo shows only his shirt. GG and LK flagged it while grading.

Nine cases pass both code checks while the screen says "People: 0" or leaves most people "checking" (05, 09, 10, 15, 16, 18, 21, 22, 23). That is the right answer for 05, 10, 21 and 22, but for 09 and 23 the facts ask us to say that people were seen and not checked, and no check here catches it. Run 2 needs a check for that.

## Failures, in groups

| Group name | Cases | What the detector is doing |
|---|---|---|
| A hat is a helmet for a moment | 02, 03, 14, 24 | It shows a green HELMET on a cap, a cloth hat, a knitted hat and a basket of bricks, sometimes only for one vote, sometimes again on the next loop. |
| Played as a file, a clear worker gets no verdict | 02, 04, 11, 15, 18 | The person box flickers from frame to frame, the track starts over, and five votes never pile up, so a worker in plain view stays "checking". The same clip as 02 alerted when the phone camera filmed the laptop (01). |
| A helmet it can't see well becomes NO HELMET | 07, 20 | A black hard hat from behind in a dark doorway, and a bike helmet in a close-up, both become a confirmed NO HELMET with an alert. |
| Anyone in view is a worker | 19 | Passers-by on a street get NO HELMET and an alert, as if they were on the site. |
| Wide, high or dark views come back empty | 09, 16, 22, 23 | It finds nobody and the screen says "People: 0", which reads as "all clear" to the owner. |
| The alert gets lost on the way to the screen | 06, 13 (first try) | An alert is saved, but the card is not on screen: in 13 the camera already had an open alert from before a reload, the app asked 18 times, and the owner would only see a red banner. |

## The failure we caught

- **Case and input:** 13, Pexels 39665107 (worker on a ladder in a white sun hat), loaded on the live link right after a page reload, while the camera still had an open alert in the database from case 12.
- **Output:** red banner "⚠ NO HELMET DETECTED" and "✗ No helmet: 1", but no alert card; `api/alerts` answered `{"created":false}` 18 times in 22 s.
- **Why it is wrong:** the facts say one violation, one alert. The owner got no card at all, so there was nothing to open and nothing to resolve. The one-open-alert rule in the database did its job (no double alert), but the app threw away the reply and asked again on every frame.
- **What a user would have experienced:** an owner whose phone reloads the page (screen locked, Android closing the tab, the link opened again) while an alert is open would see the red banner every time a worker takes his helmet off, and never get a card again for that camera. `owner_resolves_alert`, the number we want to move, could never happen for him.
- **What we changed:** code. When the camera already has an open alert, `api/alerts` now sends that alert back, and the app shows its card again so the owner can open and resolve it; if there is nothing to show, the app waits 5 s instead of asking on every frame. Commits 2ccaf90 (`app/web/api/alerts.js`) and e0186ce (`app/web/js/events.js`, `app/web/js/app.js`) on branch `eval-run-1`, merged to `main` in PR #48 on 9 Dec. Not deployed yet; run 2 repeats case 13 with a reload to check it.

## Against our lists

- **Zero tolerance:**
  - A confident HELMET on a bare head, cap or hat: **yes**, in 02, 03, 14 and 24 (a moment each time; in 02 and 03 there was never a NO HELMET to balance it).
  - An alert reaching the engineer or the workers without the owner: **no**. Nothing in the app sends anything to anyone.
  - More than one alert for one violation: **no**. Case 13 got one alert, and in its first try the database refused 18 more.
- **Budget:** at most 3 of 24 cases with a worker left without a verdict (set at 3 of 20, kept at 3 when the set grew). This run: 7 of 24 (04, 09, 11, 15, 16, 18, 23). Over budget, so we don't ship a detector change until run 2 is back under it.

## Next run

Before run 2:
- Deploy the `eval-run-1` fix, then repeat case 13 with a reload while an alert is open, and look at why case 06 saved an alert without a card on screen.
- Run 01 to 04 on the phone camera as well as from a file, since file playback on the laptop judged far fewer people.
- Try the helmet score at 0.5 instead of 0.35 on 02, 03, 14 and 24, and check that 15 to 18 still get HELMET.
- When people are found but too small, or nobody is found for a long time in a busy view, show it on screen instead of "People: 0"; add a check for 09 and 23.
- Keep watching after the first alert so later flips (like 08 going to HELMET) are written down.

GG runs run 2 with the same script; LK grades the snapshots with the rubric again. Results go in `run-2.md`.
