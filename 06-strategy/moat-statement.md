# Moat statement

Started from `Lab-11/templates/moat-statement.md`.

**The rule:** a claim needs three pieces of evidence from our own repo, written as paths. With fewer than three, the sentence stays and gets "Hypothesis:" in front.

We don't list the detector as a moat. It runs two ready-made public models (`app/README.md`), and in eval run 1 it gave the right verdict per person in 14 of 23 cases (`03-build/evals/results/run-1.md`). Anyone can download the same models tomorrow.

## Claim 1

**People in construction pass us on to the next person to talk to.** Kind: trust.

This is about getting interviews, not about using the product. Nobody has passed the product itself on yet.

| # | Path or dashboard insight | What it shows, with the count |
|---|---|---|
| 1 | `01-discovery/interview-logs/02-Consturction company owner-Tbilisi.md`, Close, and `03-Safety specialist-Tbilisi.md`, header | Owner-1 gave us his safety specialist's number during the interview. That call became log 03, "referred by the owner in Interview 2". 1 introduction that happened |
| 2 | `01-discovery/interview-logs/01-Engineer-Kutaisi.md`, Commitment | The engineer offered an introduction to a safety inspector or site manager he works with. 1 offer, not used yet |
| 3 | `01-discovery/interview-logs/04-Construction Company Director-Kutaisi.md`, Commitment, and `07-Site worker-Kutaisi.md`, Commitment | Director-4 offered to introduce us to a friend in construction, and Worker-2 said we can talk to his supervisor. 2 more offers |

So 4 of our 7 interviewees gave us a next person or offered one, and 1 of those introductions has happened.

Label: claim, but only in this narrow form. It shows people open doors for us. It does not show that they would recommend TEMPO, and only 1 of the 4 doors has been walked through.

## Claim 2

**Hypothesis: we know which site scenes fool a helmet detector, and a newcomer would have to learn it the same way.** Kind: trust.

| # | Path or dashboard insight | What it shows, with the count |
|---|---|---|
| 1 | `03-build/evals/eval-set.md` | 24 cases with counted facts, at least 2 of each kind (honest no, data silent, outside its job, bad input, from our logs) |
| 2 | `03-build/evals/results/run-1.md`, "Failures, in groups" | 6 failure groups we only found by running it, for example a cap, cloth hat, knitted hat or basket read as a helmet in 4 cases (02, 03, 14, 24) |
| 3 | none | Every clip in the set is a public Pexels video. None comes from a real Georgian site, so anyone could collect the same 24 |

Label: hypothesis. What we have is a list anyone could rebuild in a week. It only becomes ours with footage from our owners' own sites.

## Claim 3

**Hypothesis: after a season, a site's alert history makes leaving costly.** Kind: switching cost.

| # | Path or dashboard insight | What it shows, with the count |
|---|---|---|
| 1 | Dashboard "TEMPO gate: helmet alerts", north star, internal filter on | 1 alert resolved by a person outside our team, all time (week of 7 to 13 Dec). There is no history yet |
| 2 | `01-discovery/interview-logs/04-Construction Company Director-Kutaisi.md`, third quote | "filling out the safety log is still done by hand at the last minute right before an inspector arrives". Today the history lives in a paper log written for the inspector |
| 3 | none | The app has no alert history screen and no report. An owner who leaves loses nothing today |

Label: hypothesis. The cost of leaving is real in Director-4's story, but today it protects the paper log, not us.

## Every hypothesis, and how it becomes a claim

| Hypothesis | What we would need to see | Who looks | By when |
|---|---|---|---|
| We know which site scenes fool a helmet detector | At least 10 clips filmed on our owners' own sites in the eval set (with their written yes), and run 2 scoring better on those than on the public clips | GG | Eval run 2, before Lab 13 |
| A site's alert history makes leaving costly | One owner resolving alerts for 4 weeks in a row, an alert history page he opens, and him saying he would show it to the inspector | LK | End of January, after the camera is on Owner-1's site |

## The question a judge will ask

"Why won't a bigger company copy this?" They could copy the app in a week, because it runs on public models. Our only real edge today is claim 1: people in Georgian construction open doors for us one to the next (4 of 7 interviewees gave or offered a next person), and we have to turn those doors into owners who use it before anyone else walks through them.

## LK's attack on claim 1 (22 Dec)

GG asked for this. Three ways claim 1 is weaker than it reads, and what would answer each.

1. **The one door that opened was inside one company.** Owner-1 gave us his own safety specialist (log 03). That is an owner sending us to his own employee, not one owner passing us to another owner. Nobody has yet sent us to a person who could buy TEMPO. *What would answer it:* Director-4's introduction to his friend in construction (log 04) becoming an interview with another owner.
2. **Offers at the end of an interview are cheap.** Saying "you can talk to my supervisor" costs the interviewee nothing; 3 of the 4 doors are offers nobody has used. Counting offers makes the claim look four times bigger than what happened. *What would answer it:* count only introductions that turned into a conversation, with the date, and say "1 of 4" until that number grows.
3. **Some first contacts came through our own networks.** The outreach list in `00-foundation/icp.md` includes LK's father and a company from his network. If the doors open because of who we know, any team with the same family ties gets the same doors, so it is not an edge that belongs to TEMPO. *What would answer it:* an introduction that starts from someone with no tie to any of us, which we can check against the outreach list.

Verdict: keep claim 1 in its narrow form (people open doors for interviews, 1 of 4 used), and don't let the deck say more. It stays the weakest of the three until a second owner reaches us through another owner. Owner: LK, test: walk Director-4's and the engineer's offers, by the end of January.
