#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour entry.

The chase list: every customer who still owes money, biggest debt
first, from a plain charges-and-payments ledger, in one cell.
"""

import os

TEXT = """Who still owes you, biggest first, in one cell (Google Sheets).
Ledger: A = customer, B = amount (charge +, payment -), from row 2.
Paste anywhere empty:
=QUERY(QUERY(A2:B,"select A,sum(B) where A<>'' group by A label A 'Customer',sum(B) 'Still owed'",0),"select * where Col2>0 order by Col2 desc",1)
Example input: Ana 120 / Ben 80 / Ana -120 / Cia 45 / Ben -30
It returns:
Customer | Still owed
Ben      | 50
Cia      | 45
Ana vanishes: 120-120=0, nothing to chase.
Use it when month-end means an hour of sorting a ledger by hand to
find who to email; add a row and the chase list rebuilds itself.
Traps: payments must be negative or debts double instead of cancel;
amounts pasted as text are skipped by sum, so reformat them as
numbers; "Ana " and "Ana" count as two customers, trim names first;
keep the header in row 1, the range starts at row 2 on purpose;
leave empty cells below and right of the formula or Sheets refuses
to spill with #REF!."""

MAX_CHARS = 1000


def validate(candidate):
    if candidate.strip() != candidate:
        raise SystemExit("trim the entry before sending it")
    if "\t" in candidate:
        raise SystemExit("no tabs, spaces only")
    if any(ord(char) < 32 and char != "\n" for char in candidate):
        raise SystemExit("no control characters in the entry")
    if not candidate.isascii():
        raise SystemExit("plain ASCII only")
    if "=QUERY(QUERY(A2:B" not in candidate:
        raise SystemExit("the formula itself must be in the text")
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise SystemExit("the gate is 1 to 1000 characters")
    return candidate


def run():
    text = validate(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(text + "\n")
    print(text)
    print("length:", len(text), "characters, chase list ready")


if __name__ == "__main__":
    run()
