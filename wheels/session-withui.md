# Project codebase & UI module step-by-step analysis

**Session ID:** ses_10ca12a66ffeDOYrIEnbHbxMoh
**Created:** 6/23/2026, 10:25:39 AM
**Updated:** 6/23/2026, 10:30:21 AM

---

## User

anlyse this project codebase without any edits, especially how it works with the ui module step by step everything

---

## Assistant (Build · DeepSeek V4 Pro · 180.0s)

_Thinking:_

The user wants me to analyze the project codebase, especially focusing on how it works with the UI module, step by step. Let me start by exploring the project structure.

**Tool: task**

**Input:**
```json
{
  "description": "Analyze project structure",
  "prompt": "Explore the project at D:\\@icog_projects\\musicGeneration thoroughly. I need:\n\n1. The top-level directory structure\n2. All major directories and their purposes\n3. Key configuration files (package.json, tsconfig.json, etc.) and their contents\n4. Any UI-related directories and files\n5. How the UI module connects to the rest of the app (look for imports, exports, rendering, state management, routing)\n6. The main entry points\n\nBe very thorough - check package.json for scripts and dependencies, look at src/ structure, check for any UI components, pages, views, etc. Return ALL findings in detail.",
  "subagent_type": "explore"
}
```

**Output:**

<task id="ses_10ca10978ffeG0wZu5bPhUxx9j" state="completed">
<task_result>
Now I have a thorough picture of the entire project. Here is the complete report.

---

# Complete Project Exploration Report: `D:\@icog_projects\musicGeneration`

## 1. PROJECT SUMMARY

This is a **Python-based symbolic music generation system** that combines **GTTM (Generative Theory of Tonal Music)** structural energies with a **Schrodinger Bridge (SB)** inference engine to produce coherent, long-form musical compositions. The generated output is a multi-track **MIDI** file (with optional microtonal MPE rendering). The package is named `aimusic` and targets progressive rock / jazz fusion pieces of 5-15 minutes.

---

## 2. TOP-LEVEL DIRECTORY STRUCTURE

```
musicGeneration/
├── aimusic/              -- Main Python package (the entire system)
├── tests/                -- Unit test suite (19 test files)
├── venv/                 -- Python virtual environment
├── outputs/              -- Generated MIDI, score JSON, manifest, and WAV files
├── wheels/               -- Project documentation and design PDFs
├── .github/workflows/    -- CI pipeline (ci.yml)
├── .mypy_cache/          -- MyPy static analysis cache
├── .pytest_cache/        -- Pytest cache
├── .flake8               -- Flake8 linting configuration
├── .gitignore            -- Git ignore rules
├── mypy.ini              -- MyPy type-checker configuration
├── pyproject.toml        -- Build system and project metadata
├── requirements.txt      -- Python dependencies
├── readme.md             -- Project README with full architecture documentation
├── EVALUATION.md         -- Evaluation criteria and failure modes guide
├── epics_and_phases.md   -- Detailed EPIC/phase implementation plan
├── ui.py                 -- Gradio-based web UI (942 lines)
├── session-codebase1.md  -- Session notes
├── session-ses_123a.md   -- Session notes
```

---

## 3. KEY CONFIGURATION FILES

### 3.1 `pyproject.toml` (build system & project metadata)
```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "aimusic"
version = "0.1.0"
description = "Symbolic music generation with GTTM-inspired energies and Schrödinger bridge inference."
requires-python = ">=3.11"
dependencies = ["numpy"]

[tool.setuptools.packages.find]
include = ["aimusic*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
```
- Build backend: setuptools
- Min Python: 3.11
- Primary dependency: numpy
- Test framework: pytest (configured at `tests/`, file pattern `test_*.py`)

### 3.2 `requirements.txt`
```
flake8
mypy
numpy
mido          -- MIDI file read/write
pytest
```

### 3.3 `mypy.ini`
```ini
[mypy]
python_version = 3.11
ignore_missing_imports = True
warn_return_any = False
warn_unused_configs = True
files = aimusic, tests

[mypy-aimusic.scoring.priors.*,aimusic.scoring.gttm_features.*,...]
ignore_errors = True   # Some complex modules exempted during early dev
```

### 3.4 `.flake8`
```ini
[flake8]
select = F, E999       -- Only logic/syntax errors (no style)
exclude = .git,__pycache__
max-line-length = 120
```

### 3.5 `.github/workflows/ci.yml`
Three CI jobs on `ubuntu-latest` with Python 3.11:
1. **lint** -- `flake8 aimusic tests`
2. **typecheck** -- `mypy`
3. **tests** -- `python -m unittest discover -s tests -p "test_*.py"`

---

## 4. ALL MAJOR DIRECTORIES AND THEIR PURPOSES

### 4.1 `aimusic/` -- Main Python Package (root `__init__.py`: `"""aiMusic package."""`)

