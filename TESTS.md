# Tests — one-word-boss

Run with vanilla `python3` (stdlib only, no third-party packages).
All tests were run on 2026-11-28 and **all passed**.

## How to run

```sh
python3 main.py            # writes /output/entry.txt, exit 0
python3 -c "from main import validate; validate('Replyaller')"
```

## Test results

| # | Test | Result |
| --- | --- | --- |
| 1 | `python3 main.py` exit code | PASS — exit 0 |
| 2 | Run main.py twice, outputs byte-identical (`cmp`) | PASS — deterministic |
| 3 | `/output/entry.txt` content is exactly `Replyaller` (bytes `b'Replyaller'`) | PASS — no trailing newline |
| 4 | Word length 10 chars, within gate 1–30 | PASS |
| 5 | `validate('')` — empty | PASS — ValueError |
| 6 | `validate('   ')` — only whitespace | PASS — ValueError |
| 7 | `validate('two words')` — two words | PASS — ValueError |
| 8 | `validate('hello world')` — word with space | PASS — ValueError |
| 9 | `validate('x' * 31)` — 31-char string | PASS — ValueError |
| 10 | `validate('!!!')` — punctuation-only | PASS — ValueError |
| 11 | `validate('12345')` — digits-only | PASS — ValueError |
| 12 | `validate('---')` — symbols-only | PASS — ValueError |
| 13 | `validate('a\tb')` — tab inside | PASS — ValueError |
| 14 | `validate('word\n')` — trailing newline | PASS — ValueError |
| 15 | `validate(' word')` — leading space | PASS — ValueError |
| 16 | `validate('Replyaller')` — winning word accepted | PASS |
| 17 | `validate('a')` — 1 char accepted | PASS |
| 18 | `validate('x' * 30)` — 30 chars accepted | PASS |
| 19 | `validate('Circler')`, `validate('Synergizer')` — other variants accepted | PASS |

## validate() hardening

After the first test run, `validate()` was genuinely improved (v1 → v2):
it now also rejects punctuation-only strings, digits-only strings,
symbol-only strings, and any string containing control characters, and
requires at least one alphabetic character. All tests above were re-run
after the change and still pass.
