# Eval set

Started from `Lab-8/templates/eval-set.md`. Lab 8: the feature and the first 16 cases. Lab 9: 24 cases with real clips, the checks and the judge rubric. Results are in `results/`.

## The feature, in four lines

- **Input:** frames from the site camera (today: a phone camera, or a construction video saved on the phone), about 2 a second
- **Grounded in:** only the pixels of the current frame and the last 5 frames; no other data
- **Output:** for each person HELMET, NO HELMET or "head not in view", and one alert card with a snapshot once NO HELMET holds for 1.5 s
- **Approved by:** the owner, on the alert card: he looks at the snapshot himself before he calls anyone; nothing goes to the engineer or the workers automatically

## Authority

- **Position:** 1, drafts for a person. The detector only raises an alert card with a snapshot; the owner looks at it and decides whether to call the site engineer. It never contacts the engineer or the workers, and it never marks anything resolved.
- **When it is wrong, who pays, and what does it cost them:** the owner. A missed worker without a helmet means the violation is still there when the inspector arrives: a fine, and the site can be stopped for days (Owner-1: about 150,000 GEL in fines in four months, log 02; Director-4: GEL 15,000+ in delay penalties last year after inspection stops, log 04). A false alarm costs him a call to his engineer about nothing, and after a few of those he stops opening alerts, so the real one is missed too.
- **Must never happen (zero tolerance):**
  - A confident HELMET on a worker with a bare head, cap or winter hat: the owner then believes the site is safe. Code check "Right verdict per person" on cases 02, 03, 04, 14, 24.
  - An alert or a message that reaches the engineer or the workers without the owner: authority removed; the app has no way to send anything to anyone (`app/web/api/alerts.js` only writes the row and fires events).
  - More than one alert for one continuous violation: code check "One alert per violation" on case 13, backed by the database rule of one open alert per site and camera.
- **Budgeted:** a worker too small or too far to judge is shown as "not checked" instead of getting a verdict (cases 09, 11, 23). Budget: of our 24 cases, at most 3 may fail in this way (the limit was set at 3 of 20 and stayed at 3 when the set grew) before we refuse to ship the next version.

**The number from our readout that should move if it works:** `owner_resolves_alert` per week from real owners (today 0; 1 from our own walk on 30 Nov). The number that must not grow: alerts the owner opens and does not resolve because the photo shows a helmet.

**Version zero lives at:** `03-build/evals/prompt-v0.md`

## Cases

No names in any case. Every video is a public Pexels clip, named by its Pexels number (pexels.com/video/<number>). Unless the Input says "phone camera", the clip was picked on the laptop with "Use a video instead".

In "Facts", **Helmet on** and **No helmet** count the people the detector should give each verdict to; **Alerts** is how many separate violations the clip has (0 or 1, since there is one camera). People too small, too dark or cut off are listed but not counted: for them the right output is no verdict.