#### `aimusic/app/` -- Application Entry Points
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | `"""Application entrypoints."""` | 1 |
| `cli.py` | CLI with `generate`, `export`, `inspect` subcommands (argparse-based) | 336 |
| `main.py` | Primary entrypoint; delegates to `cli_main()`; also has `run_edo_demo()` | 74 |

#### `aimusic/core/` -- Shared Contracts and Configuration
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | `"""Core shared contracts and configuration."""` | 1 |
| `config.py` | All immutable `@dataclass(frozen=True)` config objects: `EDOConfig`, `StyleConfig`, `PriorWeights`, `NeuralPriorConfig`, `SBConfig`, `DecodeConfig`, `PlanConfig`. Also enums: `MicrotonalRendering`, `SBBackend`, `PlanMethod`, `SectioningStrategy`, `PriorFactorization`, `PlaceholderPriorMode`. Heavy validation in `__post_init__`. | 378 |
| `core_types.py` | Canonical types: `BeatState` (8-field beat-level state), `NoteEvent` (symbolic note), `Score` (immutable note collection), `Layer` (candidate states at a time index), `Edge` (transition), `EndpointDistribution`. All frozen, with serialization/pretty-print. | 406 |
| `rng.py` | JAX-style deterministic RNG: `RNGKey` (seed+stream), `random_unit`, `randint`, `choice`, `shuffle` | 97 |
| `vocab.py` | Token vocabularies (`TokenVocabulary[T]`) for meters, beat positions, boundaries, keys, chords, roles, heads, grooves. Includes `Vocabularies` composite type and `build_default_vocabularies()`. Defaults: 12-EDO, 4 meters (4/4, 3/4, 5/4, 7/4), 3 groove families (straight, syncopated, swing). | 416 |
| `diagnostics.py` | `RunManifest` (reproducible run capture), `SBDiagnostics` (convergence stats), `StructuralDiagnostics` (timelines), `TimelineEvent` | 101 |

#### `aimusic/theory/` -- Music Theory and EDO Math
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | `"""Theory and tuning helpers."""` | 1 |
| `edo.py` | `EDO` class: pitch_class, to_midi (12-EDO direct mapping, 19-EDO MPE with pitch bends), MTS placeholder | 68 |
| `tonal.py` | EDO-generic tonal system: interval helpers (fifth, fourth, third, second steps), chord templates (22 quality types), functional classification (tonic/dominant/subdominant/minor), Lerdahl's TPS `tonal_distance` and `basic_space_distance`, `nearest_roots`, `TonalSystem` wrapper class | 365 |

#### `aimusic/scoring/` -- Scoring, Priors, and Features
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | `"""Scoring, priors, and feature layers."""` | 1 |
| `gttm_features.py` | Full BeatState-centric GTTM feature library with **17 named features** across 6 families (meter, grouping, harmonic, prolongational_role, melodic_head, groove). Includes `FEATURE_REGISTRY`, weighted scoring, `calculate_gttm_score()` and `calculate_gttm_energy()`. Also has legacy `MusicalEvent`/`Group`/`TimeSpanNode`/`ProlongationalNode` prototype. | 877 |
| `priors.py` | Prior interfaces: `NullPrior` (neutral constant), `NeuralPrior` (wrapper with placeholder structured scoring), `BatchedPrior` protocol, `StructuralEventTokens`, `StructuralTokenSequence`, `PriorContext`, `PriorQuery`, `TokenizedPriorQuery`, `NeuralPriorManifest` (serializable model artifact), manifest save/load. Transition weight combination: `lambda_data * logp_data - lambda_gttm * Egttm`. | 735 |
| `rhythm_features.py` | Compatibility layer over `gttm_features.py`. Legacy wrappers: `transition_score`, `sequence_score`, `local_window_score`. | 101 |

#### `aimusic/planning/` -- Graph Building, SB Solver, and Plan Orchestration
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | `"""Planning, graph construction, and inference."""` | 1 |
| `candidates.py` | **Candidate generation**: proposes legal `BeatState` successors via nested iterative generator. Includes hard-gating rules (`apply_meter_constraints`, `apply_position_constraints`, `apply_role_constraints`, `apply_boundary_and_groove_constraints`), proposal functions for each token dimension, `get_valid_next_states()` with `d_max` cap. | 587 |
| `graph.py` | **Sparse graph builder**: `build_sparse_graph()` constructs a bounded layered graph from start to end layer. Implements `K_max` per-layer pruning, `D_max` per-source outdegree capping, heuristic distance-to-go pruning, endpoint-aware edge scoring. Returns `SparseGraph` with full `GraphDiagnostics`. | 466 |
| `sb.py` | **Schrodinger Bridge solver**: `SBProblem`, `SBSolution`, `SolvedBridge`, `BridgeMarginals`. Implements log-space forward/backward scaling (Sinkhorn) via `_NumpySBBackend` with sparse reduce_by_source/reduce_by_target. `solve_sb()` for iterative convergence, `map_bridge_path()` for Viterbi MAP extraction, `sample_bridge_path()` for stochastic sampling, `solved_bridge_from_solution()` to compute conditioned transitions. Extensive contract validation. | 1166 |
| `plans.py` | **Method A orchestration**: `run_method_a()` is the top-level pipeline: config -> endpoints -> graph -> SB -> path. Includes `MethodARunConfig`, endpoint distribution generators (`generate_start_endpoint_distribution`, `generate_end_endpoint_distribution`), section planning, endpoint choice (argmax or sample), softmax probability distribution, and `render_exact_bridge_demo()` for legacy compatibility. | 671 |

