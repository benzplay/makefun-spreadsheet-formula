# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) [![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/benzplay/makefun-spreadsheet-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) [![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/benzplay/makefun-spreadsheet-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

One reusable formula, entered in the make.fun bounty
[One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
($2 pool across the top 8 places, entry fee: null, free; opened
2026-12-15T04:17:14Z, deadline 2026-12-16T16:15:00Z).

The formula turns a charges-and-payments ledger (customer in column
A, signed amount in column B) into the month-end chase list: every
customer who still owes money, biggest debt first, rebuilt by itself
whenever a row is added. The inner QUERY totals each customer, the
outer QUERY keeps only positive balances and sorts them, which is
the part Sheets makes you nest because its QUERY has no HAVING.

## Run

Python 3 standard library only, nothing to install:

```sh
python3 -P -s main.py
```

It prints the entry and writes it, inside the 1-1000 character gate,
to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when
that variable is set.

MIT license, see `LICENSE`.
