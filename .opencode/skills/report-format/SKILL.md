---
name: report-format
description: Use when the user asks you to write a summary, report, changelog entry, or contribution log for documentation, or when they say "write the report" or "summarize" after completing a contribution. Use ONLY when the user has done actual work (merged PR, fixed something, added a feature) and needs a concise 3-bullet-point summary they can paste into project docs.
---

# Report Format

When the user asks you to write a report after completing work, use
exactly this format. Always generate exactly 3 bullet points.

## Format

```
- <one-line summary of what was done> — opened [#PR-<number>](<link>)
- <technical detail of the implementation>
- <verification steps with commands and results>
```

## Rules

- Exactly 3 bullet points, no more, no less
- First bullet: high-level summary of the work + PR link with `#PR-<number>`
- Second bullet: technical details of what was changed and why
- Third bullet: verification (actual commands run and their results)
- Past tense throughout
- No preamble, no explanation — just the bullets
- Reference file paths with backticks

## Example

```
- Removed `ignore_errors = True` from `mypy.ini` for 4 previously excluded
  modules and fixed the 12 masked type errors in `aimusic/scoring/priors.py`
  and `aimusic/core/vocab.py` — opened [#PR-20](https://github.com/iCog-Labs-Dev/musicGeneration/pull/20)
- Added `assert` guards and `cast()` wrappers for Optional fields guaranteed
  by `__post_init__` and JSON deserialization in priors.py; converted
  `_TokenLike` protocol attributes to `@property` in vocab.py
- Validated by running `mypy aimusic/` and `mypy tests/` (0 errors across
  all 36 files) and `python -m pytest tests/ -q` (202 passed)
```