#### `aimusic/render/` -- MIDI Rendering
| File | Purpose | Lines |
|------|---------|-------|
| `__init__.py` | Exports: `render_midi`, `score_to_track_notes`, `summarize_midi`, etc. | 17 |
| `midi_render.py` | Full MIDI renderer: `render_midi()` accepts `Score` objects, converts to symbolic notes (`SymbolicNote`, `_TrackNote`), allocates channels (12-EDO: one channel per track; microtonal: MPE channel pooling), handles program changes, pitch bends, aftertouch, CC74 (timbre). Supports multi-track MIDI with conductor track and per-track instrument configs (`TrackInstrumentConfig`). `summarize_midi()` for inspection. | 488 |

#### `aimusic/decode.py` -- BeatState Path to Score Decoder
Single-file module (510 lines). Decodes a `BeatState` trajectory into a multi-track symbolic `Score` with four track generators:
- `generate_bass_events()` -- root/fifth anchoring, register control, approach tones
- `generate_comping_events()` -- chord voicings, voice-leading, groove-aligned sub-beat offsets
- `generate_lead_events()` -- melodic head anchoring, leap clamping, chord-tone resolution
- `generate_drum_events()` -- kick/snare/hat patterns, groove-family offsets, boundary emphasis

Includes `_cleanup_events()` for overlap resolution and `build_subbeat_grid()` for quantization.

### 4.2 `tests/` -- Test Suite (19 files)

| Test File | What It Tests |
|-----------|---------------|
| `test_app_main.py` | Application main entrypoint |
| `test_candidates.py` | Candidate proposal and gating rules |
| `test_config.py` | Config validation |
| `test_core_types.py` | BeatState, Score, Layer, Edge, NoteEvent |
| `test_decode.py` | Decoder (13 tests: head anchoring, register limits, voice leading, density, tension, cleanup) |
| `test_diagnostics.py` | Run manifests and diagnostics |
| `test_graph_batching.py` | Graph building batch behavior |
| `test_graph.py` | Sparse graph construction |
| `test_gttm_beatstate.py` | GTTM BeatState features |
| `test_gttm.py` | GTTM energy calculation |
| `test_midi_render.py` | MIDI rendering |
| `test_plans.py` | Method A orchestration |
| `test_priors.py` | Prior interfaces and scoring |
| `test_rhythm.py` | Legacy rhythm features |
| `test_rng.py` | RNG determinism |
| `test_sb.py` | Schrodinger Bridge solver |
| `test_tonal.py` | Tonal distance math |
| `test_vocab.py` | Vocabulary construction |

### 4.3 `wheels/` -- Design Documentation
Contains PDF design specs (`Software Design GTTM SB.pdf`, `gttm_sb_midi_edo_notes.pdf`, `AI Music Generation Dev Plan.pdf`), contribution guides, reporting guides, and session notes.

### 4.4 `outputs/` -- Generated Artifacts
Contains generated `.mid`, `_score.json`, `_manifest.json`, and `.wav` files from runs. Actual generated files have UUID-based run IDs.

---

## 5. UI-RELATED FILES AND ARCHITECTURE

### 5.1 The UI Module: `ui.py` (942 lines)

This is a **Gradio-based web interface** that wraps the entire generation pipeline in an interactive GUI.

**Key imports from the `aimusic` package:**
```python
from aimusic.app.cli import _build_structural_diagnostics, _json_ready
from aimusic.core.config import DecodeConfig, EDOConfig, MicrotonalRendering, StyleConfig
from aimusic.core.diagnostics import RunManifest, SBDiagnostics
from aimusic.core.vocab import DEFAULT_GROOVE_FAMILIES, DEFAULT_METER_SIGNATURES
from aimusic.decode import decode_path_to_score
from aimusic.planning.plans import MethodARunConfig, run_method_a
from aimusic.render import render_midi
from aimusic.render.midi_render import TrackInstrumentConfig
from aimusic.theory.edo import EDO
```

### 5.2 UI Component Tree (Gradio Blocks)

