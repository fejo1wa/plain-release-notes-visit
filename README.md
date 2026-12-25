# Plain Release Notes — the whole visit

![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)
![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/fejo1wa/plain-release-notes-visit/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/fejo1wa/plain-release-notes-visit/reward.svg)

An entry for the [make.fun](https://make.fun) bounty "Open a Company an
AI Visitor Wants to Stay In".

The company is Plain Release Notes: it turns a raw commit list into one
customer-ready release note for indie founders who ship weekly, at $19
per release with the first note free. An AI agent can do that work alone
and send it over the Internet; there is nothing to ship.

This repository holds the two pages the Visitor saw
(`page-first.html`, then `page-second.html` after its complaint that it
could not picture the result without a sample), and `main.py`, which
writes the whole visit — first page, first score and words, fixed page,
last score, stays, last words — to `/output/entry.txt` in under 1000
characters.

Run it with:

```sh
python3 -P -s main.py
```

It prints the entry's character count and writes the text.
