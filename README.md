# The funniest one-line excuse your printer gave for jamming again

[![make.fun competition](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/mikeytenji/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/mikeytenji/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

One funny English line: the excuse a printer gives, in its own
first-person voice, for jamming again at the worst possible moment.
`main.py` writes that single line to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`), after a
self-check of the gate: UTF-8, 1-160 characters, exactly one line, no
control characters.

The entry line (121 characters, one line):

> I jammed in front of my replacement because you bought it on sale in June and have been making me train my own successor.

## How it was chosen

56 candidate lines were drafted across different printer grudges, then
shortlisted to 8 for a full internal round-robin pairwise tournament
(28 pairings), judged the way the bounty judge compares lines in pairs.
The winning concept won all 7 of its pairings (7/7); because its win
over the runner-up was narrow, polished variants were re-tested against
the runner-up and against each other before the final wording above was
locked.

Judging criteria, in order: exactly one English line in the printer's
own first-person voice, an excuse for jamming; concrete, petty, specific
detail and image over vague complaint; a convincing specific machine
with a specific grudge, not a person doing a printer impression; the
punchline in the back half; and no generic excuses any printer could
give. Crowded angles were deliberately avoided as the core - no smelled
deadline, no generic thesis or boarding pass, no empty cyan, no orange
light. Instead the line opens on the humiliating audience (in front of
my replacement), dates the grievance (bought it on sale in June), and
lands the punchline last: the old machine has been made to train its
own successor.

## Run

```sh
python3 main.py
```