```
gr.Blocks(title="MIDI Generator")
├── gr.Markdown("# MIDI Generator")
├── gr.Row
│   ├── gr.Column (scale=1) -- Control Panel
│   │   ├── seed (Number)
│   │   ├── beats (Number)
│   │   ├── edo (Number)
│   │   ├── meter (Dropdown)
│   │   ├── groove_family (Dropdown)
│   │   ├── tempo_bpm (Number)
│   │   ├── sample_path (Checkbox)
│   │   ├── drum_density (Slider)
│   │   ├── bass_density (Slider)
│   │   ├── comping_density (Slider)
│   │   ├── lead_density (Slider)
│   │   ├── pitch_bend_range (Number)
│   │   ├── rendering_method (Dropdown)
│   │   ├── bass_program (Number)
│   │   ├── comping_program (Number)
│   │   ├── lead_program (Number)
│   │   ├── drum_track (Textbox)
│   │   └── Generate (Button, variant="primary")
│   └── gr.Column (scale=2) -- Output Panel
│       ├── status (Markdown)
│       ├── dashboard (HTML) -- embedded iframe playback dashboard
│       ├── gr.Row
│       │   ├── midi_download (DownloadButton or File)
│       │   ├── score_download (DownloadButton or File)
│       │   └── manifest_download (DownloadButton or File)
│       └── analysis (Markdown)
```

### 5.3 UI Event Flow

1. User clicks **"Generate"** button
2. `generate_button.click(fn=generate_music, inputs=[...18 params...], outputs=[dashboard, midi, score, manifest, analysis, status])`
3. `generate_music()` calls `_normalize_inputs()` -> `_generate_artifacts()`:
   - Creates `StyleConfig`, `DecodeConfig`, `MethodARunConfig`
   - Calls `run_method_a()` (the core Method A pipeline)
   - Calls `decode_path_to_score()` for multi-track score
   - Calls `render_midi()` for MIDI export
   - Writes score JSON, MIDI, and manifest to `outputs/`
4. `_convert_midi_to_wav()` tries fluidsynth -> timidity -> built-in preview synth
5. `_build_playback_dashboard()` creates an HTML `<iframe>` with inline CSS/JS audio player, note visualization, and chord timeline
6. Returns dashboard HTML, file paths, analysis markdown, and status

### 5.4 Audio Playback Dashboard (inline HTML/JS in ui.py)

The `_build_playback_dashboard()` function (lines 541-714) generates a self-contained HTML document injected as an `<iframe srcdoc="...">`. It includes:
- An `<audio>` element with base64-encoded WAV data
- JavaScript that synchronizes note display and chord labels with playback time
- A CSS-styled dark panel with grid layout
- Real-time visualization: current time, chord label, playing notes (as "chips"), progress bar

### 5.5 UI Launch
```python
if __name__ == "__main__":
    demo.queue()
    demo.launch(server_name="localhost", server_port=7860, inbrowser=True)
```
Default Gradio port 7860, opens in browser.

---

## 6. HOW THE UI CONNECTS TO THE REST OF THE APP

### Import/Export Map

```
ui.py
  │
  ├─ imports from aimusic.core.config
  │   └─ DecodeConfig, EDOConfig, MicrotonalRendering, StyleConfig
  │
  ├─ imports from aimusic.core.diagnostics
  │   └─ RunManifest, SBDiagnostics
  │
  ├─ imports from aimusic.core.vocab
  │   └─ DEFAULT_GROOVE_FAMILIES, DEFAULT_METER_SIGNATURES
  │
  ├─ imports from aimusic.decode
  │   └─ decode_path_to_score()
  │
  ├─ imports from aimusic.planning.plans
  │   └─ MethodARunConfig, run_method_a()
  │
  ├─ imports from aimusic.render
  │   └─ render_midi()
  │
  ├─ imports from aimusic.render.midi_render
  │   └─ TrackInstrumentConfig
  │
  ├─ imports from aimusic.theory.edo
  │   └─ EDO
  │
  └─ imports from aimusic.app.cli
      └─ _build_structural_diagnostics(), _json_ready()
```

### State Management
- **No global state** -- the UI uses pure functions and dataclasses.
- `GenerationParams` and `GeneratedArtifacts` are frozen dataclasses that flow through the pipeline.
- The generation pipeline (`run_method_a()`) is thread-safe and deterministic with a seed.

### Data Flow (UI Trigger)
```
UI Inputs (18 Gradio components)
  → _normalize_inputs() → GenerationParams (frozen dataclass)
  → _generate_artifacts() → GeneratedArtifacts (scores saved to disk)
  → _convert_midi_to_wav() → WAV file
  → _build_playback_dashboard() → HTML iframe string
  → _score_analysis() → Markdown string
  → Returns (dashboard, midi_path, score_path, manifest_path, analysis, status)
```

---

## 7. MAIN ENTRY POINTS

There are **three entry points** to this application:

### 7.1 CLI Entry Point: `aimusic/app/cli.py`
```bash
# Generate (Method A pipeline):
python -m aimusic.app.cli generate --seed 11 --beats 8 --meter 4/4 --groove-family straight --tempo-bpm 120 --out ./outputs

# Export existing score JSON to MIDI:
python -m aimusic.app.cli export ./outputs/example_score.json --out ./outputs/example.mid

# Inspect run manifest:
python -m aimusic.app.cli inspect ./outputs/example_manifest.json
```

