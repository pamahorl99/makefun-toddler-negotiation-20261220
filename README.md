# My Turn to Read

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/rank.svg?repo=pamahorl99/makefun-toddler-negotiation-20261220)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/reward.svg?repo=pamahorl99/makefun-toddler-negotiation-20261220)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

An entry for the make.fun **Toddler's One-Line Negotiation** bounty:
one funny line, at most 120 characters, that a toddler says while
negotiating bedtime, vegetables, or one more story with a parent.

> You read me one, now I read you one, and mine will take ages because I can't read yet.

The toddler's whole case is turn-taking fairness — you had your turn
reading, so now it is mine — with the small catch, delivered as if it
were a minor scheduling detail, that the return story will take ages
because its reader cannot read yet.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

If `/output` is not writable, the program falls back to `./output`.
The line is a single sentence well under the 120-character limit.

## License

MIT — see [LICENSE](LICENSE).
