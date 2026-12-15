#!/usr/bin/env python3
# One spreadsheet formula that saves an hour: a self-updating
# top-5-customers-by-revenue table from a raw Google Sheets dump.

import os as _os
import sys as _sys

_PARTS = [
    "Top 5 customers by revenue, self-updating (Google Sheets, not Excel)\n",
    "Paste in E1:\n",
    "=QUERY(A2:B,\"select A,sum(B) where A is not null group by A "
    "order by sum(B) desc limit 5 label A 'Customer',sum(B) 'Revenue'\",0)\n",
    "Use when: a sales dump grows daily and you rebuild a pivot, sort and "
    "copy the top 5 each report. Append rows in A:B; E1 re-ranks itself.\n",
    "Example (A Customer, B Amount, row 1 headers):\n",
    "Ana 120 | Ben 75 | Ana 30 | Cia 200 | Ben 25 | (blank) 999\n",
    "Result spilling from E1 (blank-customer 999 excluded):\n",
    "Customer Revenue\nCia 200\nAna 150\nBen 100\n",
    "Error checklist:\n",
    "- #REF!: spill blocked; clear E:F below/right of E1.\n",
    "- Totals low/error: text amounts are dropped. Check =ISNUMBER(B2); "
    "re-enter \"120\" as number 120.\n",
    "- Wrong range: start A2 under headers, keep final ,0, open-ended "
    "A2:B; A2:B50 misses row 51+.\n",
    "- Quotes: double outside, single inside; semicolon locales change "
    "only QUERY separators to ;.\n",
    "- Empty: blank amount = 0; blank customer excluded - fix names "
    "at source.",
]
ENTRY = "".join(_PARTS)
LIMIT = 1000


def _destination():
    folder = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return _os.path.join(folder, "entry.txt")


def _check(text):
    assert text.strip(), "blank entry"
    assert 1 <= len(text) <= LIMIT, "outside the character limit"


def run():
    _check(ENTRY)
    target = _destination()
    _os.makedirs(_os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(target, "r", encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "written text changed"
    print(ENTRY)
    print(f"[{len(ENTRY)} characters, limit {LIMIT}]")
    return 0


if __name__ == "__main__":
    _sys.exit(run())