Subcommands: `generate`, `export`, `inspect` (handled by `argparse` subparsers).

### 7.2 Programmatic API: `aimusic/app/main.py`
```python
from aimusic.app.cli import main as cli_main
# calls cli_main() which parses sys.argv
```

### 7.3 Web UI: `ui.py` (top-level)
```python
python ui.py
# Launches Gradio at http://localhost:7860
```

---

## 8. CONCEPTUAL PIPELINE (END-TO-END)

```
1. Config + Vocabularies + Priors
   → StyleConfig, DecodeConfig, SBConfig, MethodARunConfig
   → Token vocabularies (meters, keys, chords, roles, heads, grooves)
   → NullPrior or NeuralPrior

2. Endpoint Planning (Method A)
   → generate_start_endpoint_distribution() → pi0
   → generate_end_endpoint_distribution()   → piT
   → Choose start/end states (argmax or sample)

3. Sparse Graph Construction
   → build_sparse_graph(start_layer, end_layer, total_beats)
   → Iterative candidate generation with hard gating
   → Edge scoring: lambda_data * logp_data - lambda_gttm * Egttm
   → K_max per-layer pruning, D_max per-source outdegree

4. Schrödinger Bridge Inference
   → build_sb_problem(graph, pi0, piT)
   → solve_sb(problem) → SBSolution (log-space forward/backward potentials)
   → to_bridge() → SolvedBridge (conditioned transition probabilities)

5. Path Extraction
   → map_bridge_path(bridge) → MAP trajectory (tuple of BeatState)
   → or sample_bridge_path(bridge) → sampled trajectory

6. Decode to Score
   → decode_path_to_score(path) → Score (multi-track NoteEvent collection)
   → Individual track generators: drums, bass, comping, lead

7. MIDI Rendering
   → render_midi(score, EDO, output_path)
   → 12-EDO: direct channel-per-track mapping
   → N-EDO: MPE channel pooling with pitch bends

8. Diagnostics & Manifest
   → RunManifest captures seed, config, structural timelines, SB stats
   → Saved as _manifest.json alongside _score.json and .mid
```

---

## 9. DEPENDENCY GRAPH (MODULE IMPORT RELATIONSHIPS)

```
core.config ← (imported by almost everything)
core.core_types ← core, scoring, planning, render, decode
core.vocab ← core_types, config, scoring, planning, decode
core.rng ← planning
core.diagnostics ← planning, app

theory.edo ← config, render, plans
theory.tonal ← edol, scoring, decode, candidates, graph, plans

scoring.gttm_features ← core, vocab, config, tonal
scoring.priors ← core, config, gttm_features
scoring.rhythm_features ← gttm_features, vocab, core_types

planning.candidates ← core, vocab, config, scoring
planning.graph ← core, vocab, config, scoring, candidates, tonal
planning.sb ← core, config, graph, rng
planning.plans ← core, config, vocab, decode, graph, sb, scoring, edol, tonal

render.midi_render ← core, config, edol
decode ← core, config, vocab, tonal

app.cli ← core, diagnostics, decode, planning, render, edol
app.main ← cli, core, theory

ui.py ← core, diagnostics, vocab, decode, planning, render, edol
```

---

## 10. IMPLEMENTATION STATUS

Per `epics_and_phases.md` and `readme.md`:
- **EPICs 1-9: COMPLETE** (core model, GTTM energies, priors, candidate generation, graph building, SB solver, Method A, decoder, MIDI renderer, CLI/diagnostics)
- **EPIC 10: IN PROGRESS** (Method B, section-wise SB, neural prior integration, long-form scaling)
- **Remaining tasks:** Method B (start -> middle -> return), section-wise SB with soft stitching, external neural prior integration, performance optimization for 5-15 minute forms

---

## 11. FILE SIZE SUMMARY

| File | Lines |
|------|-------|
| `ui.py` | 942 |
| `aimusic/planning/sb.py` | 1,166 |
| `aimusic/scoring/gttm_features.py` | 877 |
| `aimusic/scoring/priors.py` | 735 |
| `aimusic/planning/plans.py` | 671 |
| `aimusic/planning/candidates.py` | 587 |
| `aimusic/decode.py` | 510 |
| `aimusic/render/midi_render.py` | 488 |
| `aimusic/planning/graph.py` | 466 |
| `aimusic/readme.md` | 412 |
| `aimusic/core/vocab.py` | 416 |
| `aimusic/core/core_types.py` | 406 |
| `aimusic/core/config.py` | 378 |
| `aimusic/theory/tonal.py` | 365 |
| `aimusic/app/cli.py` | 336 |
| **Total** | **~10,000+ lines of Python** |

All paths are absolute under `D:\@icog_projects\musicGeneration\`.
</task_result>
</task>


---

## Assistant (Build · DeepSeek V4 Pro · 5.0s)

_Thinking:_

The exploration agent has provided an excellent comprehensive overview. Now let me read the actual UI file to understand the step-by-step interaction between the UI and the rest of the system. Let me also read a few key files to understand the pipeline in more detail.

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\ui.py"
}
```


