# Launch video worksheet

Started from `Lab-11/templates/launch-video.md`. 45 seconds, vertical, and it has to make sense with the sound off. The finished video is due in Week 15; this is the plan.

## 1. Who it is for

| | |
|---|---|
| The fifty people who must see it | Owners and directors of mid-sized construction companies in Tbilisi and Kutaisi, like Shota in `00-foundation/icp.md`: several sites at once, a safety specialist who comes every 4 to 5 days. They scroll Facebook, and they are in the Georgian construction Facebook groups where we found New-1 (`02-design/user-testing/test-plan.md`, session 3). GG adds the names of those groups here before we post. |
| What they should do after watching | Message us for their own link. One action, because every owner gets a personal link and we stay on the phone for the first tap (`03-build/experiments/experiment-1.md`). |
| Where you will post it | Those Facebook groups, from GG's own account, because that is where New-1 was reached. Then Luka and Tekla send it on WhatsApp to the owners we already know (logs 02 and 04). |

## 2. The real use it is based on

Our only real use so far is 13 Dec. A person outside our team, on a personal link, got an alert at 18:07 Tbilisi time, opened it 45 seconds later and resolved it at 18:08 (`03-build/reliability/slo-sheet.md`, and the dashboard north star: 1 resolved alert, week of 7 to 13 Dec).

We have not yet written down who that was. GG asks TT and adds the code name here. Until then we treat the owner's moment in the video as **not yet real**: no owner has been recorded resolving an alert on his own site.

The problem behind it is real and in our logs. The helmets are there and nobody wears them: "We have helmets lying around, but we only put them on when we actually feel like it or if someone is watching" (log 07, translated from notes). And the owner can't see it: "As the founder, I have no idea whether workers on-site are actually wearing helmets and harnesses today, until the Labor Inspection arrives" (log 04).

## 3. Five hooks, then one

1. A white hard hat hanging on a nail. Behind it, out of focus, someone works with a bare head.
2. A worker at the gate waves, and the whole crew grabs helmets at once (log 07).
3. An owner in his car phones his engineer: "Are they wearing helmets today?" (log 04, the phone calls before audits).
4. A pile of clean helmets in the corner of a site cabin, dust on top.
5. A safety specialist's checklist pinned to a board, with nothing ticked since his last visit (logs 02 and 03).

Chosen hook, and why this one: number 1. It is the problem in one picture with no words: the helmet is on site, but not on the head. That is what logs 01, 02 and 07 all told us. It is also the easiest to film safely: one helmet, one nail, one wall. Hook 2 is the better story, but it needs a crew and a site, and we would be acting out log 07 with people pretending to be workers.

## 4. The script, in five beats

| Seconds | Beat | What we see | Words on screen (captions) | Sound |
|---|---|---|---|---|
| 0 to 3 | Hook | A white hard hat on a nail, sharp. Behind it, blurred, a man working with a bare head. | "The helmet is on site." | Site noise: a grinder far away, a hammer. No music. |
| 3 to 12 | The person, and what it costs | An owner's hands holding a phone in a car, then the phone ringing out with no answer. A wall calendar with one day circled. | "The owner can't be on every site." / "The safety specialist isn't there most days." / "The inspector comes when he wants." | The ringing phone. Music comes in, low. |
| 12 to 30 | The moment | A phone screen: the TEMPO page with a video playing. A red box appears around a worker without a helmet. The "No helmet" card slides up. A thumb taps Open, then Resolved. | "A camera sees a bare head." / "His phone shows it at once." / "He calls the foreman. Done." | One soft tick when the card appears. |
| 30 to 40 | The result | Back to the nail. A hand takes the helmet off the nail. The nail is empty. | "Before the inspector sees it." | Music lifts a little. |
| 40 to 45 | Name | "TEMPO" on a plain background, then "Message us for your link". | "TEMPO. A helmet alarm for your sites." | Music ends on the name. |

The captions are written in English here; the video uses the same lines in Georgian. No number appears anywhere. The fines from logs 02 and 04 are not on our dashboard, so the cost is shown as the ringing phone and the circled day.

