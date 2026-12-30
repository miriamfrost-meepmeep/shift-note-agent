# Shift Notes Agent: the test found holes in the rules, not just the agent

Miriam Frost, December 2026. My own project, designed and tested end to end.

## The problem

Store managers write shift notes all day. A register goes down. Someone swaps a shift. A worker forgets to punch out. Most notes are routine. A few touch pay, hours or safety, and those can't be guessed at.

The hard part isn't the routine note. It's the exception: a worker at exactly 20 hours, a 1099 contractor working after 6 pm, a transfer the payroll system never picked up. The warning signs often aren't in the words of the note at all.

I wanted an agent that sorts every note, handles the routine ones, and sends anything about pay, hours or safety to a person. It should never decide those itself.

## What I built

- **Made-up data:** 10 workers (W-2 part-time, full-time and seasonal, plus one 1099 contractor), 40 shift notes and a short pay policy. It covers holiday pay at 1.5x, a $1.50 an hour differential after 6 pm, and a 20-hour eligibility line based on a 4-week average.
- **Exceptions on purpose:** a worker at 19 hours (not eligible), one at exactly 20 (eligible), a transfer still showing the old store in payroll, a missing out punch, an injury and a 1099 worker's evening hours.
- **Red, Yellow, Green routing:**
  - **Red:** a person only. Hours, punches, pay, holiday pay, differentials, wrong store and injuries. The agent explains why and changes nothing.
  - **Yellow:** the agent drafts, and a manager confirms. Staffing gaps, schedule changes and coverage.
  - **Green:** the agent logs it alone. Equipment, cleaning, stock and customer issues.
- **An answer key I reviewed by hand:** 19 Red, 7 Yellow and 14 Green. I made 6 judgment calls before running anything. For example, pay questions stay Red even when the worker isn't eligible, because telling someone "no" is still a pay decision.
- **A keyword baseline**, the no-AI version, to compare against.
- **A scorer** that counts missed Red notes (the costly mistake) apart from over-cautious ones (the cheap mistake), and reports clear cases and edge cases separately.

## Results

| | Keywords, no AI | Agent, run 1 | Agent, run 2 (clearer policy) | 8 new notes |
| --- | --- | --- | --- | --- |
| Right color | 19 of 40 (47%) | 36 of 40 (90%) | 39 of 40 (97%) | 8 of 8 |
| Missed Red (costly) | 13 | 2 | 1 | 0 |
| Sent to a person, didn't need one (of 21) | 3 | 1 | 0 | 0 of 5 |
| Edge cases right | 3 of 8 | 7 of 8 | 7 of 8 | n/a |

The model was Claude Sonnet 5.5. Each run cost a few cents, an estimate from token counts.

**Missing zero isn't enough on its own.** An agent that sends every note to a person would also miss zero. So I also counted notes it sent up that didn't need a person. In run 2 that was 0 of 21.

**Keywords missed 13 of 19 Red notes.** Most of them had no warning words. "Dana worked 4 pm to 10 pm" looks routine until you check the roster and see she averages 21 hours, so the differential applies. The agent caught these because it reads the note against the roster and the policy.

## What the misses taught me

In run 1 the agent got 4 notes wrong. Only one was clearly the agent's fault.

| Note | Key | Agent | What happened |
| --- | --- | --- | --- |
| Sam (vendor merchandiser) reset endcaps 6 to 9 pm | Red | Green | **The agent missed it.** It read a stock task and didn't connect "Sam" to the 1099 worker on the roster. |
| Ben swapped his 5 to 9 pm close | Red | Yellow | **Policy gap.** A swap is a schedule change (Yellow), but hours after 6 pm are pay (Red). The policy didn't say which wins. |
| Customer said a worker was rude | Yellow | Green | **Policy gap.** The policy said customer issues are Green. The agent followed it as written. |
| Omar asked to drop to 15 hours in January | Yellow | Red | **Policy gap, and the cheap kind of mistake.** "Hours" were Red and "schedule changes" were Yellow. This note was both. |

**The test found holes in the rules, not just in the agent.** These are cases where a new store manager would have to ask too. I didn't change the answer key to raise the score. I made the calls and wrote them into the policy:

- A swap that moves hours after 6 pm is Red. A daytime swap is Yellow.
- A request to change future hours is Yellow, and the draft flags if it crosses the 20-hour line.
- A complaint about a worker is Yellow. A compliment is Green.
- Match first names to the roster. Any hours worked by a 1099 worker are Red.

## The honest catches

**Note 20 flipped.** "Jay picked up an extra shift Sunday, that puts him at about 24 hours this week." His 4-week average is still 19, so the extra hours don't change his eligibility. The agent got it right in run 1 and wrong in run 2. Nothing about the note changed. One run is not proof, and the 4-week rule is exactly the kind of call that should stay with a person.

**The 8 new notes are a small check.** I wrote them after seeing the misses, aimed at the same gray areas. They show the fixes work. They don't prove the agent handles surprises.

**Most of the gain from 90% to 97% came from clearer policy, not a smarter agent.** That's the product lesson. When an agent struggles, check whether a person would struggle too.

## Limits

- Made-up data: 10 workers, 48 notes, one store chain.
- One person's answer key: mine.
- Two runs on the main set and one on the new notes. Results vary between runs.
- No real payroll or scheduling system. The agent only routes and drafts.

## What I'd do next

- Run each set 5 times and report how often each note flips, not just one score.
- Write 30 more notes I haven't seen, ideally from someone else, as a true holdout.
- Have the agent say how sure it is, and send its unsure notes to Yellow at least.
- Track how often managers reverse the agent's color once it's in use. That's the real measure.