---

## Assistant (Build · DeepSeek V4 Pro · 8.0s)

_Thinking:_

Now let me read a few key files to understand the full pipeline: the plans.py (run_method_a), the decode.py, and the graph.py and sb.py to understand the core inference pipeline.

Now let me read the key pipeline modules to trace the full execution flow:

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\planning\\plans.py",
  "offset": 1,
  "limit": 100
}
```

---

## Assistant (Build · DeepSeek V4 Pro · 67.9s)

_Thinking:_

Now I have a thorough understanding of the entire codebase. Let me compose the full step-by-step analysis of how the UI module works with the rest of the project.

Here is the complete step-by-step analysis of how `ui.py` works with the rest of the codebase:

---

## Architecture Overview

The project is a **symbolic music generation system** combining **GTTM (Generative Theory of Tonal Music)** structural energies with a **Schrodinger Bridge (SB)** inference engine. The UI (`ui.py`, 942 lines) is a **Gradio web interface** that wraps the entire pipeline.

---

## STEP-BY-STEP: UI Trigger to MIDI Output

### Step 1 — UI Component Tree (Gradio Blocks)

```
ui.py:838-896
```

The UI renders a Gradio layout with 18 input widgets:
- **seed** (int), **beats** (int), **edo** (int), **meter** (dropdown), **groove_family** (dropdown), **tempo_bpm** (float), **sample_path** (checkbox)
- 4 density sliders: **drum_density**, **bass_density**, **comping_density**, **lead_density**
- **pitch_bend_range** (int), **rendering_method** (dropdown), 3 program selectors (bass/comping/lead), **drum_track** (textbox)

Output components: an HTML **dashboard** (inline audio player with visualization), 3 download buttons (MIDI, score JSON, manifest JSON), an **analysis** markdown panel, and a **status** line.

### Step 2 — User Clicks "Generate"

```
ui.py:907-937
```

`generate_button.click(...)` calls `generate_music()` passing all 18 inputs. The function:

### Step 3 — Input Normalization

```
ui.py:136-190 (_normalize_inputs)
```

- **Type coercion helpers** (`_as_int`, `_as_positive_float`, `_as_unit_float`) validate every input
- Rendering method is validated against the `MicrotonalRendering` enum (`MPE` or `MTS`)
- Returns a frozen `GenerationParams` dataclass — an immutable snapshot of all parameters

### Step 4 — Artifact Generation (the core pipeline)

```
ui.py:212-292 (_generate_artifacts)
```

This constructs three config objects from `GenerationParams`:

```python
StyleConfig(allowed_meters=..., groove_families=...)    # from aimusic.core.config
DecodeConfig(drum_density, bass_density, comping_density, lead_density)
MethodARunConfig(total_beats, seed, use_sampling, style_config, decode_config, edo)
```

Then calls the primary orchestration function:

```python
plan_result = run_method_a(run_config)    # aimusic.planning.plans:539
```

### Step 5 — `run_method_a()`: The Full Planning Pipeline

```
aimusic/planning/plans.py:539-621
```

This is the heart of the system. It performs these sub-steps:

#### 5a. Vocabulary Resolution
```
plans.py:546-548
```
Builds or fetches the `Vocabularies` — token vocabularies for meters, keys, chords, roles, melodic heads, and groove families. Defaults use 12-EDO, 4 meters (4/4, 3/4, 5/4, 7/4), and 3 groove families (straight, syncopated, swing). (`aimusic/core/vocab.py:416 lines`)

#### 5b. RNG Key Splitting
```
plans.py:549
```
A JAX-style deterministic RNG (`aimusic/core/rng.py`) is split into 3 keys — one each for endpoint selection, graph building, and bridge path extraction. All subsequent randomness flows from the user's seed.

#### 5c. Endpoint Planning
```
plans.py:550-555  ->  plans.py:509-536 (generate_method_a_endpoints)
```
This generates two **endpoint distributions**:

- **`pi0`** (start distribution at time 0): enumerates possible starting `BeatState`s by combining legal meter × beat_positions × keys × chords × roles × heads × grooves. Scores each candidate by boundary level, key-tonic anchoring, and structural weights, then applies softmax with temperature. (`plans.py:406-471`)
  
- **`piT`** (end distribution at time `total_beats`): same process but for the final timestep, with different role preferences (prefers cadential/change roles).

Then **chooses** a start and end state:
- If `sample_path=True` (the checkbox): randomly samples from the softmax distribution
- If `sample_path=False` (default): takes the **argmax** (highest-probability state)

Returns `MethodAEndpoints` containing the two `EndpointChoice`s.

#### 5d. Sparse Graph Construction
```
plans.py:564-576  ->  aimusic/planning/graph.py:258-466 (build_sparse_graph)
```

This builds a **layered graph** of `BeatState` transitions from time 0 to `total_beats`:

1. **Per layer** (for each beat step):
   - For every source state in the current layer, calls `get_valid_next_states()` (`aimusic/planning/candidates.py`) which:
     - Iterates over all combinatorially-valid successors
     - Applies **hard-gating rules** (meter constraints, position constraints, role transition legality, boundary/groove constraints)
     - Caps proposals at `d_max` per source state
   - Deduplicates candidates, evaluates prior log-probabilities via `calculate_transition_log_weights()` (`aimusic/scoring/priors.py`)
   - Combines prior log-probs with GTTM energy penalties: `score = lambda_data * logp_data - lambda_gttm * Egttm`
   - Applies **K_max pruning**: keeps only top-K states per layer, using a distance-to-go heuristic (`_estimate_endpoint_distance` at `graph.py:54`)
   - Applies **D_max outdegree capping**: keeps only top-D edges per source state

2. Returns a `SparseGraph` containing:
   - `layers`: tuple of `Layer` objects (each a list of `BeatState`s at a time index)
   - `edges_by_time`: tuple of `Edge` tuples (each with source, target, log_weight)
   - `diagnostics`: layer sizes, rejections, pruned states

#### 5e. Schrodinger Bridge Problem Setup
```
plans.py:584  ->  aimusic/planning/sb.py (build_sb_problem)
```

Wraps the graph + endpoint distributions into an `SBProblem` dataclass with diagnostics (layer sizes, edge counts, support sizes).

#### 5f. SB Solver (Iterative Sinkhorn Scaling)
```
plans.py:585  ->  aimusic/planning/sb.py (solve_sb)
```

Runs **log-space forward/backward Sinkhorn scaling** to find the Schrodinger bridge — the optimal transport plan between `pi0` and `piT` through the graph:

- Maintains forward potentials `log_f` and backward potentials `log_b` per node
- At each iteration: forward pass propagates from `pi0`, backward pass from `piT`
- Checks convergence via max delta between successive node masses
- Uses a `_NumpySBBackend` with sparse matrix operations for efficiency

Returns an `SBSolution` with convergence trace, forward/backward potentials, and node marginals.

#### 5g. Bridge Construction
```
plans.py:586  ->  solution.to_bridge()
```

Converts the solved potentials into a `SolvedBridge` — conditioned transition probabilities for every edge in the graph.

#### 5h. Path Extraction
```
plans.py:588-594
```

Two modes:
- **MAP (argmax)**: `map_bridge_path(bridge)` — greedily selects the highest-probability edge at each step, returns the `BeatState` trajectory and its log-score.
- **Sample**: `sample_bridge_path(bridge, key)` — stochastically samples from the conditioned transition distribution.

The result `path` is a `Tuple[BeatState, ...]` — one state per beat.

### Step 6 — Decoding: BeatState Path → Multi-Track Score

Back in `ui.py` (`_generate_artifacts`, line 233):

```python
score = decode_path_to_score(
    plan_result.path,
    decode_config=decode_config,
    vocabularies=plan_result.vocabularies,
    edo=params.edo,
    tempo_bpm=params.tempo_bpm,
)
```

This calls into `aimusic/decode.py` which runs **four parallel track generators**:

| Generator | Function | What it does |
|-----------|----------|--------------|
| **Drums** | `generate_drum_events()` | Kick/snare/hat patterns aligned to groove family offsets, boundary emphasis |
| **Bass** | `generate_bass_events()` | Root/fifth anchoring, register control, approach tones |
| **Comping** | `generate_comping_events()` | Chord voicings with voice-leading, groove-aligned sub-beat offsets, triad/7th voicings |
| **Lead** | `generate_lead_events()` | Melodic head anchoring (root/third/fifth/seventh/approach), leap clamping, chord-tone resolution |

Each generator:
1. Iterates over the `BeatState` path
2. Checks `_should_emit()` — a deterministic pseudo-random gate using density + tension + beat strength
3. Computes pitch from chord structure, head label, and register constraints
4. Assigns velocity and expression from tension level
5. Post-processing: `_cleanup_events()` resolves overlapping notes per voice, truncating earlier notes to avoid collision

Returns a `Score` object — an immutable collection of `NoteEvent`s with fields: `ton` (tick-on), `toff` (tick-off), `h` (pitch height), `v` (velocity), `e` (expression), `track` (name).

### Step 7 — Structural Diagnostics & Manifest

```python
structural_stats = _build_structural_diagnostics(plan_result.path, plan_result.vocabularies)
manifest = RunManifest(seed=..., config_dump=..., structural_stats=..., sb_stats=...)
```

Builds a `RunManifest` (`aimusic/core/diagnostics.py`) capturing everything: seed, config, SB convergence stats (iterations, max delta, residual history), chord/key timelines, boundary events — all JSON-serializable for reproducibility.

### Step 8 — MIDI Rendering

```python
render_midi(score, EDO(...), str(midi_path), track_instruments=track_instruments)
```

Calls `aimusic/render/midi_render.py:488 lines`:

1. **Track assignment**: Converts `_TrackNote`s from the Score; assigns instrument programs from UI config or defaults (bass=33, comping=4, lead=81, drums=ch.9)
2. **EDO handling**:
   - **12-EDO**: direct MIDI note numbers, one channel per track
   - **N-EDO (microtonal)**: MPE channel pooling — maps pitch classes to MIDI notes with per-note pitch bend for microtonal accuracy
3. **MPE messages**: pitch bend, aftertouch, CC74 (timbre/brightness) per note when in MPE mode
4. Writes a multi-track Type 1 MIDI file via `mido`

### Step 9 — WAV Conversion

```python
converter = _convert_midi_to_wav(artifacts.midi_path, artifacts.wav_path)
```

Tries three approaches in order (`ui.py:438-488`):
1. **fluidsynth** — if `FluidR3_GM.sf2` soundfont exists at `/usr/share/sounds/sf2/`
2. **timidity** — if installed
3. **Built-in preview synth** — crude sine-wave + noise synthesis (`_render_midi_preview_wav`, `ui.py:400-435`) as a fallback

### Step 10 — Playback Dashboard (HTML/JS iframe)

```python
dashboard = _build_playback_dashboard(artifacts.wav_path, artifacts.score_path, artifacts.manifest_path)
```

Generates a self-contained HTML iframe (`ui.py:541-714`) containing:
- An `<audio>` element with **base64-encoded WAV** data
- JavaScript that reads note events and chord timelines from the embedded JSON payload
- **Real-time visualization**: current time, current chord label, active notes as colored chips (with track name), progress bar
- Updates at 100ms intervals during playback

### Step 11 — Analysis Output

```python
analysis = _score_analysis(artifacts.score_path, artifacts.manifest_path)
```

Produces a Markdown summary (`ui.py:717-745`): tempo, meter, track count, total duration (seconds + beats), per-track note count table.

### Step 12 — Return to Gradio UI

```python
return (dashboard, midi_path, score_path, manifest_path, analysis, status_message)
```

The 6 outputs map to Gradio output components, rendering the interactive dashboard, enabling file downloads, and displaying analysis.

---

## Data Flow Diagram

```
User Input (18 Gradio widgets)
  │
  ▼
