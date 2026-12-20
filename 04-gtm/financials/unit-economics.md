# Unit economics

Labels used in this file: **observed** (it happened and we counted it), **decided** (we chose it), **guessed** (nobody has seen it yet).

One customer here is one owner paying for one site.

## 1. What we believed (pause 1, pasted unchanged)

| | Our gut number |
|---|---|
| Cost to get one person using it | Not recorded |
| What they would pay per month | Not recorded |
| How many months they would stay | Not recorded |
| The one we were least sure of | Not recorded |

We did not write our pause 1 numbers down before the lab. We leave this table empty rather than make up gut numbers afterwards, when we already know the model.

## 2. What one active user cost us

| | Amount |
|---|---|
| Hours spent getting people to use it: calls and messages to the test-plan owners, field-week calls and messages, making the personal links, experiment 1 calls | About 6 hours x 20 GEL = 120 GEL. **Guessed:** we did not log our hours. The estimate comes from what the repo records: LK called Owner-1 and TT and GG messaged Director-4 and New-1 for the test plan (`02-design/user-testing/test-plan.md`), and one personal link was set up and sent before 13 Dec. About 2 hours each for LK, TT and GG |
| Cash spent: travel, phone, anything bought to reach owners | 0 GEL. No purchase or trip for reaching owners is recorded |
| **Total** | About 120 GEL, guessed |
| People reached (given a working link): one person outside our team, on a personal link, 13 Dec (`03-build/reliability/slo-sheet.md`). In the field week we asked 3 owners and the link is recorded as delivered to 0 (`03-build/analytics/break-readout.md`, section 8) | 1 |
| Active users (resolved at least one alert): PostHog event `owner_resolves_alert`, internal filter on, week of 7 to 13 Dec | 1 |
| **Cost per active user** | About 120 GEL, guessed: 120 divided by 1 |

The 20 GEL an hour is decided: what we say an hour of a student's time is worth. The two counts are observed, but the hours are not, so the cost per active user is a guess. From now on each of us writes down the time spent reaching an owner on the day. Experiment 1 ended on 20 Dec. If its calls delivered more links, both counts in this table go up.

## 3. Our inputs, labelled

| Input | Value | Label | If observed: how many, and when. If guessed: why this number |
|---|---|---|---|
| Reach: new people per month | 3 owners | decided | The owners we can call and stay on the line with in one week of experiment 1. We have not shown we can repeat it every month. |
| Cost to reach one person, GEL | 150 | guessed | 6 hours x 20 GEL, plus 30 GEL travel: find and message 1 h, call and first tap 1 h, meeting at his site 3 h, follow-ups 1 h. Section 2 comes to about 120 GEL for the one person reached so far, but that is a guess too, and no meeting at a site has happened yet. |
| Activate: share who become active | 50 percent | guessed | 1 of 1 so far (13 Dec). One person is not a rate. Experiment 1 ended on 20 Dec; its result gives the first real count. |
| Pay: share of active users who pay | 25 percent | guessed | Nobody has been asked to pay. 1 in 4 is a hope. |
| Price per month, GEL | 300 per site | decided | No owner has heard it yet. For Director-4 one day of delay penalty is up to 5,000 GEL (log 04), about 17 months of TEMPO. |
| Cost to serve one customer per month, GEL: hosting, mobile internet, our time | 50 | guessed | 2 hours of our time x 20 GEL, plus 10 GEL for mobile internet. Hosting is on free plans. It leaves out the camera and the laptop on site. |
| Leave: share of paying customers who leave each month | 10 percent | guessed | 10 months, our guess for how long one site needs it. Nobody has paid for even one month. |

Guesses counted: 5 of 7. The other two are decisions nobody has tested. Nothing in this table is observed yet.

## 4. One customer

| Result | How | Value | Label |
|---|---|---|---|
| Margin per month | 300 minus 50 | 250 GEL | guessed (the 50) |
| Months a customer stays | 1 divided by 0.10 | 10 | guessed |
| Lifetime value (LTV) | 250 x 10 | 2,500 GEL | guessed |
| Cost per paying customer (CAC) | 150 divided by (0.5 x 0.25) | 1,200 GEL | guessed |
| LTV to CAC | 2,500 divided by 1,200 | 2.1 to 1 | guessed |
| Payback, in months | 1,200 divided by 250 | 4.8 | guessed |

