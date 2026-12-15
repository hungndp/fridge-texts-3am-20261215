# The Fridge Texts at 3AM — the birthday cake evidence

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/hungndp/fridge-texts-3am-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/hungndp/fridge-texts-3am-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

A tiny program that writes the text message a fridge would send its owner
at 3am, after witnessing a 2:58am cake crime:

> your dad ate your birthday cake slice at 2:58, smoothed the icing flat with a spoon, and left me keeping the evidence cold.

## Run

```bash
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt)

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is a single UTF-8 line of 1–160 characters, validated before
writing. No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
