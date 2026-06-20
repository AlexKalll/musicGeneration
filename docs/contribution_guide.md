# Contribution Guide — aiMusic Project

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Development Environment Setup](#2-development-environment-setup)
3. [Codebase Architecture](#3-codebase-architecture)
4. [Code Conventions](#4-code-conventions)
5. [Contribution Menu](#5-contribution-menu)
6. [Branch & PR Workflow](#6-branch--pr-workflow)
7. [Testing Guidelines](#7-testing-guidelines)
8. [Review & CI](#8-review--ci)
9. [Communication & Team Workflow](#9-communication--team-workflow)

---

## 1. Project Overview

**aiMusic** is a symbolic music generation system that produces structured MIDI compositions (5-15 minute progressive rock / jazz fusion pieces). It does not generate audio directly — it generates note-level scores rendered as MIDI.

### The Core Idea

The system combines two techniques:

1. **GTTM (Generative Theory of Tonal Music)** — Lerdahl & Jackendoff's cognitive theory of musical perception. The project encodes GTTM's preference rules as differentiable scoring functions that evaluate how "musically sensible" a transition between two musical states is.

2. **Schrödinger Bridge (SB)** — A mathematical technique from optimal transport. Given a start distribution and an end distribution over a graph of possible musical states, the SB solver finds the most probable family of paths connecting them, constrained by the GTTM scoring.

### The Pipeline

```
Config → Vocabularies → Endpoint Plan → Sparse Graph → SB Solve → Path → Decode → MIDI
(1)        (2)              (3)             (4)          (5)      (6)      (7)      (8)
```

| Step | Module | EPIC | Status |
|------|--------|------|--------|
| 1 | `aimusic/core/config.py` | 1 | ✅ Done |
| 2 | `aimusic/core/vocab.py` | 1 | ✅ Done |
| 3 | `aimusic/planning/plans.py` | 6 | ✅ Done |
| 4 | `aimusic/planning/graph.py` + `candidates.py` | 4 | ✅ Done |
| 5 | `aimusic/planning/sb.py` | 5 | ✅ Done |
| 6 | `aimusic/planning/sb.py` (MAP/sampling) | 5 | ✅ Done |
| 7 | `aimusic/decode.py` | 7 | ✅ Done |
| 8 | `aimusic/render/midi_render.py` | 8 | 🔄 In PR |

### Key Concepts

- **EDO** (Equal Divisions of the Octave): The system supports any division of the octave (12-EDO = standard, 19-EDO = microtonal). All theory adapts automatically via a single parameter.
- **BeatState**: The atomic unit — an 8-tuple of integer IDs representing the complete musical context at one beat: `(meter_id, beat_in_bar, boundary_lvl, key_id, chord_id, role_id, head_id, groove_id)`.
- **Method A**: Generate start and end passages, compute SB "geodesic" between them.
- **Method B** (not yet built): Generate start → middle → return to start via two SB passes.

---

## 2. Development Environment Setup

### Prerequisites

- Python **3.11+** (required by `pyproject.toml`)
- Git

### Step-by-step Setup

```bash
# 1. Clone the repository
git clone https://github.com/<your-fork>/musicGeneration.git
cd musicGeneration

# 2. Create a virtual environment with Python 3.11+
/usr/bin/python3.12 -m venv ~/venvwsl   # Use 3.12 if available
source ~/venvwsl/bin/activate

# 3. Install the project in development mode
pip install -e .

# 4. Install development dependencies
pip install flake8 mypy pytest mido

# 5. Verify everything works
python -m pytest tests/ -v
python -m aimusic.app.main
```

### Available Commands

```bash
# Run all tests
python -m pytest tests/

# Run a specific test file
python -m pytest tests/test_plans.py -v

# Run a specific test
python -m pytest tests/test_plans.py -v -k "test_run_method_a_map_smoke"

# Type check (note: 4 modules are currently excluded)
mypy

# Lint (note: only F and E999 rules enabled currently)
flake8 aimusic tests

# Run the EDO pitch math demo
python -m aimusic.app.main

# Run a full pipeline generation (8 beats)
python -c "
from aimusic.planning.plans import MethodARunConfig, run_method_a
r = run_method_a(MethodARunConfig(total_beats=8, seed=42))
print('Path length:', len(r.path))
print('Converged:', r.diagnostics.bridge_converged)
print('Layer sizes:', r.diagnostics.graph_layer_sizes)
for i, s in enumerate(r.path):
    print(f'  Beat {i}: {s.pretty(r.vocabularies)}')
"
```

---

## 3. Codebase Architecture

### Directory Layout

```
musicGeneration/
├── aimusic/                    # Main package
│   ├── __init__.py             # Package docstring only (no exports)
│   ├── decode.py               # EPIC 7: BeatState path → Score
│   ├── cli.py                  # (planned) EPIC 9: CLI entry point
│   ├── core/                   # Foundation layer
│   │   ├── config.py           # All frozen dataclass configs + validation
│   │   ├── core_types.py       # BeatState, NoteEvent, Score, Layer, Edge, etc.
│   │   ├── vocab.py            # TokenVocabulary with default construction
│   │   └── rng.py              # Deterministic RNG (seedable, splittable)
│   ├── theory/                 # Music theory (EDO-generic)
│   │   ├── edo.py              # EDO pitch math, MIDI note+bend conversion
│   │   └── tonal.py            # Chord qualities, tonal distance, circle-of-fifths
│   ├── scoring/                # Energy functions and priors
│   │   ├── gttm_features.py    # 17 GTTM features across 6 families
│   │   ├── rhythm_features.py  # Facade for rhythm-aware sub-features
│   │   └── priors.py           # Prior protocol, NullPrior, PlaceholderPrior
│   ├── planning/               # Graph construction, SB solver, orchestration
│   │   ├── candidates.py       # Hard-gating rules, candidate proposals
│   │   ├── graph.py            # SparseGraph builder with K/D pruning
│   │   ├── sb.py               # Schrödinger Bridge solver + path extraction
│   │   └── plans.py            # Method A orchestration (run_method_a)
│   ├── render/                 # (PR) EPIC 8: MIDI rendering
│   │   └── midi_render.py      # render_midi(), SymbolicNote, summarize_midi
│   └── app/
│       └── main.py             # EDO demo entry point
├── tests/                      # 202 tests across 14 files
│   ├── test_config.py
│   ├── test_core_types.py
│   ├── test_decode.py
│   ├── test_plans.py
│   ├── ... (14 files total)
├── wheels/                     # Private: design docs, plans, research
├── epics_and_phases.md         # Full EPIC backlog and phase plan
├── pyproject.toml              # Build config, deps, pytest config
├── requirements.txt            # Dev dependencies
├── mypy.ini                    # Mypy configuration (4 modules excluded)
├── .flake8                     # Flake8 config (F + E999 only)
└── .github/workflows/ci.yml   # CI: lint + typecheck + test
```

### Current Module Dependencies

```
core (config, core_types, vocab, rng)
  ├── theory (edo, tonal)
  ├── scoring (gttm_features, rhythm_features, priors)
  │     └── planning (candidates, graph)
  │           └── planning (sb)
  │                 └── planning (plans)
  ├── decode.py  ── depends on: core, theory
  └── render/    ── depends on: theory (edo), core (config)
```

### Project Status (EPICs)

| EPIC | Name | Status | Modules |
|------|------|--------|---------|
| 1 | Core Types & Config | ✅ Done | `config.py`, `core_types.py`, `vocab.py` |
| 2 | GTTM Features | ✅ Done | `gttm_features.py` |
| 3 | Priors | ✅ Done | `priors.py` |
| 4 | Candidate Generation & Graph | ✅ Done | `candidates.py`, `graph.py` |
| 5 | SB Solver | ✅ Done | `sb.py` |
| 6 | Method A | ✅ Done | `plans.py` |
| 7 | Decoder | ✅ Done | `decode.py` |
| 8 | MIDI Renderer | 🔄 PR #17 | `render/midi_render.py` |
| 9 | CLI & Diagnostics | ❌ Not started | — |
| 10 | Method B & Scaling | ❌ Not started | — |

---

## 4. Code Conventions

### Style Guide

- **Functional-ish**: Prefer pure functions, avoid hidden global state, use `frozen=True` dataclasses.
- **Immutable configs**: All configs are `@dataclass(frozen=True)` with `__post_init__` validation.
- **EDO-generic**: No hard-coded 12-semitone assumptions. Use `edo` (divisions per octave) as a parameter.
- **Explicit RNG**: Thread `RNGKey` explicitly through all sampling functions (no `random.seed()`).
- **Log-space**: All SB arithmetic in log-space to prevent numerical underflow.
- **No comments in code** unless absolutely necessary for clarity.

### Python Requirements

- Python **3.11+** (3.10 works in practice via `from __future__ import annotations`)
- Use `from __future__ import annotations` in any file that uses `int | None` syntax
- `flake8`: F (pyflakes logic) + E999 (syntax errors) — no style enforcement (yet)
- `mypy`: Full coverage desired, but 4 modules currently excluded (`priors`, `gttm_features`, `vocab`, `core_types`)

### Imports Convention

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence, Tuple

from aimusic.core.config import EDOConfig, MicrotonalRendering
from aimusic.theory.edo import EDO
```

1. `from __future__ import annotations` (if using `int | None` style)
2. Standard library
3. Third-party libraries (e.g., `numpy`, `mido`)
4. Internal `aimusic` imports
5. (blank line between groups)

### Naming

- `snake_case` for functions and variables
- `PascalCase` for classes and dataclasses
- `_leading_underscore` for private (module-internal) functions
- `UPPER_CASE` for module-level constants

---

## 5. Contribution Menu

All contributions listed below follow the principle: **one branch, one focused PR**. Each is ranked by impact and difficulty.

### Quick Wins (1-2 days)

#### 1. Fix Python Environment (`fix/python-env`)

**Problem**: `pyproject.toml` requires `>=3.11`, but the code works on Python 3.10 (202 tests pass). CI runs on 3.11. The pip install fails on Python 3.10 machines.

**Task**: Lower `requires-python` to `>=3.10` in `pyproject.toml`, or document clearly that 3.11+ is required and create a script to detect and warn.

**Files**: `pyproject.toml` (1-2 lines change)

**Impact**: Makes the project installable on more systems. Easy first PR to understand the packaging setup.

#### 2. Add `__all__` Exports (`feat/public-api`)

**Problem**: None of the 7 `__init__.py` files define `__all__` or re-export their public API. `from aimusic import *` imports nothing. `from aimusic.core import *` imports all public names (since no `__all__` filter).

**Task**: Add `__all__` to each `__init__.py` listing the public functions/classes in that subpackage. Optionally re-export frequently-used types at the package root.

**Files**: `aimusic/__init__.py`, `aimusic/core/__init__.py`, `aimusic/theory/__init__.py`, `aimusic/scoring/__init__.py`, `aimusic/planning/__init__.py`, `aimusic/app/__init__.py`

**Impact**: Clean API surface. Makes the module discoverable via `dir()`. Shows understanding of Python packaging.

#### 3. Enable Mypy on All Modules (`fix/mypy-coverage`)

**Problem**: 4 modules are excluded from mypy via `ignore_errors = True` in `mypy.ini`:
- `aimusic.scoring.priors`
- `aimusic.scoring.gttm_features`
- `aimusic.core.vocab`
- `aimusic.core.core_types`

**Task**: Remove `ignore_errors` line, run `mypy`, fix the ~10-15 type issues (typically missing return annotations, `Any` inference, or incompatible types).

**Files**: `mypy.ini` + fixes in the 4 excluded modules

**Impact**: Full type safety across the codebase. Shows attention to code quality.

#### 4. Expand Flake8 Rules (`fix/linting`)

**Problem**: `.flake8` only checks `F` (pyflakes) + `E999` (syntax). No style/formatting rules are enforced.

**Task**: Expand to `select = F, E, W` (or a sensible subset: E1, E2, E3, W1, W2, W3), fix the 20-50 flaggings (mostly blank lines, spacing, line length).

**Files**: `.flake8` + fixes across source files

**Impact**: Consistent style across the project. Shows attention to detail.

### Medium Impact (3-5 days)

#### 5. CLI Entry Point (`feat/cli`)

**Problem**: The pipeline has no command-line interface. Users must write Python code to run generation.

**Task**: Create `aimusic/cli.py` with `argparse` subcommands:

```bash
# Generate a composition
python -m aimusic.cli generate --beats 64 --seed 42 --edo 12 --output output.mid

# Inspect a path
python -m aimusic.cli inspect --path <path.pkl>

# Export to MIDI
python -m aimusic.cli export --score <score.pkl> --output output.mid
```

`generate` should:
- Accept `--beats`, `--seed`, `--edo`, `--output`, `--method` (A/B), `--max-iterations`
- Call `run_method_a()` with appropriate config
- Print diagnostics to stdout: path length, convergence, layer sizes
- Save the Score or path for later inspection

**Design Note**: The `export` subcommand should call `render_midi()` once PR #17 is merged, but can be stubbed with `NotImplementedError` for now.

**Files**: New `aimusic/cli.py`, `tests/test_cli.py`, update `requirements.txt` if needed

**Test Patterns**: See `tests/test_plans.py` lines 76-97 (`test_run_method_a_map_smoke`) for how to mock `run_method_a()`.

**Impact**: Makes the project usable without writing Python. High visibility. Starts EPIC 9.

#### 6. Structured Logging (`feat/logging`)

**Problem**: The pipeline is completely silent. No way to debug failures without a debugger.

**Task**: Add Python `logging` to the key pipeline stages:

| Module | Log Level | What to Log |
|--------|-----------|-------------|
| `plans.py` | `INFO` | Endpoint choices, path mode, final path length |
| `graph.py` | `DEBUG` | Layer sizes, K/D pruning counts, rejected candidates |
| `sb.py` | `INFO` | Convergence status, iterations, final potential range |
| `sb.py` | `DEBUG` | Per-iteration convergence delta |
| `candidates.py` | `DEBUG` | Gating rejection counts per rule |
| `decode.py` | `INFO` | Track event counts, total note count |

**Guidelines**:
- Use module-level loggers: `_logger = logging.getLogger(__name__)`
- No `print()` calls — replace with `_logger.info()` / `.debug()` / `.warning()`
- Add a `--verbose` / `--quiet` CLI flag (if CLI exists) or set default level to WARNING
- Configurable via environment variable: `AIMUSIC_LOG_LEVEL=DEBUG`

**Files**: Add logging to 4-6 files, no new files needed, no test changes required (logging is passive).

**Impact**: Makes the pipeline debuggable. Every developer will benefit from this.

#### 7. Better Test Coverage (`feat/more-tests`)

**Problem**: 202 tests exist but mostly cover happy paths. Edge cases like empty layers, non-convergence, config corner cases are untested.

**Task**: Add tests for:

| Gap | Test Ideas |
|-----|-----------|
| `config.py` | Invalid combinations (e.g., METHOD_B without loop_midpoint, all-zero weights) |
| `core_types.py` | Invalid BeatState (negative ids), empty Score, Edge with equal source/target |
| `plans.py` | SECTION_WISE with overlapping sections, empty section names, endpoint distribution with zero support |
| `graph.py` | Empty start layer, d_max=1, k_max=1 edge cases |
| `sb.py` | Non-convergence path, empty bridge, single-layer graphs |
| `decode.py` | Empty path, path with 1 state, max_lead_leap clamping boundary |

**Files**: Add to existing test files.

**Test pattern**: See `tests/test_config.py` for validation tests, `tests/test_plans.py` for orchestration tests.

**Impact**: Makes the project more robust. Catching edge cases before they cause production bugs.

### High Impact (1-2 weeks)

#### 8. Pipeline Diagnostics (`feat/diagnostics`)

**Problem**: `run_method_a()` returns a `MethodAPlanResult` with `MethodAPlanDiagnostics` but the diagnostics are sparse: only section tags, endpoint info, layer sizes, and convergence status.

**Task**: Enrich diagnostics with:
- **Chord timeline**: Sequence of chord labels across beats
- **Key timeline**: Key labels across beats
- **Groove timeline**: Groove labels across beats
- **Role sequence**: hold/prep/change/cad across beats
- **Boundary sequence**: Boundary levels across beats
- **Tension curve**: Per-beat tension scores from tonal distance + role
- **Feature contribution breakdown**: Per-feature energy across the path

Add a `MethodAPlanDiagnostics.to_dict()` and pretty-print methods.

**Files**: `plans.py` (extend diagnostics), optionally a new `diagnostics.py`.

**Impact**: Makes the output interpretable. Essential for EPIC 9. High visibility to maintainers who need to evaluate generation quality.

#### 9. Method B Stub (`feat/method-b-stub`)

**Problem**: The design spec includes Method B (start → middle → return), and `PlanConfig` already accepts `PlanMethod.METHOD_B`. But the implementation path doesn't exist.

**Task**: Add the scaffold for Method B:
1. Add `MethodBRunConfig` dataclass (or extend `MethodARunConfig`) with `midpoint` field
2. Add `run_method_b()` function that raises `NotImplementedError` with a detailed docstring explaining the intended flow
3. Add placeholder endpoint distributions for the midpoint
4. Add tests proving the scaffold is importable and raises correctly

**Files**: `plans.py`, `tests/test_plans.py`

**Impact**: Prepares the architecture for Method B. Shows you understand the full pipeline design.

#### 10. Integration / Demo Notebook (`docs/demo-notebook`)

**Problem**: No end-to-end demo that walks through every pipeline stage.

**Task**: Create a Jupyter notebook `wheels/demo_pipeline.ipynb` that:
1. Shows configuration setup
2. Runs endpoint planning
3. Shows the BeatState distribution
4. Builds and prints the sparse graph
5. Solves the SB and shows convergence
6. Extracts MAP path
7. Decodes to Score
8. Shows per-track event counts
9. (Optional, post-PR #17) Renders to MIDI

**Impact**: Onboarding tool for new contributors. Visible in the repo.

---

## 6. Branch & PR Workflow

### Branch Naming Convention

```
feat/<short-description>      # New feature
fix/<short-description>       # Bug fix
docs/<short-description>      # Documentation
chore/<short-description>     # Tooling, config, CI
refactor/<short-description>  # Code restructuring
```

### Workflow

```
1. Fork the repo (if external)
2. git checkout -b feat/my-contribution
3. Make changes
4. Run tests: python -m pytest tests/
5. Run linting: flake8 aimusic tests
6. Run type check: mypy
7. git add <files>
8. git commit -m "feat: brief description of change"
9. git push origin feat/my-contribution
10. Create PR against main
```

### Commit Message Convention

```
<type>: <brief description>

<optional body>
```

Types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`

Examples:
```
feat: add CLI entry point with generate/inspect/export subcommands
fix: reset pitch bend on MPE channel reuse
chore: enable mypy on all modules
```

### PR Description Template

```markdown
## Summary
Brief description of what this PR does.

## Changes
- `path/to/file.py`: What changed and why
- `tests/test_*.py`: What tests were added

## Testing
- [ ] `python -m pytest tests/ -q` passes
- [ ] `flake8 aimusic tests` passes
- [ ] `mypy` passes

## Related
Closes #<issue-number> (if applicable)
```

---

## 7. Testing Guidelines

### Test Framework

- Use **`unittest`** (standard library) or **`pytest`** (available as a runner)
- All test files go in `tests/` with `test_*.py` naming
- Tests are auto-discovered from `tests/` via `pyproject.toml` config

### Test Structure Examples

From `tests/test_plans.py`:
```python
import unittest

from aimusic.core.config import PlanConfig, SectioningStrategy, StyleConfig
from aimusic.planning.plans import (
    MethodARunConfig,
    run_method_a,
)


class TestMethodAOrchestration(unittest.TestCase):
    def test_run_method_a_map_smoke(self):
        run_config = MethodARunConfig(total_beats=4, seed=11)
        result = run_method_a(run_config)
        self.assertEqual(len(result.path), run_config.total_beats + 1)
        self.assertTrue(result.sb_solution.trace.converged)
```

From `tests/test_core_types.py`:
```python
class TestBeatState(unittest.TestCase):
    def test_valid_beat_state_accepts_positive_ids(self):
        state = BeatState(
            meter_id=0, beat_in_bar=0, boundary_lvl=0, key_id=0,
            chord_id=0, role_id=0, head_id=0, groove_id=0,
        )
        self.assertEqual(state.meter_id, 0)
```

### What to Test

- **Happy path**: The primary use case works correctly
- **Edge cases**: Empty inputs, boundary values, single-element sequences
- **Validation**: Invalid inputs raise the correct exceptions
- **Reproducibility**: Same seed → same output
- **Determinism**: Pure functions return identical results for identical inputs

---

## 8. Review & CI

### CI Pipeline (GitHub Actions)

The `.github/workflows/ci.yml` runs on every push to `main` and every PR:

1. **lint** — `flake8 aimusic tests`
2. **typecheck** — `mypy`
3. **tests** — `python -m unittest discover -s tests -p "test_*.py"`

### Review Checklist (for your own PRs)

Before submitting, verify:

- [ ] `python -m pytest tests/ -q` — all 202+ tests pass
- [ ] `flake8 aimusic tests` — zero errors
- [ ] `mypy` — zero errors
- [ ] No debug `print()` statements committed
- [ ] No `TODO`, `FIXME`, `XXX` comments (unless intentional)
- [ ] `__all__` is defined in any new `__init__.py` files
- [ ] New functions have type annotations
- [ ] New public functions have docstrings
- [ ] All changes are in the commit — no leftover files
- [ ] Branch is rebased on latest `main`

---

## 9. Communication & Team Workflow

### Team Tools

- **Telegram**: Daily team communication
- **Mattermost** (`music-modeling` channel): Weekly progress reports
- **Trello**: Task assignment
- **Daily Scrum**: Share finished tasks and challenges
- **Weekly meetings**: Saturday and Wednesday

### Reporting

- Weekly progress report posted on Mattermost `music-modeling` channel
- Summary of accomplished tasks and encountered challenges

### Cross-referencing PRs

When your work builds on or relates to another PR (e.g., you're implementing EPIC 9 while EPIC 8 is still open), reference the PR number in your description:

```
This PR integrates with the MIDI renderer from PR #17.
The `export` subcommand calls `render_midi()` once #17 is merged.
```

---

## Appendix: Quick Reference

### Key Modules and Entry Points

| Goal | Command |
|------|---------|
| Run pipeline | `run_method_a(MethodARunConfig(total_beats=8, seed=42))` |
| Decode path | `decode_path_to_score(path, vocabularies=VOCABS)` |
| Render MIDI | `render_midi(notes, edo, "output.mid")` |
| Run all tests | `python -m pytest tests/` |
| Type check | `mypy` |
| Lint | `flake8 aimusic tests` |

### Common Gotchas

- **pip install fails**: Your Python must be 3.11+. Use `/usr/bin/python3.12 -m venv <env>` if 3.12 is available.
- **mypy shows no errors but you know there are issues**: Check `mypy.ini` — 4 modules have `ignore_errors = True`.
- **flake8 shows no errors**: The `.flake8` config only checks F + E999. It does not check style rules.
- **Pipeline output seems random**: Set `seed` in `MethodARunConfig` for reproducibility.
- **SB solver doesn't converge**: Increase `max_iterations` or decrease `tolerance` in `SBConfig`.

### Reference Documents (in `wheels/`)

| File | Content |
|------|---------|
| `Software Design GTTM SB.pdf` | Full software design specification |
| `AI Music Generation Dev Plan.pdf` | Quarterly plan, OKRs, phases |
| `AI Music Generation Dev Plan.md` | Text version of the dev plan |
| `project_explaination_1st.md` | Project guide with detailed pipeline walkthrough |
| `gttm_sb_midi_edo_notes.pdf` | Technical notes on GTTM, SB, MIDI, EDO |
| `epics_and_phases.md` | Full EPIC backlog and phase plan |
| `readme.md` | Project README |
| `contribution_guide.md` | This file |

---

*Last updated: May 2026*