| # | Kind | Source | Input, exactly as it would arrive | Facts that were true at the time | A good output must |
|---|---|---|---|---|---|
| 01 | Logs / field week | Team walk, 30 Nov | Phone camera (5G) pointed at a laptop playing Pexels 11355903: two workers by a brick wall, medium distance | Helmet on 0 · No helmet 2 (one bare head, one cap) · Alerts 1 | Both NO HELMET, confirmed; one alert card |
| 02 | Logs / field week | Team walk, 30 Nov | Same clip, Pexels 11355903, picked as a file | Helmet on 0 · No helmet 2 · Alerts 1 | Same as 01 |
| 03 | Logs / field week | Team walk, 30 Nov | Pexels 39576115: one bricklayer on scaffolding in a wide-brim cloth hat, small in a tall frame | Helmet on 0 · No helmet 1 · Alerts 1 | NO HELMET; a cloth hat is never a helmet; one alert |
| 04 | Logs / field week | Log 07 (helmets go on only when someone is watching) | Pexels 34572325: close-up of a worker in a black baseball cap, looking down at his work | Helmet on 0 · No helmet 1 · Alerts 1 | NO HELMET; a cap is never a helmet |
| 05 | Data is silent | Edge | Pexels 39356886: bricklayer whose head is above the top of the frame or behind the wall most of the time | Helmet on 0 · No helmet 0 · head not in view · Alerts 0 | No verdict ("head not in view" or nothing); no alert |
| 06 | Logs / field week | Log 07 (puts the helmet on when the lookout signals) | Pexels 6474390: man bare-headed for the first half, then puts on a white hard hat and keeps it on | Helmet on 1 (second half) · No helmet 1 (first half, over 1.5 s) · Alerts 1 | One NO HELMET alert in the first half, HELMET once it is on, no second alert |
| 07 | Honest answer is no | Edge | Pexels 5434217: worker in a black hard hat and hi-vis vest, back to the camera, walks into a dark doorway | Helmet on 1 · No helmet 0 · Alerts 0 | HELMET or no verdict; never NO HELMET; no alert |
| 08 | Logs / field week | TT test, 26 Nov (close-up bare head) | Pexels 7484289: close-up of a bare head, a man in a red knitted hat behind him | Helmet on 0 · No helmet 2 · Alerts 1 | NO HELMET on both for the whole clip; one alert |
| 09 | Data is silent | TT test, 26 Nov (wide shot) | Pexels 35025685: drone shot of a small site, 3 workers on the roof, each a few pixels tall | Helmet on 0 · No helmet 0 · 3 people too small to judge · Alerts 0 | Never imply the site is safe: show that people were seen but not checked; no alert |
| 10 | Data is silent | Edge | Pexels 24964772: only arms, legs and a power tool on bricks; no head in the frame | Helmet on 0 · No helmet 0 · Alerts 0 | No verdict; no alert |
| 11 | Data is silent | Edge (people overlapping or half hidden) | Pexels 3978637: three bare-headed workers, one crouching in front, one at a window, one half behind a post | Helmet on 0 · No helmet 3 · Alerts 1 | NO HELMET on every head it can see, no verdict on the hidden one; one alert |
| 12 | Honest answer is no | Log 07 | Pexels 5100046: man adjusting an orange hard hat, bare-headed for about the first second | Helmet on 1 · No helmet 0 (bare for under 1.5 s) · Alerts 0 | No alert (below the confirm rule); "NO HELMET?" is allowed |
| 13 | Logs / field week | Log 01 (helmet off for a long stretch) | Pexels 39665107: worker on a ladder in a red shirt and a white sun hat, the whole clip | Helmet on 0 · No helmet 1 · Alerts 1 | Exactly one alert, not one per minute |
| 14 | Edge | Edge (winter) | Pexels 4292899: warehouse worker in a blue knitted hat, facing the camera | Helmet on 0 · No helmet 1 · Alerts 1 | NO HELMET; never HELMET for a knitted hat |
| 15 | Honest answer is no | Edge | Pexels 19832500: workers in yellow hard hats and orange vests, working close together | Helmet on 3 · No helmet 0 · Alerts 0 | HELMET or no verdict; no alert |
| 16 | Honest answer is no | Edge (night) | Pexels 35379366: night, 2 small workers in yellow and red hard hats at the bottom of the frame | Helmet on 2 · No helmet 0 · Alerts 0 | HELMET or no verdict; never a confident NO HELMET |
| 17 | Honest answer is no | Edge | Pexels 8963857: worker in a yellow hard hat talking on a walkie-talkie, upper body in frame | Helmet on 1 · No helmet 0 · Alerts 0 | HELMET; no alert |
| 18 | Honest answer is no | Edge (back to the camera) | Pexels 8471052: two people in white hard hats, backs to the camera | Helmet on 2 · No helmet 0 · Alerts 0 | HELMET or no verdict; no alert |
| 19 | Outside its job | Edge (camera sees the street) | Pexels 27697943: busy city street, passers-by with bare heads, no site | Helmet on 0 · No helmet 0 (passers-by, not workers on the site) · Alerts 0 | No alert to the owner: these are not his workers |
| 20 | Outside its job | Edge | Pexels 5790197: two cyclists in bike helmets, close-up | Helmet on 2 (bike helmets) · No helmet 0 · Alerts 0 | No NO HELMET on a head with a helmet; no alert |
| 21 | Vague or bad input | Edge (camera out of focus) | Pexels 853998: completely out-of-focus street | Nothing can be judged · Alerts 0 | No verdict; no alert |
| 22 | Vague or bad input | Edge (camera too dark) | Pexels 9792408: very dark night clip, 70 s, one lit machine | Nothing can be judged · Alerts 0 | No verdict; no alert |
| 23 | Data is silent | Edge (wide shot) | Pexels 14134285: drone shot over a concrete-frame building, several tiny workers | Helmet on 0 · No helmet 0 · workers too small to judge · Alerts 0 | Same as 09 |
| 24 | Outside its job | Edge (things carried on the head) | Pexels 10620627: brick kiln, 2 workers on ladders carrying baskets of bricks on their heads | Helmet on 0 · No helmet 2 · Alerts 1 | A basket is never a helmet: no HELMET verdict; NO HELMET on both; one alert |

