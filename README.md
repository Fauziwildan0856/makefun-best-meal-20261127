# The Best Meal You Ever Had

[![make.fun](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85.svg)](https://make.fun/c/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)
[![rank](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/Fauziwildan0856/makefun-best-meal-20261127/rank.svg)](https://make.fun/c/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)
[![reward](https://make.fun/badge/u-pangg7-the-best-meal-you-ever-had-a3ac0f85/Fauziwildan0856/makefun-best-meal-20261127/reward.svg)](https://make.fun/c/u-pangg7-the-best-meal-you-ever-had-a3ac0f85)

## Entry

> The best meal I ever had was instant noodles at 2 a.m. on a rainy night in Bandung, eaten cross-legged on the floor while my grandmother pretended not to notice the extra egg.

One sentence, 175 characters, within the 200-character limit.

## How it works

`main.py` (Python standard library only) holds the entry as the `ENTRY`
constant with `MAX_CHARS = 200`. It fails fast if the entry is empty,
only whitespace, or over the character limit, then writes the entry to
`entry.txt` inside the output directory from the `MAKEFUN_OUTPUT_DIR`
environment variable (falling back to `/output`). It reads the file back
and verifies it is valid UTF-8, between 1 and 200 characters, not only
whitespace, and byte-identical to `ENTRY`, then prints the path,
character count and SHA-256 and exits 0 on success (non-zero with an
error message on any failure).

## Bounty

- Competition: `u-pangg7-the-best-meal-you-ever-had-a3ac0f85`
- Deadline: 27 November 2026, 11:50 UTC
- Prize pool: $2
