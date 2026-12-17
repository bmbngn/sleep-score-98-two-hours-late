#!/usr/bin/env python3
"""Two hours late: a 98/100 sleep score for the hours owed to the boss.

Design notes, first pass. The stock excuses are a dead alarm, traffic,
or a cat on the chest; the judge brief explicitly rewards freshness
over the alarm-did-not-go-off line. This text instead confesses through
the one witness every oversleeper now carries: the sleep tracker that
proudly graded the stolen hours. A 98/100 score for exactly the two
missing hours is ridiculous, instantly relatable, and believable as a
flustered message because it does not hide behind a catastrophe. The
arithmetic is kept honest: two hours owed, arrival promised at 9:40,
repayment by staying till 7, so the apology carries a concrete remedy
a real boss could accept. Word count stays under the 25-word brief and
characters under the 180 gate, with the punchline front-loaded so the
line lands even if only the first half is read.
"""

import sys

ENTRY = (
    "Boss, my sleep tracker scored 98/100 for the exact two hours I owed "
    "you — in by 9:40, staying till 7 to repay them."
)
MAX_CHARS = 180
MAX_WORDS = 24


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 180 UTF-8 characters; the brief is
    stricter, one text under 25 words addressed to the boss. Both are
    enforced here, along with the details that make the excuse work:
    the 98/100 score, the exact two hours owed, and the repayment
    promise (in by 9:40, staying till 7). A revision that loses the
    remedy or the score would fall back to a stock excuse, so it
    raises instead of submitting quietly.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"brief fail: {len(text.split())} words")
    if "\n" in text or not text.startswith("Boss,"):
        raise ValueError("must be one text addressed to the boss")
    for token in ("98/100", "two hours", "9:40", "till 7"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
