# Report Format Reference

Use this format when writing contribution summaries for docs/changelog.
Each entry is a single bullet point covering one contribution.

## Structure

```
- <one-line summary of what was done> — opened [#PR-<number>](<link>)
- <detail 1 of what was done>
- <validation / how it was verified>
```

## Rules

- Exactly 3 bullet points per contribution entry
- First bullet: high-level what + PR link
- Second bullet: technical details of the implementation
- Third bullet: verification steps with actual commands/results
- Past tense
- Use `#PR-<number>` for PR references
- Include PR link inline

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