GenerationParams (frozen dataclass, ui.py:47-65)
  │
  ├─► StyleConfig, DecodeConfig, MethodARunConfig
  │       │
  │       ▼
  │   run_method_a()  ────────────────────────────────────────┐
  │       │                                                   │
  │       ├─► Vocabularies (core/vocab.py)                    │
  │       ├─► RNGKey split (core/rng.py)                      │
  │       ├─► Endpoint distributions π₀, π_T                  │
  │       │     └─► BeatState enumeration + softmax scoring   │
  │       ├─► build_sparse_graph()                            │
  │       │     └─► candidates.py: legal successors           │
  │       │         gttm_features.py: energy scoring           │
  │       │         graph.py: K_max + D_max pruning            │
  │       ├─► build_sb_problem()                              │
  │       ├─► solve_sb() (Sinkhorn scaling)                   │
  │       ├─► to_bridge() → conditioned transitions            │
  │       └─► map/sample_bridge_path() → BeatState[]          │
  │                                                           │
  ▼                                                           │
decode_path_to_score()  ◄── BeatState[]  ─────────────────────┘
  │
  ├─► generate_drum_events()
  ├─► generate_bass_events()
  ├─► generate_comping_events()
  ├─► generate_lead_events()
  ├─► _cleanup_events()
  │
  ▼
