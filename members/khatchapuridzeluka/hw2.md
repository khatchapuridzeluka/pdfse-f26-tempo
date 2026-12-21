# Homework 2 · Luka Khachapuridze (@khatchapuridzeluka) · TEMPO

Individual, 5 points, due before Lab 8. I am handing it in late, on 21 Dec, and I'm writing the journal entries now rather than during their weeks. Every claim points at a commit, a file, or a DECISIONS.md line. Where my work happened after the deadline, the date says so.

## 1. Ship report

What I personally built, wired, deployed, tested, or reviewed since Lab 6.

| What I shipped | Story or rung | Commit link(s), from my account | Live at the production URL? | Walked or checked by |
|---|---|---|---|---|
| Got the Tapo C220 to the team and set it up with Tekla, so we learned that its live stream only works on the site's local network | S3 (camera side), F1 prep | None from my account: TT committed the steps, https://github.com/khatchapuridzeluka/pdfse-f26-tempo/commit/0a43eb5 (`03-build/architecture/camera-setup.md`) | no: the stream works on the local network only | TT |
| Checked the architecture before we built on it | Lab 6 review | None from my account (review only); the file I checked: https://github.com/khatchapuridzeluka/pdfse-f26-tempo/commit/4dd8003 | no (docs) | LK and GG, as TT's ship report records |
| Tapo camera helmet monitor: reads the C220's RTSP stream on a laptop, finds people, checks each one for a helmet, and saves one photo per person per category every 10 seconds. Pan, tilt and zoom from the keyboard; one file per safety rule, so vests or fences can be added as new rules | S3 (camera-to-detection), late | https://github.com/khatchapuridzeluka/pdfse-f26-tempo/commit/bbac15d (PR #49, opened 8 Dec, merged 10 Dec) | no: it runs on a laptop next to the camera and saves photos locally; it does not post alerts to the production URL yet | Merged by PR #49; not yet run on a real site |
| Field-week readout line in DECISIONS.md, after the field week | Lab 8 readout | https://github.com/khatchapuridzeluka/pdfse-f26-tempo/commit/ced9255 (PR #50, 8 Dec) | no (docs) | Reviewed in PR #50 |

