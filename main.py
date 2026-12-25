#!/usr/bin/env python3
"""Write the whole-visit entry text for Plain Release Notes.

The visit happened for real: a first page, the Visitor's score and
complaint, a fixed page answering exactly that complaint, and the
second score. This program only writes that visit down, in under
1000 characters, to /output/entry.txt.
"""

import os

ENTRY = """Plain Release Notes, for indie founders who ship weekly and hate writing changelogs. $19 per release, first note free.
First page: "Your commits, in plain English. Plain Release Notes turns a raw commit list into one customer-ready release note, checked line by line against your commits."
The Visitor, 63 out of 100: "Commits in, release note out, I get that. Show me one real note next to its commit list, or I cannot picture the result."
The page now: "Your commits, in plain English. Send a raw commit list, get back one customer-ready release note the same day. $19 per release, first note free. Example. You send: fix: csv export quoting / feat: bulk rename / perf: search index rebuild. You get: 'Exports no longer break on commas, you can rename many files at once, and search answers faster.' Every line is checked against your commits."
The Visitor, 92 out of 100, it stays: "A worked example, the price, and the first note free. Good enough that I would tell my co-founder about it."
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert "63 out of 100" in text and "92 out of 100" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(len(text))


if __name__ == "__main__":
    main()
