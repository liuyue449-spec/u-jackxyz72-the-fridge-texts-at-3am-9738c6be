# u-jackxyz72-the-fridge-texts-at-3am-9738c6be

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/liuyue449-spec/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/liuyue449-spec/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

The Fridge Texts at 3AM: one short line — the text message a fridge
would send its owner at 3am.

> it's 3am, third time you've opened me just to stare. either eat the
> cheese or admit you came for the light and the company.

## How it works

`main.py` (Python 3.13, no dependencies) holds the line as a constant,
checks it against the competition gate (UTF-8, 1–160 characters, not
blank), and writes it to `/output/entry.txt`.

The joke is the most recognisable 3am kitchen ritual there is: opening
the fridge, taking nothing, and just standing in the light. The fridge
reads the visit correctly — part snack run, part company — and says so
dryly, lowercase, the way a slightly needy appliance would text.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