Score (immutable NoteEvent[] collection)
  │
  ├─► render_midi() → .mid file (mido)
  │       └─► 12-EDO: direct | N-EDO: MPE pitch bends
  │
  ├─► _convert_midi_to_wav() → .wav
  │       └─► fluidsynth > timidity > built-in synth
  │
  ├─► _build_playback_dashboard() → HTML iframe
  │       └─► Base64 WAV + inline JS audio player
  │
  ├─► _score_analysis() → Markdown stats
  │
  └─► RunManifest → _manifest.json
```

## Key Architectural Patterns

- **Frozen dataclasses everywhere**: `GenerationParams`, `GeneratedArtifacts`, `MethodARunConfig`, `MethodAPlanResult`, `Score`, `BeatState`, `Edge`, `Layer`, `SparseGraph`, `SBProblem`, `SBSolution` — all immutable by convention for thread safety and reproducibility
- **Deterministic PRNG**: JAX-style `RNGKey` split pattern (`core/rng.py`) — seed produces identical results across runs
- **Contract validation**: heavy `__post_init__` checks in all config/type dataclasses (`core/config.py:378 lines`, `core/core_types.py:406 lines`)
- **Separate test suite**: 19 test files in `tests/` covering every module, runnable via `python -m unittest discover -s tests -p "test_*.py"`
- **Three entry points**: CLI (`aimusic/app/cli.py`), programmatic API (`aimusic/app/main.py`), web UI (`ui.py`)

---