**What I owned and did not ship by Lab 8:** S2 (owner link and Telegram), S4 (Shota gets the message) and S6 (deploy and instrument) in `03-build/sprints/sprint-1.md`, and F1 (camera on Owner-1's site) in `03-build/sprints/sprint-2.md`. `sprint-2.md` marks S2, S4 and S6 as not done. Tekla deployed the gate build herself, and the Telegram bot was taken off the plan in the Wk8 field-week line. F1 did not happen, so Owner-1 never got his link (`sprint-2.md`, field week table).

**The piece I am least sure works for a real person, and how I will know:** the camera monitor on a real site. I only ran it against our own C220, never at Owner-1's site, so I don't know how it handles a full working day of distance, sun and workers bending down. It also only saves photos to a folder: nothing reaches the owner's phone yet. I will know when it runs for one full working day at Owner-1's site with his written yes (F1). I count the no-helmet photos and check each one by eye, and put the false-alarm count in `03-build/sprints/`. The plan is to do this before the 1 February price starts (`04-gtm/pricing-test.md`).

**One thing I did that was not my assigned story:** the camera monitor is detection work, which was GG's story S3. GG's detector ran on phone video, so I wrote a version for the fixed camera, because a real owner's site will have a fixed camera, not a phone: https://github.com/khatchapuridzeluka/pdfse-f26-tempo/commit/bbac15d

## 2. Pattern journal, Weeks 5 to 7

### Week 5 · One metric that matters

I am writing this late. My part was to put the prototype in front of the owners we already knew. In the test plan I took tester 1, Owner-1, the owner from log 02, and called him on 28 Oct. I also took tester 5, New-3, from my father's network. Owner-1's 150,000 GEL in fines over 4 months is why Tekla's north star counts alerts that get resolved, not alerts sent: a fine is only avoided if the violation is gone. My hack: Owner-1 was already in our logs, so booking his session took one phone call. `02-design/user-testing/test-plan.md` (testers 1 and 5), `DECISIONS.md` (Wk6 north star line)

### Week 6 · The smallest complete journey

I am writing this late. I got the Tapo C220 to the team, and Tekla and I set it up and watched its stream. That showed the stream only works on the site's own network, so the architecture puts detection on a laptop next to the camera. I checked the architecture before we built on it. In Sprint 1 I took three stories, S2, S4 and S6, and a fourth, F1, in Sprint 2. Taking that many was a mistake: I shipped none of them on time. `03-build/architecture/camera-setup.md`, `03-build/architecture/architecture.md`, `03-build/sprints/sprint-1.md`

### Week 7 · Ship to learn

I am writing this late. I co-own the MVP boundary v2 line, which brought the camera back, and the Telegram line. Neither was shipped by me in Week 7. Tekla deployed the gate build on public construction videos, and GG walked it on his phone on 30 Nov. My field-week person, Owner-1, was supposed to get his link in person when F1 installed the camera. The install did not happen, so he never got it. That is one of the three owners behind "link delivered: 0" in the readout. What I learned: an install was the wrong first step. A call plus a link plus a video is cheaper, and it is what experiment 1 tries. `03-build/sprints/sprint-2.md` (field week table), `03-build/analytics/break-readout.md` (section 8), `DECISIONS.md` (Wk7 MVP boundary v2 and Telegram lines)

## 3. My DECISIONS.md lines

> Wk7 · MVP boundary v2: a Tapo C220 camera streams live video to our detection software; when it sees a worker without a helmet, the owner gets a Telegram message with a snapshot, opens it, gets it fixed and marks it resolved. Reverses the camera cut in the Wk6 MVP boundary line · evidence: 03-build/mvp-boundary.md (Week 7 change), 01-discovery/interview-logs/01-Engineer-Kutaisi.md ("I can't chase every worker every minute"), 07-Site worker-Kutaisi.md (cameras already around the work area), 04-Construction Company Director-Kutaisi.md, 02-design/prototype-plan.md section 2, app/README.md on feat/helmet-detection-demo · owner: TT, LK

My part was the camera: the C220 we set up is what made a fixed camera on a site look possible. Log 07 says the workers' site already has cameras around the work area.

> Wk7 · Alerts reach the owner by a Telegram bot, not WhatsApp or SMS: a Telegram bot is free and set up in minutes, while WhatsApp and SMS need business verification or a paid number; not yet checked whether owners use Telegram, so we ask every field-week owner · evidence: 03-build/mvp-boundary.md (cut list, SMS or WhatsApp row), course repo Lab-6/setup/messages-out.md · owner: LK, TT, GG

The bot was my story (S2, S4). I did not build it, and the Wk8 field-week line took it off the sprint.

> Wk8 · Field-week read: predicted 3, real 0; widest drop at owner_opens_invite_link to system_detects_violation (37 to 1), actor: the system (one shared site blocked new alerts after one unresolved alert, fixed 1 Dec); Telegram bot comes off this sprint, link plus video to 3 owners goes on · evidence: 03-build/analytics/break-readout.md · owner: LK

Written after the deadline (8 Dec), but it is the line that answers this homework's field week: our own count shows the link reached 0 of 3 owners.

## 4. My person this week

**The field-week person I am responsible for:** Owner-1, owner of a mid-sized company in Tbilisi (log 02, test-plan tester 1). Director-4 moved to me from Tekla in issue #47. **How and when the link reaches them:** not delivered in the field week, because the link was to come with the camera install (F1), which did not happen. In experiment 1 (14 to 20 Dec) the link goes out on a phone call: I call each of them, send his personal link and the test video on WhatsApp during the call, and stay on the line for the first tap (`03-build/experiments/experiment-1.md`).