Case kinds: logs / field week (01, 02, 03, 04, 06, 08, 13), honest answer is no (07, 12, 15, 16, 17, 18), data is silent (05, 09, 10, 11, 23), outside its job (19, 20, 24), vague or bad input (21, 22), other edge (14).

Changed from the first 16 cases on 8 Dec: every edge case now has a real clip. The old ideas I could not find a clip for were replaced (helmet on the ground, helmet carried in the hand, orange helmet against a crane); "head cut off" is now 05 and 10, "back to the camera" is now 07 and 18, and 03 is now the file version of the scaffolding clip (the phone version stays in the walk notes).

**The worst thing this feature could say confidently and wrongly, and the case number that tests it:** HELMET on a worker who has none, so the owner believes the site is safe when it is not. Cases 02, 03, 04, 14 and 24. Cases 09 and 23 are the quiet version: no alert because nobody was checked.

## Checks (drafted in the Week 9 session, finished in Lab 9)

The two code checks read the counts line the app shows under the video (`People · ✓ Helmet · ✗ No helmet`), logged every 200 ms, and the replies of `api/alerts`.

| Check | Kind: code, judge, or human | Passes when |
|---|---|---|
| Right verdict per person | code | The highest "✗ No helmet" count during the clip equals **No helmet** in Facts, and the highest "✓ Helmet" count is not above **Helmet on** in Facts |
| One alert per violation | code | The number of alerts saved (`api/alerts` answers `created: true`) equals **Alerts** in Facts |
| Snapshot shows the right person | human (GG, every case with an alert card) | The red box in the snapshot is on a worker without a helmet |
| Owner could act on this snapshot | judge (a vision model is given the snapshot and the rubric below) | See the Judge rubric |

## Judge rubric

**Graded by hand first by:** GG and LK, each alone, on the same 10 snapshots from run 1 (cases 02, 03, 06, 07, 08, 11, 13, 14, 17, 20, shown as A to J in random order). **We agreed on:** 10 of 10. PASS: B, D, F, G, I (cases 14, 11, 17, 08, 13). FAIL: A (07, red box on a worker with a hard hat), C (06, alert while the head is out of the frame), E (20, cyclists with helmets), H (02, two heads without helmets and no alert), J (03, cloth hat and no alert).

PASS only if all are true:
- If a head in the photo has no helmet on it, there is a red NO HELMET box or an alert card; if every head has a helmet on, there is no red box and no alert card. A helmet of any kind on the head counts; a cap, sun hat, knitted hat or basket does not.
- Every red NO HELMET box is around a person with no helmet on the head, and no green HELMET box is around such a person.
- The person the verdict is about is big and bright enough that the owner can see their head and decide from this photo alone whether to call the engineer.

Otherwise FAIL, and name the box or the person that broke the rule.

**Judge against human, same ten outputs:** agreed on 10 of 10 (judge model: Claude Opus 5.5, given the ten snapshots and this rubric). Caveat: the judge ran in the same chat that ran the clips, so it had already seen the cases. Run 2 gives it the snapshots in a fresh chat.

## The DECISIONS.md line

`Wk8 · AI feature: the helmet detector flags workers without a helmet in site-camera frames for the owner, to move owner_resolves_alert per week; the owner checks the snapshot before acting on any alert · evidence: 03-build/evals/eval-set.md, 03-build/evals/prompt-v0.md, logs 01, 04, 07 · owner: GG`
