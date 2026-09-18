# AIMusic Project — Complete Beginner's Guide & Deep Analysis

**Last Updated:** August 22, 2026  
**Status:** EPICs 1–8 Complete, EPIC 9 (CLI) In Progress, ML Module Added

---

## Table of Contents

1. [What Is This Project?](#1-what-is-this-project)
2. [How It Works — The Big Picture](#2-how-it-works--the-big-picture)
3. [Musical Concepts Explained](#3-musical-concepts-explained)
4. [The Codebase Architecture](#4-the-codebase-architecture)
5. [Module-by-Module Deep Dive](#5-module-by-module-deep-dive)
6. [The Generation Pipeline — Step by Step](#6-the-generation-pipeline--step-by-step)
7. [Machine Learning Module (New)](#7-machine-learning-module-new)
8. [How to Run Everything](#8-how-to-run-everything)
9. [All Commands Reference](#9-all-commands-reference)
10. [Understanding the Outputs](#10-understanding-the-outputs)
11. [Common Problems & Fixes](#11-common-problems--fixes)
12. [Next Steps for Contributors](#12-next-steps-for-contributors)

---

## 1. What Is This Project?

AIMusic is a **symbolic music generation system** that creates structured MIDI compositions (5–15 minute progressive rock / jazz fusion pieces). 

**Important distinction:** It does NOT generate audio directly. It generates **note-level scores** that can be rendered to MIDI files and played through any synthesizer (FL Studio, GarageBand, etc.).

### What Makes It Special?

Most AI music tools (like Google's MusicLM or OpenAI's Jukebox) generate audio waveforms. This project is different — it generates the **abstract musical structure** first (what key to play in, what chords to use, what rhythm to follow), then converts that structure to notes and MIDI.

Think of it like this:
- **Audio AI** = Generating a photograph from scratch (pixel by pixel)
- **Symbolic AI** = Writing sheet music, then having someone play it

The advantage is that the output is **deterministic**, **reproducible**, and **editable** — you can open the MIDI in any music software and change things.

### The Two Core Ideas

1. **GTTM (Generative Theory of Tonal Music)** — A cognitive science theory by Lerdahl & Jackendoff that describes how humans perceive musical structure. This project encodes those rules as scoring functions that evaluate "how musically sensible" a transition between two states is.

2. **Schrödinger Bridge (SB)** — A mathematical technique from optimal transport theory. Given a start and end distribution over possible musical states, the SB solver finds the most probable path connecting them, constrained by the GTTM scoring.

---

## 2. How It Works — The Big Picture

The pipeline looks like this:

```
Config → Vocabularies → Endpoint Plan → Sparse Graph → SB Solve → Path → Decode → MIDI
  (1)        (2)              (3)             (4)          (5)      (6)      (7)      (8)
```

### Step-by-Step Explanation (for Beginners)

**Step 1 — Configuration:** You set the parameters: what tuning system to use (12-EDO = standard, 19-EDO = microtonal), what time signatures are allowed, what style of music you want.

**Step 2 — Vocabularies:** The system builds dictionaries that map integer IDs to musical concepts. For example, ID 0 might be "C major", ID 7 might be "G major", etc.

**Step 3 — Endpoint Planning:** The system decides what the music should sound like at the beginning (start) and end (finish). For example: "Start in C major with a stable groove" → "End in C major with a cadential resolution."

**Step 4 — Sparse Graph Building:** Starting from the start state, the system generates all possible next musical states and connects them with edges. Each edge gets a score based on how "musically sensible" that transition is (using the 17 GTTM features). The graph is pruned to keep only the most promising states (this is the `k_max`/`d_max` pruning).

**Step 5 — Schrödinger Bridge Solving:** The SB solver finds the optimal transport plan through the graph, constrained to start at the start distribution and end at the end distribution. This is the mathematical heart of the system.

**Step 6 — Path Extraction:** From the solved bridge, a single path (sequence of musical states) is extracted using either MAP (maximum a posteriori — the single most probable path) or sampling (random walk through the bridge).

**Step 7 — Decoding:** The BeatState path is converted into a multi-track Score with NoteEvents for bass, comping (chords), lead (melody), and drums.

**Step 8 — MIDI Rendering:** The Score is converted to a `.mid` file that can be opened in any music software.

---

## 3. Musical Concepts Explained

### EDO (Equal Divisions of the Octave)

In standard Western music, the octave is divided into 12 equal semitones (12-EDO). This project generalizes to any number of divisions:

- **12-EDO**: Standard Western music (C, C#, D, D#, E, F, F#, G, G#, A, A#, B)
- **19-EDO**: Microtonal music with 19 notes per octave
- **7-EDO**: 7 notes per octave (~171.4 cents per step)

The system automatically adapts all theory (chords, scales, distances) to the chosen EDO.

### BeatState — The Core Data Unit

Every beat of music is represented as a `BeatState` — an 8-tuple of integer IDs:

```python
BeatState = (meter_id, beat_in_bar, boundary_lvl, key_id, chord_id, role_id, head_id, groove_id)
```

| Field | What It Represents | Example |
|-------|-------------------|---------|
| `meter_id` | Time signature | 4/4, 5/4, 7/4 |
| `beat_in_bar` | Position in bar | 0=downbeat, 1=beat 2, etc. |
| `boundary_lvl` | Phrase boundary strength | 0=none, 1=local, 2=phrase, 3=section |
| `key_id` | Current key | C major, G minor, etc. |
| `chord_id` | Current chord | Cmaj, G7, Amin, etc. |
| `role_id` | Musical function | hold, prep, change, cad |
| `head_id` | Melodic anchor | root, third, fifth, etc. |
| `groove_id` | Rhythmic feel | straight_8ths, swing, etc. |

A 64-beat piece of music is simply a sequence of 64 `BeatState` values.

### The 17 GTTM Features

For any transition `(state_t → state_t+1)`, the system computes a structural **energy** (lower = more musically natural). The 17 features are organized into 6 families:

1. **Meter** (4 features): Rhythmic position validity, boundary placement, strong beat bias
2. **Grouping** (4 features): Phrase/subgroup boundaries, downbeat alignment
3. **Harmonic** (4 features): Chord progressions, key relationships, cadential motion
4. **Prolongational Role** (2 features): Tension/relaxation structure
5. **Melodic Head** (2 features): Chord-tone anchoring, approach note resolution
6. **Groove** (2 features): Rhythmic feel consistency

---

## 4. The Codebase Architecture

### Directory Layout

```
musicGeneration/
├── aimusic/                    # Main package
│   ├── __init__.py             # Package docstring only
│   ├── decode.py               # EPIC 7: BeatState path → Score
│   ├── core/                   # Foundation layer
│   │   ├── config.py           # All frozen dataclass configs + validation
│   │   ├── core_types.py       # BeatState, NoteEvent, Score, Layer, Edge, etc.
│   │   ├── vocab.py            # TokenVocabulary with default construction
│   │   ├── rng.py              # Deterministic RNG (seedable, splittable)
│   │   └── diagnostics.py      # RunManifest, SBDiagnostics, etc.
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
│   ├── ml/                     # NEW: Machine Learning module
│   │   ├── midi_ingest.py      # Parse MIDI into beat-quantized grids
│   │   ├── annotate.py         # Convert beat grids to BeatState sequences
│   │   ├── dataset.py          # Build transition examples for training
│   │   ├── count_prior.py      # JAX count-based transition tables
│   │   ├── train.py            # End-to-end training pipeline
│   │   ├── bundle.py           # Save/load trained model bundles
│   │   ├── inference.py        # Load trained prior for generation
│   │   ├── cli.py              # ML training CLI
│   │   └── monitoring.py       # Optional ClearML experiment tracking
│   ├── render/                 # MIDI rendering
│   │   └── midi_render.py      # render_midi(), MPE/MTS support
│   └── app/                    # Application entry points
│       ├── cli.py              # Main CLI: generate, inspect, export
│       └── main.py             # EDO demo entry point
├── tests/                      # 261 tests across 30+ files
├── docs/                       # Documentation
├── wheels/                     # Private: design docs, research
├── outputs/                    # Generated MIDI files
├── pyproject.toml              # Build config, deps, pytest config
├── requirements.txt            # Dev dependencies
├── mypy.ini                    # Mypy configuration
├── .flake8                     # Flake8 config
└── .github/workflows/ci.yml   # CI: lint + typecheck + test
```

### Module Dependencies

```
core (config, core_types, vocab, rng, diagnostics)
  ├── theory (edo, tonal)
  ├── scoring (gttm_features, rhythm_features, priors)
  │     └── planning (candidates, graph)
  │           └── planning (sb)
  │                 └── planning (plans)
  ├── decode.py  ── depends on: core, theory
  ├── render/    ── depends on: theory (edo), core (config)
  └── ml/        ── depends on: core, theory, scoring
```

---

## 5. Module-by-Module Deep Dive

### 5.1 `aimusic/core/config.py` — Configuration Layer

This file defines ALL the configuration for the system using frozen dataclasses (immutable, validated at construction time). Key configs:

- **`EDOConfig`**: Tuning system parameters (`n=12` for standard, `n=19` for microtonal)
- **`StyleConfig`**: Musical vocabulary constraints (allowed meters, groove families, register ranges)
- **`PriorWeights`**: Balances data-driven priors vs. GTTM structural rules
- **`SBConfig`**: Schrödinger Bridge solver parameters (iterations, tolerance, pruning limits)
- **`DecodeConfig`**: Controls for sub-beat note-level decoder (densities, registers)
- **`PlanConfig`**: High-level generation controls (Method A vs B, sectioning)

**Why frozen?** Once built, configs cannot be mutated, preventing subtle bugs from config changes mid-pipeline.

### 5.2 `aimusic/core/core_types.py` — Core Data Types

Defines the fundamental data structures:

- **`BeatState`**: The 8-tuple representing one beat of music
- **`NoteEvent`**: A single note (pitch, velocity, start time, duration)
- **`Score`**: A collection of NoteEvents (the output of decoding)
- **`Layer`**: A collection of candidate BeatStates at a given time step
- **`Edge`**: A transition between two BeatStates with a log-weight
- **`EndpointDistribution`**: Probability distribution over a layer

### 5.3 `aimusic/core/vocab.py` — Token Vocabularies

Builds the discrete token dictionaries that map integer IDs to musical concepts:

| Vocabulary | Default Size | Content |
|------------|-------------|---------|
| `meters` | 3-4 | 4/4, 5/4, 7/4, 3/4 |
| `chords` | 48 | 4 qualities × 12 roots: Cmaj, Cmin, Cdim, Caug |
| `keys` | 12 | C major, G major, D major, ... (circle of fifths) |
| `roles` | 4 | hold, prep, change, cad |
| `heads` | 8 | rest, root, third, fifth, seventh, extension, upper/lower approach |
| `grooves` | 4-6 | straight_8ths, syncopated_16ths, swing_8ths, etc. |

### 5.4 `aimusic/theory/edo.py` — EDO Pitch Math

Handles all pitch calculations for any EDO system:

```python
edo = EDO(EDOConfig(n=12))
midi_note, pitch_bend = edo.to_midi(pitch_height)
# For 12-EDO: pitch_height 60 → MIDI note 60, pitch_bend 0
# For 19-EDO: pitch_height 60 → MIDI note 60, pitch_bend -17
```

### 5.5 `aimusic/theory/tonal.py` — Music Theory

Implements EDO-generic chord templates, tonal distance (Lerdahl's TPS basic space), circle-of-fifths proximity, and nearest root calculations.

### 5.6 `aimusic/scoring/gttm_features.py` — GTTM Feature Library

17 feature functions across 6 families, each computing how "musically sensible" a BeatState transition is. The features are weighted and summed into a single energy value.

### 5.7 `aimusic/planning/sb.py` — Schrödinger Bridge Solver

The mathematical heart of the system. Implements:

- **Problem construction**: Building the SB problem from a SparseGraph
- **IPF/Sinkhorn algorithm**: Iterative proportional fitting in log-space
- **Convergence tracking**: Monitoring when the solution stabilizes
- **Path extraction**: MAP (Viterbi-style) and sampling paths through the bridge

### 5.8 `aimusic/planning/plans.py` — Method A Orchestration

The top-level orchestrator that runs the entire pipeline:

```python
config = MethodARunConfig(total_beats=8, seed=42)
result = run_method_a(config)
# result.path = sequence of BeatStates
# result.score = decoded Score
# result.diagnostics = convergence info, layer sizes, etc.
```

### 5.9 `aimusic/decode.py` — BeatState to Score Decoder

Converts a BeatState path into a multi-track Score with four tracks:

1. **Bass**: Single-note lines anchoring chord roots
2. **Comping**: Chord voicings across 3-5 voices
3. **Lead**: Melody using head tokens to determine which chord tone to emphasize
4. **Drums**: Kick, snare, hi-hat patterns derived from meter and groove

### 5.10 `aimusic/render/midi_render.py` — MIDI Renderer

Converts a Score to a `.mid` file:

- **12-EDO**: Direct MIDI note numbers
- **Microtonal (19-EDO)**: MIDI notes + MPE pitch bend messages
- **MTS Support**: MIDI Tuning Standard SysEx bulk tuning dump

Supports both single-track and multi-track MIDI output.

### 5.11 `aimusic/ml/` — Machine Learning Module (NEW)

The newest addition — a JAX-based training pipeline for neural transition priors:

- **MIDI Ingestion**: Parse MIDI files into beat-quantized grids
- **Annotation**: Convert beat grids to BeatState sequences using heuristics
- **Dataset Building**: Create (prev, next) BeatState transition examples
- **Count Prior**: JAX bincount-based factorized transition tables
- **Training**: End-to-end training from MIDI corpus to saved bundle
- **Inference**: Load trained bundle as a NeuralPrior for generation

---

## 6. The Generation Pipeline — Step by Step

### 6.1 Configuration

```python
from aimusic.core.config import StyleConfig, DecodeConfig, SBConfig

# Style: what musical elements are allowed
style = StyleConfig(
    allowed_meters=("4/4", "5/4"),      # Time signatures
    groove_families=("straight",),       # Rhythmic feels
    bass_register=(28, 52),              # MIDI note range for bass
    comping_register=(45, 72),           # MIDI note range for chords
    lead_register=(60, 88),              # MIDI note range for melody
)

# SB: solver parameters
sb_config = SBConfig(
    horizon_t=64,                        # 64 beats
    max_iterations=200,                  # Max solver iterations
    tolerance=1e-6,                      # Convergence threshold
    k_max=64,                            # Max states per layer
    d_max=8,                             # Max outgoing edges per state
)
```

### 6.2 Endpoint Planning

The system generates start and end `BeatState` distributions:

- **Start (`pi0`)**: Downbeat, tonic key, tonic chord, "hold" role, root melodic head
- **End (`piT`)**: Downbeat, tonic key, tonic chord, "cad" role, root melodic head

Both are probability distributions, not single states — allowing the bridge to explore multiple valid configurations.

### 6.3 Graph Building

Starting from layer-0 states, each layer is expanded one step forward:

1. **Candidate generation**: For each state, generate all legal next states
2. **Edge scoring**: Each edge gets `log_weight = λ_data × logP_data + λ_gttm × E_GTTM`
3. **Pruning**: Keep only top `k_max` states and `d_max` edges per state
4. **Layer iteration**: Repeat until reaching horizon T

### 6.4 SB Solving

The solver uses IPF (Iterative Proportional Fitting) in log-space:

1. Initialize backward potentials ψ_T = 0
2. **Backward pass**: Propagate ψ_t backward using logsumexp
3. **Forward pass**: Compute φ_t from pi0 and propagate forward
4. **Update**: Recompute ψ_T from piT and forward potentials
5. **Convergence check**: If max change < tolerance, stop
6. Repeat until converged

### 6.5 Path Extraction

- **MAP**: Viterbi-style dynamic programming for single highest-probability path
- **Sampling**: Stochastic walk using conditioned edge probabilities

### 6.6 Decoding

The BeatState path is converted to a Score:

- Each beat becomes one or more NoteEvents per track
- **Bass**: Root notes on strong beats, passing tones on weak beats
- **Comping**: Chord voicings with voice leading
- **Lead**: Melody following head tokens (root, third, fifth, etc.)
- **Drums**: Kick on downbeats, snare on backbeats, hi-hats on subdivisions

---

## 7. Machine Learning Module (New)

The ML module adds the ability to train a **neural prior** from a MIDI corpus:

### 7.1 Training Pipeline

```
MIDI corpus → parse → annotate → transitions → JAX count tables → saved bundle
```

### 7.2 How It Works

1. **Parse MIDI**: Extract beat-quantized harmonic and drum activity
2. **Annotate**: Convert to BeatState sequences using vocabulary-aware heuristics
3. **Build transitions**: Create (prev_state, next_state) pairs
4. **Train**: Count transitions per stream using JAX bincount
5. **Save**: Bundle with manifest, vocabularies, and count tables

### 7.3 Using a Trained Prior

```bash
# Train from corpus
python -m aimusic.ml.cli train \
  --midi-dir ./corpus \
  --output ./artifacts/prior_v1 \
  --edo 12

# Generate using trained prior
python -m aimusic.app.cli generate \
  --beats 64 \
  --prior-bundle ./artifacts/prior_v1 \
  --out ./outputs
```

### 7.4 Bundle Layout

```
prior_v1/
├── manifest.json           # Model metadata
├── vocabularies.json       # StyleConfig + token tables
└── counts/                 # JAX count tables (Orbax checkpoint)
```

---

## 8. How to Run Everything

### 8.1 Setup (First Time)

```bash
# Clone the repository
git clone https://github.com/AlexKalll/musicGeneration.git
cd musicGeneration

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Linux/Mac)
source .venv/bin/activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"

# Install gradio for UI (optional)
pip install gradio
```

### 8.2 Basic Generation

```bash
# Generate 8 beats
python -m aimusic.app.cli generate --beats 8 --seed 42 --out ./outputs

# Generate 64 beats in 4/4 time
python -m aimusic.app.cli generate --beats 64 --seed 42 --meter 4/4 --out ./outputs

# Generate with specific groove
python -m aimusic.app.cli generate --beats 32 --groove-family straight --out ./outputs

# Generate microtonal (19-EDO)
python -m aimusic.app.cli generate --beats 16 --edo 19 --out ./outputs
```

### 8.3 Inspect Generated Music

```bash
# Inspect a manifest file
python -m aimusic.app.cli inspect ./outputs/<run_id>_manifest.json
```

### 8.4 Export to MIDI

```bash
# Export a score JSON to MIDI
python -m aimusic.app.cli export ./outputs/<run_id>_score.json --out ./output.mid
```

### 8.5 Programmatic API

```python
from aimusic.planning.plans import MethodARunConfig, run_method_a
from aimusic.decode import decode_path_to_score
from aimusic.render import render_midi
from aimusic.theory.edo import EDO, EDOConfig

# Configure and run
config = MethodARunConfig(total_beats=16, seed=42)
result = run_method_a(config)

# Decode to score
score = decode_path_to_score(
    result.path,
    vocabularies=result.vocabularies,
    edo=12,
    tempo_bpm=120.0,
)

# Render to MIDI
edo = EDO(EDOConfig(n=12))
render_midi(score, edo, "output.mid")

# Print diagnostics
print(f"Path length: {len(result.path)} beats")
print(f"Converged: {result.diagnostics.bridge_converged}")
print(f"Layer sizes: {result.diagnostics.graph_layer_sizes}")

# Print the path
for i, state in enumerate(result.path):
    print(f"  Beat {i}: {state.pretty(result.vocabularies)}")
```

---

## 9. All Commands Reference

### Development Commands

| Command | Description |
|---------|-------------|
| `python -m venv .venv` | Create virtual environment |
| `source .venv/bin/activate` | Activate venv (Linux/Mac) |
| `.venv\Scripts\activate` | Activate venv (Windows) |
| `pip install -e ".[dev]"` | Install project in dev mode |
| `pip install -e ".[ml]"` | Install with ML dependencies |
| `pip install -e ".[ml,dev]"` | Install with ML + dev dependencies |
| `pip install gradio` | Install UI dependencies |

### Testing Commands

| Command | Description |
|---------|-------------|
| `python -m pytest tests/ -q` | Run all tests (quiet mode) |
| `python -m pytest tests/ -v` | Run all tests (verbose) |
| `python -m pytest tests/test_plans.py -v` | Run specific test file |
| `python -m pytest tests/test_plans.py -v -k "test_name"` | Run specific test |
| `python -m pytest tests/ -x` | Stop on first failure |

### Code Quality Commands

| Command | Description |
|---------|-------------|
| `flake8 aimusic tests` | Lint code |
| `mypy aimusic/` | Type check source |
| `mypy tests/` | Type check tests |

### Generation Commands

| Command | Description |
|---------|-------------|
| `python -m aimusic.app.cli generate --beats 8 --seed 42` | Generate 8 beats |
| `python -m aimusic.app.cli generate --beats 64 --edo 12` | Generate 64 beats, 12-EDO |
| `python -m aimusic.app.cli generate --beats 16 --edo 19` | Generate 16 beats, 19-EDO |
| `python -m aimusic.app.cli generate --sample-path` | Use sampling instead of MAP |
| `python -m aimusic.app.cli inspect <manifest.json>` | Inspect diagnostics |
| `python -m aimusic.app.cli export <score.json>` | Export to MIDI |

### ML Training Commands

| Command | Description |
|---------|-------------|
| `python -m aimusic.ml.cli train --midi-dir ./corpus --output ./artifacts/prior_v1` | Train from MIDI corpus |
| `python -m aimusic.app.cli generate --prior-bundle ./artifacts/prior_v1` | Generate with trained prior |

### Git Commands

| Command | Description |
|---------|-------------|
| `git fetch --all` | Fetch all remotes |
| `git merge upstream/main` | Merge upstream changes |
| `git push origin main` | Push to origin |
| `git checkout -b feat/my-feature` | Create feature branch |
| `git add <files>` | Stage changes |
| `git commit -m "feat: description"` | Commit changes |
| `git push origin feat/my-feature` | Push feature branch |

---

## 10. Understanding the Outputs

### 10.1 Generated Files

When you run `generate`, three files are created:

1. **`<run_id>_score.json`**: The complete Score as JSON
   - Contains all NoteEvents with pitch, velocity, timing, and track info
   - Can be loaded back into the system for re-rendering

2. **`<run_id>.mid`**: The MIDI file
   - Standard MIDI format, can be opened in any DAW
   - Multi-track: bass, comping, lead, drums
   - Supports MPE for microtonal rendering

3. **`<run_id>_manifest.json`**: Run diagnostics
   - Configuration used
   - Structural statistics (key/chord/role/groove timelines)
   - SB solver health (convergence, iterations, entropy)
   - Tension curve visualization

### 10.2 Inspection Report

When you run `inspect`, you see:

```
=== Inspection Report for Run: <run_id> ===

--- Schrödinger Bridge Health ---
Status:      Converged (in 1 iterations)
Max Delta:   4.440892098500626e-16
Entropy:     1.3121 (Lower = More Confident)
Pruned dead: 202 nodes
Layer sizes: [1, 8, 59, 64, 64, 64, 64, 64, 1]

--- Key Timeline ---
    0.0 -> 1.0   : C
    1.0 -> 7.0   : F
    7.0 -> 8.0   : C

--- Chord Timeline ---
    0.0 -> 1.0   : Cmaj
    1.0 -> 2.0   : Cdim
    ...

--- Tension Arc ---
Beat 00.0: ####### (0.350)
Beat 01.0: ############# (0.650)
...
```

### 10.3 Understanding the Tension Arc

The tension arc shows how "tense" the music is at each beat:

- **Low tension (0.0-0.3)**: Stable, relaxed moments (hold role)
- **Medium tension (0.3-0.6)**: Preparing for change (prep role)
- **High tension (0.6-1.0)**: Active, changing moments (change/cad roles)

Good music typically follows a tension arc: start stable, build tension in the middle, resolve at the end.

---

## 11. Common Problems & Fixes

### Problem: "No module named 'gradio'"
**Fix**: `pip install gradio` or ignore tests that require it with `--ignore=tests/test_artifact_workflows.py`

### Problem: "SB solver doesn't converge"
**Fix**: Increase `max_iterations` or decrease `tolerance` in `SBConfig`

### Problem: "Pipeline output seems random"
**Fix**: Set `seed` in `MethodARunConfig` for reproducibility

### Problem: "pip install fails with Python 3.10"
**Fix**: Use Python 3.11+ as required by `pyproject.toml`

### Problem: "mypy shows errors in some modules"
**Fix**: Check `mypy.ini` — some modules may have `ignore_errors = True`

---

## 12. Next Steps for Contributors

### Quick Wins (1-2 days)
1. Fix Python environment compatibility
2. Add `__all__` exports to `__init__.py` files
3. Enable mypy on all modules
4. Expand flake8 rules

### Medium Impact (3-5 days)
5. ✅ CLI Entry Point (DONE)
6. ✅ Structured Logging (DONE)
7. Better test coverage for edge cases
8. Pipeline diagnostics enrichment

### High Impact (1-2 weeks)
9. Method B stub implementation
10. Integration demo notebook
11. Neural prior training improvements
12. Advanced MIDI rendering features

---

## Appendix: Key Design Decisions

1. **Immutable configs**: All config dataclasses use `frozen=True` with `__post_init__` validation. Once built, they cannot be mutated.

2. **Log-space everywhere**: The SB solver uses log-space exclusively to prevent numerical underflow on graphs with hundreds of states per layer.

3. **EDO-generic theory**: All music theory code is parameterized by `edo` (divisions per octave). No hard-coded 12-semitone assumptions.

4. **Sparse graph with pruning**: Full enumeration would produce combinatorial explosion. The `k_max`/`d_max` pruning limits state space.

5. **Deterministic by default**: The RNG system uses seedable splittable keys. Given the same seed, you get the same output.

6. **Prior protocol**: The `Prior` abstract base class defines a clean interface for scoring transitions, designed to accept a real neural model when one is trained.

7. **Bundle is the artifact of record**: Counts live in `counts/`, vocabulary in `vocabularies.json`, model identity in `manifest.json`.

---

*This document was generated on August 22, 2026, after pulling all upstream changes and analyzing the full codebase.*
