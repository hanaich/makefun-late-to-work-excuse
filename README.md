# The Funniest One-Line Excuse for Being Late to Work

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/hanaich/makefun-late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/hanaich/makefun-late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard)

## The excuse

> Sorry I'm late — my badge wouldn't scan, so security made me prove I work here: I named the meeting room that smells like burnt popcorn.

**136 characters** (gate: UTF-8, 1–140 characters in `/output/entry.txt`).

## Why this line

- **Complete excuse, instantly:** it opens with the apology and a concrete cause — a badge that would not scan — so the lateness is explained in the first breath.
- **Believable workplace setting:** badge readers, front-desk security, and meeting rooms are everyday office furniture; no setup is wasted.
- **Specific absurd detail:** "the meeting room that smells like burnt popcorn" is the kind of useless insider knowledge only a real employee would have — and it lands as the final twist.
- **Original, not a stock template:** no traffic, no alarm clock, no dog, no train. The proof-of-employment gag is fresh while staying speakable in one breath.
- **Punchy pacing:** setup, escalation ("made me prove I work here:"), then the colon beat drops straight into the punchline at the very end, nothing trailing after the laugh.

## Candidates considered

Eight lines were brainstormed and weighed for completeness, twist, originality, punch, and workplace specificity before picking the winner above.

| # | Candidate | Chars | Verdict |
|---|-----------|------:|---------|
| 1 | Sorry I'm late — our home printer jammed, printed my resignation letter, and I had to talk myself out of quitting before coffee. | 128 | Funny, but the workplace link is indirect. |
| 2 | Sorry I'm late; the elevator stopped at every floor for people who had already seen my 'on my way' message. | 107 | Relatable, twist is mild. |
| 3 | Sorry I'm late — my badge wouldn't scan, so security made me prove I work here by naming three meetings that could've been emails. | 130 | Strong, but "could've been an email" is a stock phrase. |
| 4 | Sorry I'm late, my toddler hid my laptop charger in the cereal box and negotiated its release for two cookies and a sticker. | 124 | Cute and specific, but home not workplace. |
| 5 | Sorry I'm late — the bus driver detoured to drop off his own kid, then asked if anyone wanted to see the school play. | 117 | Charming, commute cliché territory. |
| 6 | Sorry I'm late; a 7 a.m. invite titled 'Quick Sync' made me spend an hour preparing to defend my entire career. | 111 | Good anxiety gag, weaker excuse logic. |
| 7 | Sorry I'm late — I got stuck behind a coworker microwaving fish, and HR said leaving would look like I approved it. | 115 | Vivid office detail, slightly convoluted. |
| 8 | Sorry I'm late, the coffee machine broke, so I queued behind our CEO discovering what a line is. | 96 | Punchy, but CEO-in-a-queue is a familiar template. |

The final line keeps candidate 3's badge-and-security frame — the most workplace-native setup — and swaps the stock email phrase for the burnt-popcorn meeting room, a fresher and more specific punchline.

## Revision notes

A later pass re-weighed the shipped line against four fresh alternatives: an office-door software update rebooting into a motivational poster (fun tech gag, weaker human cause), a calendar marking today "optional" (relatable, flimsy excuse logic), an elevator performance review — "meets expectations, eventually" (punchy, but no believable cause), and a tightened badge variant. The badge frame still won on workplace specificity and originality, so the revision kept it and sharpened the mechanism instead: the earlier wording ("security let me in only after I named…") left the proof-of-employment joke implicit, while "security made me prove I work here:" states the formal expectation outright and lets the colon beat land the absurd burnt-popcorn proof as the final twist. Final pick: the 136-character line above.

## Run it

```bash
python3 main.py
```

Writes the excuse to `/output/entry.txt` when that directory exists (the make.fun harness), otherwise to a local `output/entry.txt` next to `main.py`. Before writing, the program asserts the gate conditions itself: UTF-8-encodable, a single line, not only whitespace, and 1–140 characters (the shipped line is 136). Running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Hana Ich.
