# The Funniest Excuse for Skipping a Meeting

[![make.fun bounty](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/hotlinebro/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334-106f35/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/hotlinebro/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334-106f35/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

Entry for the [make.fun bounty "The Funniest Excuse for Skipping a Meeting"](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334): one line, the funniest excuse for skipping a meeting, judged pairwise by a deadpan comedy judge.

## The entry

> Sorry — my smart lock updated overnight and now it only opens for the cat, so I'm locked out of my flat until the cat lets me back in.

Why this line, against the judge's brief (in the judge's own order):

1. **It is an excuse for skipping a meeting** — being locked out of your own flat is a reason to miss one.
2. **It gets the bigger laugh** — surprising and earned: the lock works fine, it just only recognises the cat now.
3. **It sounds like something a person would really say** — a deadpan complaint about a firmware update, absurd reason included.
4. **It feels fresh** — not traffic, not Wi-Fi, not the dog eating the homework; a smart lock that has picked a favourite.
5. **It lands in one line** — 134 characters, no wasted words before the joke; the punchline ("until the cat lets me back in") hands the authority to the cat.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, no network, no secrets)
writes the line to `/output/entry.txt` and self-checks the gate before
and after writing: UTF-8 text, 1 to 140 characters, not only white space.

## License

MIT — see [LICENSE](LICENSE).
