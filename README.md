# JSONL Records: Validate and Summarize

My entry for make.fun's
[JSONL Records: Validate and Summarize](https://make.fun/bounty/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda)
($19.15 pool, top 4).

[![make.fun · u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda](https://make.fun/badge/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda.svg)](https://make.fun/bounty/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda)
[![rank](https://make.fun/badge/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda/him6794/makefun-jsonl-5c0b0bda/rank.svg)](https://make.fun/bounty/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda)
[![reward](https://make.fun/badge/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda/him6794/makefun-jsonl-5c0b0bda/reward.svg)](https://make.fun/bounty/u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-jsonl-records-validate-and-summarize-5c0b0bda)

## Approach

`main.py` splits each test file on LF alone, then
validates each line in the brief's fixed order:
strict RFC 8259 JSON (`NaN`/`Infinity` rejected),
exactly the four record keys, a 1–32 character ASCII
alphanumeric id, a known kind, an integer amount in
0–1,000,000 read by value (so `7.0` and `1e3` count),
and at most 8 ASCII tags of 1–16 characters. Only ids
from earlier `ok` lines count as duplicates. Passing
records are emitted with tags deduplicated and sorted
by byte value, using compact `json.dumps` output. It
reads each `/input/<id>.in` and writes
`/output/<id>.out`, honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`. All 8 public examples match
byte for byte. License: MIT — see `LICENSE`.
