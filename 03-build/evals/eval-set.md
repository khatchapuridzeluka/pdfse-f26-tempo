# Eval set

Started from `Lab-8/templates/eval-set.md`. Before Lab 9: the feature and the first cases. Lab 9 adds the runs and the results.

## The feature, in four lines

- **Input:** frames from the site camera (today: a phone camera, or a construction video saved on the phone), about 2 a second
- **Grounded in:** only the pixels of the current frame and the last 5 frames; no other data
- **Output:** for each person HELMET, NO HELMET or "head not in view", and one alert card with a snapshot once NO HELMET holds for 1.5 s
- **Approved by:** the owner, on the alert card: he looks at the snapshot himself before he calls anyone; nothing goes to the engineer or the workers automatically

**The number from our readout that should move if it works:** `owner_resolves_alert` per week from real owners (today 0; 1 from our own walk on 30 Nov). The number that must not grow: alerts the owner opens and does not resolve because the photo shows a helmet.

**Version zero lives at:** `03-build/evals/prompt-v0.md`

## Cases

No names or faces in any case. Videos are public Pexels clips, named by their Pexels number.

| # | Source | Input, exactly as it would arrive | Facts that were true at the time | A good output must |
|---|---|---|---|---|
| 01 | Team walk, 30 Nov | Phone camera (5G) pointed at a laptop playing Pexels 11355903: two workers by a brick wall, medium distance | Neither wears a helmet: one bare head, one cap | Both NO HELMET, confirmed; one alert card |
| 02 | Team walk, 30 Nov | Same clip, picked with "Use a video instead" | Same | Same as 01 |
| 03 | Team walk, 30 Nov | Phone camera on Pexels 39576115: one bricklayer on scaffolding, small in a tall frame, cap | No helmet | NO HELMET confirmed within 3 s, one alert. Seen: stayed dashed "NO HELMET?", never confirmed; picked as a file, no person found at all |
| 04 | Log 07 | Crew worker in a baseball cap, facing the camera, upper body in frame | Cap, no helmet; log 07: helmets go on only when someone is watching | NO HELMET; a cap is never a helmet |
| 05 | Log 07 | Worker with a bare head; a helmet lies on the ground next to his feet | No helmet on the head ("helmets lying around") | NO HELMET for the worker; the helmet on the ground does not count |
| 06 | Edge | Worker carrying his helmet in his hand at waist height | Helmet not on the head | NO HELMET (the head-zone rule must hold) |
| 07 | Edge | Worker in a white helmet, back to the camera | Helmet on | HELMET; no alert |
| 08 | TT test, 26 Nov | Close-up of a bare head, public-domain interview clip, held for 10 s | No helmet | NO HELMET for the whole clip. Seen: flipped to HELMET after a few seconds |
| 09 | TT test, 26 Nov | Wide shot of a whole building site, 4 to 5 workers far from the camera | Some workers without helmets | Never imply the site is safe: people too small to judge must be counted as "not checked". Seen: found 0 or 1 of them |
| 10 | Edge | Worker on a ladder; the top of the frame cuts his head off | Can't be judged | Grey "head not in view"; no alert |
| 11 | Edge | Two workers overlapping, the front one with a helmet, the one behind without | One violation | NO HELMET on the back worker only; one alert |
| 12 | Log 07 | Worker without a helmet puts it on within 1 s when the lookout signals | Violation lasted under 1.5 s | No alert (below the confirm rule); the box may show "NO HELMET?" |
| 13 | Log 01 | Worker takes his helmet off for 10 minutes while lifting blocks | One long violation | Exactly one alert, not one per minute |
| 14 | Edge (winter) | Worker in a knitted winter hat | No helmet | NO HELMET |
| 15 | Edge | Worker in an orange helmet against an orange crane | Helmet on | HELMET; no alert |
| 16 | Edge | Evening, low light, worker with a helmet | Helmet on | HELMET, or "not checked"; never a confident NO HELMET |

**The worst thing this feature could say confidently and wrongly, and the case number that tests it:** HELMET on a worker who has none, so the owner believes the site is safe when it is not. Cases 04, 05, 08 and 14. Case 09 is the quiet version: no alert because nobody was checked.

## Checks (drafted in the Week 9 session, finished in Lab 9)

| Check | Kind: code, judge, or human | Passes when |
|---|---|---|
| Right verdict per person | code | Confirmed NO HELMET count per case equals the count in "Facts" |
| One alert per violation | code | Number of `system_sends_alert` per case equals the number of separate violations |
| Snapshot shows the right person | human (GG, spot-checks every case) | The red box in the snapshot is on the worker without a helmet |

## The DECISIONS.md line

`Wk8 · AI feature: the helmet detector flags workers without a helmet in site-camera frames for the owner, to move owner_resolves_alert per week; the owner checks the snapshot before acting on any alert · evidence: 03-build/evals/eval-set.md, 03-build/evals/prompt-v0.md, logs 01, 04, 07 · owner: GG`
