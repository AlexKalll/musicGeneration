# AGENTS.md — aiMusic Project Context

## Project Overview

**aiMusic** is a symbolic music generation system that produces structured MIDI compositions (5-15 minute progressive rock / jazz fusion pieces). It combines **GTTM** (Generative Theory of Tonal Music) preference-rule scoring with **Schrödinger Bridge** (SB) optimal transport inference.

Pipeline:
```
Config → Vocabularies → Endpoint Plan → Sparse Graph → SB Solve → Path → Decode → MIDI
```

---

## Development Environment

- **Python**: 3.11+ (required by pyproject.toml; works on 3.10 with `from __future__ import annotations`)
- **Venv**: `~/venvwsl` (user's primary venv)
- **Install**: `pip install -e .` then `pip install -r requirements.txt` (flake8, mypy, numpy)
- **Test**: `~/venvwsl/bin/python -m pytest tests/ -q`
- **Mypy**: `~/venvwsl/bin/mypy --no-incremental aimusic/` or `tests/`
- **Flake8**: `~/venvwsl/bin/flake8 aimusic tests`

Currently all 21 source files and 15 test files pass mypy with 0 errors.

### Key Commands

| Action | Command |
|--------|---------|
| Run all tests | `~/venvwsl/bin/python -m pytest tests/ -q` |
| Run single test | `~/venvwsl/bin/python -m pytest tests/test_plans.py -v -k "test_name"` |
| Type check all | `~/venvwsl/bin/mypy --no-incremental aimusic/` |
| Type check tests | `~/venvwsl/bin/mypy --no-incremental tests/` |
| Lint | `~/venvwsl/bin/flake8 aimusic tests` |
| Run pipeline | `~/venvwsl/bin/python -c "from aimusic.planning.plans import MethodARunConfig, run_method_a; r = run_method_a(MethodARunConfig(total_beats=8, seed=42))"` |

---

## Codebase Architecture

```
aimusic/
├── __init__.py       # Package docstring only (no exports)
├── decode.py         # EPIC 7: BeatState path → Score
├── core/
│   ├── config.py     # All frozen dataclass configs + validation
│   ├── core_types.py # BeatState, NoteEvent, Score, Layer, Edge, etc.
│   ├── vocab.py      # TokenVocabulary with default construction
│   └── rng.py        # Deterministic RNG (seedable, splittable)
├── theory/
│   ├── edo.py        # EDO pitch math, MIDI note+bend conversion
│   └── tonal.py      # Chord qualities, tonal distance, circle-of-fifths
├── scoring/
│   ├── gttm_features.py    # 17 GTTM features across 6 families
│   ├── rhythm_features.py  # Facade for rhythm-aware sub-features
│   └── priors.py           # Prior protocol, NullPrior, NeuralPrior
├── planning/
│   ├── candidates.py # Hard-gating rules, candidate proposals
│   ├── graph.py      # SparseGraph builder with K/D pruning
│   ├── sb.py         # Schrödinger Bridge solver + path extraction
│   └── plans.py      # Method A orchestration (run_method_a)
├── render/
│   └── midi_render.py  # EPIC 8: MIDI rendering (PR #17 in review)
└── app/
    └── main.py       # EDO demo entry point
```

**Module dependencies**: `core` → `theory` → `scoring` → `planning(candidates,graph)` → `planning(sb)` → `planning(plans)`. Decoder and render depend on core + theory.

---

## EPIC Roadmap

| EPIC | Name | Status | Key Modules |
|------|------|--------|-------------|
| 1 | Core Types & Config | ✅ Done | config.py, core_types.py, vocab.py |
| 2 | GTTM Features | ✅ Done | gttm_features.py |
| 3 | Priors | ✅ Done | priors.py |
| 4 | Candidate Generation & Graph | ✅ Done | candidates.py, graph.py |
| 5 | SB Solver | ✅ Done | sb.py |
| 6 | Method A | ✅ Done | plans.py |
| 7 | Decoder | ✅ Done | decode.py |
| 8 | MIDI Renderer | 🔄 PR #17 (Cheralia) | render/midi_render.py |
| 9 | CLI & Diagnostics | ❌ Not started | — |
| 10 | Method B & Scaling | ❌ Not started | — |

---

## Open PRs

| PR | Author | Title | Status |
|----|--------|-------|--------|
| #17 | Cheralia | feat: add midi renderer and beatstate [EPIC 8] | Open (8 commits) |
| #19 | Cheralia | feat: add CLI entry point [EPIC 9] | Open (6 commits) |
| #20 | AlexKalll | chore: enable mypy coverage on all modules | Open (3 commits) |

**Important**: Branch `pr-17-content` on the user's fork holds the raw content of PR #17. Do not modify PR #17 or #19 — they belong to another collaborator (Cheralia).

---

## Code Conventions

- **Functional-ish**: Prefer pure functions, avoid hidden global state, use `frozen=True` dataclasses
- **Immutable configs**: All configs are `@dataclass(frozen=True)` with `__post_init__` validation
- **EDO-generic**: No hard-coded 12-semitone assumptions. Use `edo` parameter
- **Explicit RNG**: Thread `RNGKey` explicitly (no `random.seed()`)
- **Log-space**: All SB arithmetic in log-space to prevent numerical underflow
- **No comments** in code unless absolutely necessary
- **Imports**: stdlib → third-party → aimusic (groups separated by blank lines)
- **Naming**: `snake_case` functions/variables, `PascalCase` classes, `_leading_underscore` private, `UPPER_CASE` constants

---

## Contribution Workflow

1. Create branch: `git checkout -b <type>/<description>` (types: feat, fix, chore, docs, refactor)
2. Make focused changes (one branch = one PR)
3. Verify: `mypy aimusic/ && mypy tests/ && pytest tests/ -q && flake8 aimusic tests`
4. Commit: `<type>: <brief description>` with optional body
5. Push: `git push origin <branch>`
6. Create PR against upstream `main`

---

## Report Format (for docs/changelog)

When the user completes work and asks for a summary, use exactly 3 bullet points:

```
- <one-line summary of what was done> — opened [#PR-<number>](<link>)
- <technical detail of the implementation>
- <verification steps with commands and results>
```

Past tense, no preamble.

---

## Wheels Directory (Private, gitignored)

The `wheels/` directory contains private design docs, research notes, and internal references. Contents are NOT pushed to GitHub.

Key files:
- `contribution_guide.md` — Full contribution menu with impact ratings and implementation details
- `reporting_guide.md` — Report format reference (this format)
- `project_explaination_1st.md` — Detailed pipeline walkthrough (8932 lines)
- `Software Design GTTM SB.pdf` — Full software design specification
- `AI Music Generation Dev Plan.pdf` — Quarterly plan, OKRs, phases

---

## Key Config Defaults

| Config | Field | Default | Notes |
|--------|-------|---------|-------|
| `SBConfig` | `horizon_t` | 64 | Beats |
| | `max_iterations` | 200 | |
| | `tolerance` | 1e-6 | Must be > 0 |
| | `temperature` | 1.0 | Must be > 0 |
| | `k_max` | 64 | Max states per layer |
| | `d_max` | 8 | Max outgoing edges per state |
| | `log_underflow_floor` | -745.0 | Applied to relative logsumexp shifts |
| | `raise_on_non_convergence` | False | |
| `DecodeConfig` | `subbeats_per_beat` | 4 | |
| | `min_comping_voices` | 3 | |
| | `max_comping_voices` | 5 | |
| `PlanConfig` | `endpoint_top_k` | 8 | |
| | `endpoint_temperature` | 1.0 | |
| `PriorWeights` | `lambda_data` | 1.0 | Must be > 0 or lambda_gttm > 0 |
| | `lambda_gttm` | 1.0 | |
| | meter/grouping/harmonic/etc. | 1.0 each | Per-family GTTM weights |

Instrument registers (MIDI note numbers): bass 28-52, comping 45-72, lead 60-88.

---

## SB Solver Details

- **Algorithm**: IPF/Sinkhorn in log-space. Backward pass propagates psi_t, forward pass computes phi_t from pi0, repeat until convergence.
- **Log-space everywhere**: Edge weights, potentials, logsumexp for aggregations. Prevents underflow on graphs with hundreds of states per layer.
- **Convergence check**: `max_change = max(|psi_T - psi_T_prev|)`. If `max_change < tolerance`, stop.
- **`SBSolution`** object: Contains forward/backward potentials, convergence trace, computed marginals. Call `.to_bridge()` to normalize into per-edge transition probabilities.
- **Backend**: `SBBackend.NUMPY` (default). `SBBackend.JAX` is designed but not implemented. Core algorithms written against a small backend interface.
- **MAP path extraction**: Viterbi-style DP with deterministic tie-breaking.
- **Sampling**: Stochastic walk through bridge using conditioned edge probabilities.

---

## GTTM Feature System (17 features, 6 families)

| Family | #Features | Key Weights |
|--------|-----------|-------------|
| Meter | 4 | Continuity, strong-beat alignment |
| Grouping | 4 | Phrase boundary placement |
| Harmonic | 4 | `cadential_harmonic_motion` = +1.6, tonal distance |
| Prolongational Role | 2 | Role change at metrically strong positions |
| Melodic Head | 2 | `head_resolution` = +0.85 (approach→anchor), two approaches in a row = -0.55 |
| Groove | 2 | `groove_continuity` = +1.0, mid-phrase change = -0.8 |

Edge scoring formula: `log_weight = lambda_data * logP_data - lambda_gttm * Egttm` (minus sign: GTTM is an energy, lower = better).

---

## EDO System Specifics

- Pitch classes in Z_N, pitch heights in EDO steps. `EDOConfig.n`: 12 or 19.
- **12-EDO rendering**: Direct MIDI note numbers. **19-EDO**: MIDI notes + MPE pitch bends (~63.16 cents per 19-EDO step, bend range ±48 semitones).
- `MicrotonalRendering.MTS` raises `NotImplementedError` ("poor VST support").
- Example: pitch height 11 in 19-EDO → MIDI note 67 + pitch bend -17.

---

## Known Issues (Design Docs)

### PR #17 MIDI Renderer Bugs (from design review)
1. **Stale pitch bend on channel reuse**: When MPE channel is reused for a note needing bend=0, no centering (pitchwheel=0) sent before note_on. Fix: always emit pitch bend at note start, or track which channels had non-zero bends.
2. **Missing RPN bend-range messages**: `render_midi()` never emits RPN 0 to program pitch bend range into the synth. With default 2-semitone range, 19-EDO is out of tune. Fix: emit RPN 0 before pitchwheel events in MPE mode.
3. **>15 overlapping note overflow**: `_allocate_channels()` reassigns busy channels instead of voice-stealing safely. Fix: voice-steal oldest/lowest-velocity note, or raise an error.

### PR #17 Needs Rebase
PR #17 was created from `exp/gttm` before PR #18 (decoder) merged. Its branch **deletes** `decode.py`/`test_decode.py`. Must be rebased onto main keeping main's decoder.

---

## Prior Contract

- Default factorization mode is `FACTORIZED` (not whole-state) — consumes structural token streams per dimension.
- `PlaceholderPrior` returns hand-crafted structural log-probabilities until a real neural model exists.
- `NeuralPrior` wraps any external model implementing `NeuralPriorModel` protocol with `score_transition()`.

---

## Method B Constraints

- `PlanConfig` validates `loop_midpoint` is required when `method == METHOD_B`, must be None when `method == METHOD_A`.
- Not yet implemented. Placeholder scaffold only.

---

## Delivery Principles (from Dev Plan)

- EDO as a first-class parameter (12 and 19 supported)
- Immutable dataclasses + pure functions
- Explicit RNG threading
- NumPy first, JAX-compatible later
- Method A first, Method B second
- Diagnostics and tests as part of the pipeline, not post-hoc
- Deterministic by default (same seed → same output)
