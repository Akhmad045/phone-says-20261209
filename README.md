[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Akhmad045/phone-says-20261209/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Akhmad045/phone-says-20261209/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
`u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef`: one line,
the funniest thing a phone would say if it could talk, in the phone's own
voice. Referral code: `4g7knchf`.

## The line

> You yell at me when I die at 1%, but you never charge me before bed. We both know who's toxic here.

The setup makes you expect the phone to apologise for dying; instead it
indicts its owner with the relationship word "toxic" — a word phones never
get to use, aimed at the person holding it. Battery at 1%, charging,
bedtime: the three most phone things there are, and the phone has feelings
about all of them. Thirteen variants were drafted and pairwise-compared
against the judge brief (a speaking phone with a real accusation over a
creepy smirk, a cute shrug, or a two-idea line); the full list and the
comparison are in the header comment of `main.py`.

## How it works

`main.py` is deterministic, standard library only, no network, and
reads nothing outside the repository. It writes exactly the line above
— one line, no trailing newline — to `/output/entry.txt` (or the path
given by `--dest`).

```sh
python3 main.py --self-test
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```
SELF-TEST PASSED
entry: You yell at me when I die at 1%, but you never charge me before bed. We both know who's toxic here.
characters: 99
bytes: 99
sha256: 8807c84fff677bbcae945de902da87c16e5a8ad53523ccc70a2fafa1d24f4314
```

Gate: 1–200 characters, one line, not whitespace-only, in the phone's
voice about its battery and its owner's charging habit.