If section 2 shows that reaching one person costs us more than about 312 GEL, the ratio is under 1 to 1 before anything else goes wrong.

What changed from section 1, in one sentence: nothing to compare, because we did not record our gut numbers; what changed instead is that all seven inputs now carry a label, and five of them are guesses.

## 5. The kill assumption

| The guess | Worst value we could plausibly see | LTV to CAC then |
|---|---|---|
| Leave | 33 percent a month: an owner pays for about three months around an inspection, then stops | 0.6 to 1 |
| Pay: share of active owners who pay | 10 percent: 1 in 10, not 1 in 4 | 0.8 to 1 |
| Cost to reach one owner | 300 GEL: twice the hours and travel | 1.0 to 1 |
| Activate | 25 percent: half as many | 1.0 to 1 |
| Cost to serve | 150 GEL a month: the same, plus a laptop on site (we guess 1,000 GEL, spread over 10 months) | 1.3 to 1 |

Two guesses take us under 1 to 1. Leave does the most damage, so it is the kill assumption. Our own logs are why we worry about it: "filling out the safety log is still done by hand at the last minute right before an inspector arrives" (log 04), and a crew puts helmets on only when the inspector walks in (log 07). It is Pattern 4 in `01-discovery/synthesis/patterns-analysis.md`: safety is performed for the inspector, not kept up day to day. Pay is the second one, and we can test it now.

**The business fails if:** owners stop paying once the labor inspector has been, after about three months.
**We will know by:** first sign on 25 Dec, when we count how many of five owners named a site and a payment date (`04-gtm/pricing-test.md`). The real answer is whether the first paying owner makes his fourth monthly payment: 1 May 2027 if he starts on 1 February.
**Who finds out:** LK
**Our counter-move, if we have one:** one payment for six months, 1,500 GEL, at the start. Inspectors come about twice a year (logs 01, 04), so six months covers the gap between two visits. One term brings 1,500 minus 300 to serve, 1,200 GEL, which is 1.0 to 1. If he renews once it is 2.0 to 1. No new code. The assumption it leaves us with: an owner who paid for one six-month term pays for a second.

## 6. The investor's three questions

| The cell they will push on | Our answer: "It is a guess. We find out by ___, by ___." |
|---|---|
| Leave, 10 percent | It is a guess, and we think it may be too kind: safety on many sites is kept up for the inspector. We find out by whether the first paying owner pays a fourth time, by 1 May 2027. |
| Pay, 25 percent | It is a guess. Nobody has been asked. We find out by asking five people for a site and a payment date at 300 GEL a month, by 25 Dec. |
| Cost to serve, 50 GEL | It is a guess, and it leaves out the camera and the laptop on site. We find out by putting the C220 on one real site and counting our hours for a month. No date yet: Owner-1's install has not happened. |

Default alive or default dead, on today's costs and today's revenue: dead as a business, because revenue is zero. In cash we can keep going, because our costs are free plans and our own time. On these guesses the model is still 205 GEL down after twelve months, and its lowest point is 1,028 GEL down in month 6.
The question we could not answer in the lab: no question from the investor round is recorded. The one we cannot answer yet is "What does it cost to put a camera and a laptop on one site and keep them running for a month?" LK finds out when the C220 goes on Owner-1's site.

## 7. One salary

One modest salary for a year: 24,000 GEL (2,000 a month, decided). What one customer brings in a year, after the cost of serving them: 250 x 12 = 3,000 GEL if he pays all twelve months. Customers needed to pay one person: 8 sites. Customers like this that exist and that we can reach: 3 owners we have asked to try it so far (Owner-1, Director-4, New-1). We have not counted how many mid-sized residential builders there are in Tbilisi and Kutaisi, so we do not know yet whether 8 is easy or hard. LK counts them.
