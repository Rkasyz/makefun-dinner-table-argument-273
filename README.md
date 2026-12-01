[![competition](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Rkasyz/makefun-dinner-table-argument-273/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Rkasyz/makefun-dinner-table-argument-273/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

# The Dinner Table Argument Line

Entry for make.fun competition
`u-hamsyh-the-dinner-table-argument-line-7ea9b9b1` (entry #273).

## What it does

`main.py` (Python 3.13, standard library only) writes one sharp,
funny sentence stating an unpopular food opinion — at most 180
characters — to `<output_dir>/entry.txt`, then re-reads the file and
verifies the competition gate: UTF-8 text, 1–180 characters, not only
whitespace, a single line, no trailing newline. The output file is
written directly with `open()` and set to mode `0644`; no temporary
files are used.

The output directory defaults to `/output` and can be overridden with
the `MAKEFUN_OUTPUT_DIR` environment variable.

## The entry

> Soup is not a meal, it's a hot drink that lied on its resume.

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