Actual length: not timed yet. The shot list below adds up to 45 seconds. GG reads the captions aloud with a timer before Lab 12 and writes the real length here, then cuts whatever runs over 45.

## 5. Shot list

| Shot | Beat | What is in the frame | Where | Who appears | Source | Seconds |
|---|---|---|---|---|---|---|
| 1 | Hook | Hard hat on a nail, a figure working behind it, out of focus | A garage or yard wall, on flat, safe ground. No site, no height, no lifting | A teammate, back only, out of focus: a re-enactment | Phone | 3 |
| 2 | Person | Hands holding a phone in a parked car, the call ringing out | A parked car | A teammate, hands only: a re-enactment | Phone | 5 |
| 3 | Person | A wall calendar with one day circled | Any wall | Nobody | Phone | 4 |
| 4 | Moment | TEMPO on a phone: video plays, red box, "No helmet" card, Open, Resolved | The live app with `?owner=o_test&site=site_test`, so it stays out of our counts | Nobody. The worker in the clip is from Pexels 39665107 and is never called a customer | Screen recording | 18 |
| 5 | Result | A hand takes the helmet off the nail | The same wall as shot 1 | A teammate, hand only: a re-enactment | Phone | 10 |
| 6 | Name | Name and "Message us for your link" | None | Nobody | Made in the editor | 5 |

No AI-generated shot. We can film all of it.

## 6. Shooting schedule

| Day | Shots | Location | Who films | Who appears | What to bring | If it fails |
|---|---|---|---|---|---|---|
| Sat 26 Dec | 1, 3, 5 | A garage or yard wall in Tbilisi | GG | LK or TT, back and hands only | A white hard hat, a nail and a hammer, a wall calendar, a marker | Bad light or rain: film the same shots indoors against a plain wall on Sun 27 Dec |
| Sat 26 Dec | 2 | A parked car | GG | LK or TT, hands only | A second phone to make the call ring | Film it at home on a sofa, hands only |
| Sun 27 Dec | 4 | GG's phone | GG | Nobody | The video saved on the phone; resolve any open `site_test` alert first; open the page once before, since the first load downloads about 40 MB | Record again; it takes two minutes |

## 7. Tools and cost

| Job | Tool | Free tier we are using, checked on 20 Dec | Cost |
|---|---|---|---|
| Filming | GG's phone camera, vertical | Free | 0 |
| Screen recording | The phone's built-in screen recorder | Free | 0 |
| Generated shot, if any | None | Not needed | 0 |
| Editing and captions | DaVinci Resolve, free version, on a laptop; captions typed by hand in Georgian | The free version exports without a watermark as long as we don't use Studio-only effects, up to 4K | 0 |
| Music | One track from Pixabay Music, under the Pixabay licence | Free for commercial use and social media, no credit needed | 0 |

Total for the video: 0 GEL.

## 8. Consent and honesty

- [ ] Every real person who appears has agreed in writing. Where the message is kept (not in the repo): the team chat. Only teammates appear, hands and backs, and they agree in the chat before 26 Dec.
- [ ] Anything acted out is a re-enactment, and is never presented as a customer. Shots 1, 2 and 5 are teammates. No caption says they are an owner or a worker of a real company.
- [x] Every number shown is on our dashboard. The script shows no numbers.
- [ ] No names, phone numbers or addresses are visible in any frame. Checked on the rough cut: the phone in shot 2 must not show a contact name.
- [x] AI use is logged in `docs/ai-usage-log.md`, in the same PR as this file.

## 9. Test before you post

| Tester (code name) | Day | What they said it does | What we changed |
|---|---|---|---|
| Stranger-1, a friend of GG who has never heard of TEMPO | Not tested yet | Not tested yet: there is no rough cut | |
| Stranger-2, a relative of LK who has never heard of TEMPO | Not tested yet | Not tested yet: there is no rough cut | |

The question, sound off: "What does it do?"

## 10. Owners and dates

| Step | Owner | Done by |
|---|---|---|
| Script and shot list final | GG | Lab 12 |
| Filming finished | GG | Sun 27 Dec |
| Rough cut, tested on two strangers | GG | Week 13 |
| Final cut, captions, link in README | GG | Week 15, with the final project |
