# In-depth analysis of musicGeneration project

**Session ID:** ses_123a1cdaeffeWx0j5k1bzAgzsR
**Created:** 6/18/2026, 11:13:41 PM
**Updated:** 6/18/2026, 11:18:45 PM

---

## User

I just cloned this GitHub project and I want to understand it completely from scratch.



Act as a senior software engineer, technical mentor, and project architect. Explain this project in a structured way so that I can understand it deeply and also explain it later to both technical and non-technical people.



Project details:

- GitHub repository: origin  git@github-AlexKalll:AlexKalll/musicGeneration.git (fetch)

origin  git@github-AlexKalll:AlexKalll/musicGeneration.git (push)

upstream        git@github-AlexKalll:iCog-Labs-Dev/musicGeneration.git (fetch)

upstream        git@github-AlexKalll:iCog-Labs-Dev/musicGeneration.git (push) 

- My current level: Undergraduate Computer Science student





Analyze the project and explain the following:



1. Project Overview (Non-technical explanation)

- What problem does this project solve?

- Why was this project created?

- Who are the users/customers?

- Explain it like I am presenting it to a non-technical person.

- Give a simple real-world analogy.



2. Project Purpose and Vision

- What is the main goal of this project?

- What makes it useful or different?

- What are the main features?

- What would happen if this project did not exist?



3. Technology Stack Analysis

Explain every technology used:

- Programming languages

- Frameworks

- Libraries

- Databases

- APIs

- Cloud services

- Development tools



For each:

- Why was it chosen?

- What role does it play?

- How does it interact with other technologies?



4. System Architecture

Explain the complete architecture:

- High-level system design

- Frontend architecture (if applicable)

- Backend architecture (if applicable)

- Database architecture

- Data flow

- Communication between components



Provide:

- A simple architecture diagram description

- Explain the request/response lifecycle

- Explain what happens from user action → final output



5. Repository Structure Deep Dive

Analyze the folder and file structure:



For every important folder:

- Purpose

- Why it exists

- Important files inside

- How files are connected



Explain:

- Entry points

- Configuration files

- Core modules

- Business logic

- Utilities

- Tests

- Documentation



6. Codebase Understanding

Identify:

- Most important files

- Core functions/classes

- Main execution flow

- Important algorithms

- Design patterns used

- Coding practices followed



Explain the code flow step-by-step.



7. Installation and Development Workflow

Explain:

- How to run the project locally

- Environment setup

- Dependencies

- Required variables/configurations

- Development commands

- Build process

- Testing process



8. Features Breakdown

For each major feature:

- What does it do?

- How is it implemented?

- Which files are involved?

- How does data move?



9. Database Understanding (if applicable)

Explain:

- Database type

- Schema design

- Tables/collections

- Relationships

- Queries

- Data lifecycle



10. API Understanding (if applicable)

Explain:

- Available APIs

- Endpoints

- Request format

- Response format

- Authentication

- API flow



11. Security Analysis

Explain:

- Authentication

- Authorization

- Data protection

- Potential vulnerabilities

- Security best practices



12. Performance Analysis

Explain:

- Current performance considerations

- Possible bottlenecks

- Scalability challenges

- Optimization opportunities



13. Explain the Project Like I Am Presenting It

Create:

A) 2-minute explanation for a non-technical audience



B) 5-minute explanation for a technical interview



C) 15-minute detailed engineering presentation



14. Learning Roadmap

Based on this project:

- What concepts should I learn?

- What technologies should I master?

- What parts are beginner/intermediate/advanced?



15. Final Summary

Give:

- Project purpose

- Architecture summary

- Key technologies

- Main challenges

- My understanding checklist



Do not just summarize the README. Analyze the actual project structure and codebase. 

---

## Assistant (Build · DeepSeek V4 Pro · 182.4s)

_Thinking:_

The user wants a comprehensive analysis of a music generation project. Let me start by exploring the repository structure to understand what's in it before providing any analysis.

Let me begin by examining the top-level directory structure and key files.

**Tool: task**

**Input:**
```json
{
  "description": "Explore repo structure deeply",
  "prompt": "Explore the entire repository at D:\\@icog_projects\\musicGeneration thoroughly.\n\n1. List the top-level directory structure (all files and folders)\n2. Find and read these key files if they exist: README.md, package.json, requirements.txt, setup.py, pyproject.toml, Cargo.toml, Makefile, docker-compose.yml, .env.example, .gitignore, AGENTS.md\n3. Identify the project type (web app, CLI tool, library, etc.)\n4. List all source code directories and their contents\n5. Find all configuration files\n6. Check for any database models or schemas\n7. Check for any API definitions or routes\n8. Look at git log for recent commits\n\nReturn EVERYTHING you find in detail - file paths, key content excerpts, structure overview. Be very thorough.",
  "subagent_type": "explore"
}
```

**Output:**
```
<task id="ses_123a19a7dffeDPQQ6WLyal8O0I" state="completed">
<task_result>
I now have a thorough picture of the entire repository. Here is my complete report:

---

# Repository Exploration Report: `D:\@icog_projects\musicGeneration`

---

## 1. PROJECT IDENTIFICATION

**Project Name:** `aimusic` (v0.1.0)
**Type:** Python library / CLI tool for symbolic music generation
**Description:** A modular system that generates long-form, EDO-generic symbolic music (MIDI) using GTTM-inspired structural energies and Schrödinger Bridge inference. Targets progressive rock/jazz fusion compositions of 5-15 minutes.

**GitHub:** `https://github.com/iCog-Labs-Dev/musicGeneration`
**Current Branch:** `feat/logging` (based on commit `c909cd4`)
**Main Branch:** `main` (at commit `3e3087b`)

---

## 2. TOP-LEVEL DIRECTORY STRUCTURE

```
D:\@icog_projects\musicGeneration\
├── .flate8              # Flake8 lint configuration
├── .git/                # Git repository data
├── .github/             # GitHub CI workflows
│   └── workflows/
│       └── ci.yml       # CI pipeline (lint, typecheck, tests)
├── .gitignore           # Git ignore rules
├── aimusic/             # Main Python package (source code)
│   ├── __init__.py
│   ├── app/             # CLI entrypoints
│   ├── core/            # Configs, types, vocab, RNG, diagnostics
│   ├── decode.py        # BeatState -> Score decoder
│   ├── planning/        # Candidates, graph, plans, schrödinger bridge
│   ├── render/          # MIDI rendering
│   ├── scoring/         # GTTM features, priors, rhythm
│   └── theory/          # EDO math, tonal system
├── epics_and_phases.md  # Detailed implementation roadmap
├── EVALUATION.md        # Pipeline evaluation & failure mode docs
├── mypy.ini             # Mypy type checking config
├── outputs/             # Generated output files (MIDI, JSON, manifests)
├── pyproject.toml       # Python project config (setuptools, pytest)
├── readme.md            # Main project README
├── requirements.txt     # Python dependencies
├── tests/               # Test suite (19 test files)
├── venv/                # Python virtual environment
└── wheels/              # Wheel artifacts
```

---

## 3. KEY CONFIGURATION FILES

### `pyproject.toml` (`D:\@icog_projects\musicGeneration\pyproject.toml`)
- Build system: `setuptools>=68`
- Package name: `aimusic` (v0.1.0)
- Requires Python `>=3.11`
- Primary dependency: `numpy`
- Test path: `tests/`, test pattern: `test_*.py`

### `requirements.txt` (`D:\@icog_projects\musicGeneration\requirements.txt`)
```
flake8
mypy
numpy
mido
pytest
```

### `.flake8` (`D:\@icog_projects\musicGeneration\.flake8`)
- Only checks logic/syntax errors (`F`, `E999`)
- Max line length: 120
- Excludes: `.git`, `__pycache__`

### `mypy.ini` (`D:\@icog_projects\musicGeneration\mypy.ini`)
- Python version: 3.11
- Ignores missing imports
- Ignores errors in early-development modules (`priors`, `gttm_features`, `vocab`, `core_types`)

### `.gitignore` (`D:\@icog_projects\musicGeneration\.gitignore`)
Standard Python `.gitignore` covering bytecode, virtualenvs, IDE files, build artifacts, etc.

### `.github/workflows/ci.yml` (`D:\@icog_projects\musicGeneration\.github\workflows\ci.yml`)
Three CI jobs on push/PR to `main`:
- **lint**: `flake8 aimusic tests`
- **typecheck**: `mypy` (global)
- **tests**: `python -m unittest discover -s tests -p "test_*.py"`

---

## 4. SOURCE CODE DIRECTORY (`aimusic/`)

### 4.1 `aimusic/__init__.py`
Configures root logging at INFO level with format `"%(levelname)s: %(name)s %(message)s"`.

### 4.2 `aimusic/core/` — Core Domain Model & Configuration

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 1 | Package docstring |
| `config.py` | 378 | 7 frozen dataclasses: `EDOConfig`, `StyleConfig`, `PriorWeights`, `NeuralPriorConfig`, `SBConfig`, `DecodeConfig`, `PlanConfig`. Plus 5 enums: `MicrotonalRendering`, `SBBackend`, `PlanMethod`, `SectioningStrategy`, `PriorFactorization`, `PlaceholderPriorMode`. All with rigorous `__post_init__` validation. |
| `core_types.py` | 406 | 5 canonical frozen dataclasses: `BeatState` (8 fields), `NoteEvent` (6 fields), `Score` (note_events, ticks_per_beat, tempo_bpm), `Layer` (time_index, states), `Edge` (time_index, source, target, log_weight), `EndpointDistribution`. Includes serialization (`to_dict`), pretty-printing, and semantic validation. |
| `diagnostics.py` | 101 | `StructuralDiagnostics`, `SBDiagnostics`, `RunManifest` dataclasses for pipeline introspection. Tension curve computation. |
| `rng.py` | 97 | `RNGKey` — immutable, splittable random key (JAX-inspired explicit threading). `mix64` hashing, `random_unit`, `randint`, `choice`, `shuffle` helpers. |
| `vocab.py` | 416 | 8 token types (`MeterToken`, `BeatPositionToken`, `BoundaryToken`, `KeyToken`, `ChordToken`, `RoleToken`, `HeadToken`, `GrooveToken`), generic `TokenVocabulary`, `Vocabularies` container, and `build_default_vocabularies()`. Supports 12-EDO and 19-EDO extension. |

### 4.3 `aimusic/theory/` — Music Theory (EDO & Tonal)

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 1 | Package docstring |
| `edo.py` | 68 | `EDO` class wrapping `EDOConfig`. `pitch_class()` (mod N), `to_midi()` — returns `(note, pitch_bend)` for 12-EDO direct mapping and N-EDO MPE microtonal rendering. |
| `tonal.py` | 365 | EDO-generic interval helpers (`get_fifth_steps`, `pc`, etc.). Chord templates for 20+ qualities (maj, min, 7, dim, maj7, m7, sus4, 7b9, 7#11, etc.). Functional classifiers (`is_dominant`, `is_tonic_family`, etc.). Lerdahl's **Tonal Pitch Space** implementation: `tonal_distance()` (circle-of-fifths), `basic_space_distance()` (j+k with 3-level hierarchical space), `nearest_roots()`. LRU-cached. `TonalSystem` OO wrapper class. |

### 4.4 `aimusic/scoring/` — Scoring & Priors

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 1 | Package docstring |
| `gttm_features.py` | 877 | **EPIC 2** BeatState-centric GTTM energy library. 17 registered features across 6 families: `meter` (4 features), `grouping` (3 features), `harmonic` (4 features), `prolongational_role` (2 features), `melodic_head` (2 features), `groove` (2 features). Legacy prototype code (`MusicalEvent`, `Group`, `TimeSpanNode`, `ProlongationalNode`) for reduction-structure tests. `FEATURE_REGISTRY`, `calculate_gttm_energy()`, `calculate_gttm_score()`, `transition_feature_vector()`. |
| `priors.py` | 735 | **EPIC 3** Prior interfaces. `Prior` (Protocol), `BatchedPrior`, `NeuralPriorModel` protocols. `NullPrior` (returns constant 0.0). `NeuralPrior` with structured placeholder scoring and external model seam. `StructuralEventTokens` (factorized token IDs), `StructuralTokenSequence`, `PriorContext`, `PriorQuery`, `TokenizedPriorQuery`. `NeuralPriorManifest` with JSON save/load. `calculate_transition_log_weight()` — combines data prior + GTTM energy into edge weight: `lambda_data * logp_data - lambda_gttm * Egttm`. |
| `rhythm_features.py` | 101 | Compatibility facade: wraps canonical `gttm_features` helpers for legacy rhythm tests (`transition_score`, `sequence_score`, `local_window_score`). |

### 4.5 `aimusic/planning/` — Planning, Graph & Bridge

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 1 | Package docstring |
| `candidates.py` | 587 | **EPIC 4** candidate generation. Hard-gating rules: meter constraints, position constraints, role constraints, boundary/groove constraints. `is_legal_transition()` — checks all constraints. Proposal functions for each dimension (meter, boundary, role, key, chord, head, groove). Lazy `_candidate_generator()` for shuffled combinatorial expansion. `get_valid_next_states()` — returns up to `D_max` valid successors with `CandidateGenerationResult` & `CandidateRejection` diagnostics. |
| `graph.py` | 470 | **EPIC 4** sparse layered graph construction. `build_sparse_graph()` — for each time step: expand candidates, score edges, prune by `K_max`/`D_max`, apply endpoint-aware pruning. Output: `SparseGraph` with `Layer`s, `Edge`s, `GraphDiagnostics` (layer sizes, pruned states, rejection reasons). `_edge_priority_score()`, `_pruning_score()`. |
| `plans.py` | 680 | **EPIC 6** Method A endpoint planning & orchestration. `MethodARunConfig`, `EndpointChoice`, `MethodAEndpoints`, `MethodAPlanDiagnostics`, `MethodAPlanResult`. `generate_start_endpoint_distribution()`, `generate_end_endpoint_distribution()` — builds candidate endpoint distributions with softmax. `run_method_a()` — full pipeline: endpoints -> graph -> SB -> path extraction (MAP or sampling). `render_exact_bridge_demo()` for legacy compatibility. |
| `sb.py` | 1173 | **EPIC 5** Schrödinger Bridge solver. `SBProblem`, `SBProblemDiagnostics`, `SBConvergenceTrace`, `SBSolution`, `SolvedBridge`, `BridgeMarginals`, `SampledBridgePath`. `_NumpySBBackend` with `logsumexp`, `reduce_by_source`, `reduce_by_target` (sparse log-space). `solve_sb()` — iterative proportional fitting (Sinkhorn) in log-space with underflow protection. `map_bridge_path()` — Viterbi-style MAP extraction. `sample_bridge_path()` — pure random sampling from conditioned transitions. Rigorous contract validation including reachability checks and dimensionality alignment. |

### 4.6 `aimusic/decode.py` — Decoder (BeatState -> Score)

| File | Lines | Purpose |
|------|-------|---------|
| `decode.py` | 514 | **EPIC 7** BeatState path to multi-track symbolic `Score`. Four track generators: `generate_bass_events()` (root/fifth, register-aware), `generate_comping_events()` (voicing with voice-leading), `generate_lead_events()` (head-anchored with leap clamping), `generate_drum_events()` (kick/snare/hat based on groove family). `decode_path_to_score()` — assembles all tracks, cleans overlapping notes, returns immutable `Score` with tempo/metadata. |

### 4.7 `aimusic/render/` — MIDI Rendering

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 17 | Re-exports `render_midi`, `score_to_track_notes`, `summarize_midi`, etc. |
| `midi_render.py` | 488 | **EPIC 8** MIDI rendering. `render_midi()` accepts `SymbolicNote` sequence or `Score`. For 12-EDO: direct channel mapping (1 track = 1 channel with program change). For N-EDO: MPE microtonal pitch bends, channel pooling for polyphony. Multitrack MIDI with conductor track (tempo, MPE setup), per-track program changes, and per-note expressive controls (velocity, timbre CC74, aftertouch). `summarize_midi()` for inspection. |

### 4.8 `aimusic/app/` — Application Entrypoints

| File | Lines | Purpose |
|------|-------|---------|
| `__init__.py` | 1 | Package docstring |
| `main.py` | 74 | `main()` delegates to CLI. `run_edo_demo()` for 12/19-EDO demonstrations. |
| `cli.py` | 342 | **EPIC 9** CLI with three subcommands: `generate` (full Method A run), `export` (score JSON -> MIDI), `inspect` (manifest -> diagnostic report). Supports `--seed`, `--beats`, `--meter`, `--groove-family`, `--tempo-bpm`, `--edo`, `--sample-path`, track densities, `--track-program` (track=program), `--drum-track`, MPE rendering options. |

---

## 5. TEST SUITE (`tests/`)

19 test files covering all major modules:

| Test File | Target |
|-----------|--------|
| `test_app_main.py` | App entrypoint delegation |
| `test_candidates.py` | Candidate generation & constraints |
| `test_config.py` | Config validation |
| `test_core_types.py` | BeatState, NoteEvent, Score, Layer, Edge, EndpointDistribution |
| `test_decode.py` | Decoding path to score |
| `test_diagnostics.py` | Diagnostic structures |
| `test_graph.py` | Sparse graph construction |
| `test_graph_batching.py` | Graph batching behavior |
| `test_gttm.py` | GTTM feature computations (legacy) |
| `test_gttm_beatstate.py` | BeatState-centric GTTM features |
| `test_midi_render.py` | MIDI rendering |
| `test_plans.py` | Method A endpoint planning |
| `test_priors.py` | Prior interfaces (NullPrior, NeuralPrior) |
| `test_rhythm.py` | Rhythm scoring compatibility |
| `test_rng.py` | Deterministic RNG helpers |
| `test_sb.py` | Schrödinger Bridge solver |
| `test_tonal.py` | Tonal system & distances |
| `test_vocab.py` | Token vocabularies |

---

## 6. OUTPUTS (`outputs/`)

Two output runs (from the CI/demo) with UUID-named files:
- `*_score.json` — serialized `Score` with all `NoteEvent` data
- `*.mid` — rendered MIDI file
- `*_manifest.json` — `RunManifest` with seed, config dump, SB diagnostics, structural timelines, tension curve

---

## 7. DATABASE MODELS / SCHEMAS

**No database** is used. The project is purely computational — all data flows through immutable dataclasses (`BeatState`, `NoteEvent`, `Score`, `Layer`, `Edge`, etc.) serialized to JSON when needed. There is no ORM, no SQL, no database configuration.

---

## 8. API DEFINITIONS / ROUTES

**No web API / REST routes.** This is a CLI tool, not a web application. The interface is entirely command-line via `argparse`:

```
python -m aimusic.app.cli generate --seed 11 --beats 8 --meter 4/4 --groove-family straight --tempo-bpm 120 --out ./outputs
python -m aimusic.app.cli export ./outputs/example_score.json --out ./outputs/example.mid
python -m aimusic.app.cli inspect ./outputs/example_manifest.json
```

The closest thing to an "API" is the `Prior` protocol (`logp_next()` / `logp_next_batch()`) which defines a pluggable interface for external neural prior models.

---

## 9. RECENT GIT HISTORY (last 20 commits)

```
c909cd4 Merge branch 'main' into feat/logging
4609346 Merge branch 'feat/logging' and fix cli.py conflict
193053b temp: reset cli.py to skeleton before upstream merge
3e3087b Merge pull request #29: feat/multitrack-midi-export
9cc7206 add updated readme.md
62c6da3 fixed mypy type checking and test coverage errors
48676de Merge branch 'main' into feat/multitrack-midi-export
d483128 fix mypy type issues
a4331c0 Merge pull request #28: revert PR #27
0d2c775 Revert "CLI generation and export enhancements"
9106eee Merge pull request #27: feat/multitrack-midi-export
599f1f1 CLI: default symbolic track mappings, --track-program, --drum-track, generate/export with instrument overrides
449db7e Merge pull request #26: fix-blockers
deabcb2 removed unwanted file
75417aa Fix integration blockers 4 and 5 groundwork
97d2317 Merge branch 'main' into feat/logging
d9cabf5 Merge pull request #24: EPIC-9---CLI
3147e02 feat: wire cli generate to full planning-decode-midi pipeline
b6e0587 feat: add structured logging across pipeline modules
398b11b Re-implement the EPIC-9 solving merge conflict
```

Branches: `main`, `feat/logging`, `feat/multitrack-midi-export`
Remote: `origin` at `github.com/iCog-Labs-Dev/musicGeneration`

---

## 10. EPIC IMPLEMENTATION STATUS

From `epics_and_phases.md` (the implementation roadmap):

| EPIC | Name | Status |
|------|------|--------|
| 1 | Core Domain Model & Configuration | [x] COMPLETE |
| 2 | BeatState-Centric GTTM Energy Library | [x] COMPLETE |
| 3 | Prior Interfaces & Neural Prior Seams | [x] COMPLETE |
| 4 | Candidate Generation & Sparse Graph Builder | [x] COMPLETE |
| 5 | Schrödinger Bridge Solver, Sampling & MAP | [x] COMPLETE |
| 6 | Endpoint Planning & Method A Orchestration | [x] COMPLETE |
| 7 | Decoder (BeatState Path -> Symbolic Score) | [x] COMPLETE |
| 8 | MIDI Rendering & Export | [x] COMPLETE |
| 9 | CLI, Diagnostics, Evaluation, Reproducibility | [x] COMPLETE |
| 10 | Long-Form Scaling, Method B, Hybrid Extensions | [ ] NOT STARTED |

Phases 1-7 (MVP) are complete. Phase 8 (long-form + Method B + neural prior integration) is pending.

---

## 11. CONCEPTUAL PIPELINE

```
Configs + Vocabularies + Priors
  -> endpoint plan (Method A: start & end passage distributions)
  -> build sparse layered graph of BeatState candidates (with K_max/D_max pruning)
  -> solve Schrödinger Bridge on that graph (iterative log-space Sinkhorn)
  -> sample or MAP extract a BeatState trajectory
  -> decode BeatState trajectory to multi-track symbolic Score (drums/bass/comping/lead)
  -> render Score to MIDI (12-EDO direct or N-EDO MPE)
```

---

## 12. ARCHITECTURE SUMMARY

- **Language:** Python 3.11+
- **Paradigm:** Functional-style with immutable frozen dataclasses, pure functions, explicit RNG threading
- **Numerics:** NumPy (with JAX-compatible design)
- **Key Dependencies:** `numpy`, `mido` (MIDI I/O), `pytest` (testing), `flake8` (linting), `mypy` (type checking)
- **Package Structure:** 7 subpackages organized by responsibility (core, theory, scoring, planning, decode, render, app)
- **~5,500 lines** of source code across 15 Python modules
- **No database, no web framework, no Docker** — purely a computational CLI tool/library
</task_result>
</task>
```

---

## Assistant (Build · DeepSeek V4 Pro · 5.3s)

_Thinking:_

Now I have a comprehensive understanding of the repository. Let me read a few more key files to deepen my understanding before providing the full analysis.

Let me read the readme.md, the roadmap (epics_and_phases.md), and a few key source files to flesh out the analysis.

Let me read a few key files to deepen the analysis before writing everything up.

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\readme.md"
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\readme.md</path>
<type>file</type>
<content>
1: # GTTM + Schrödinger Bridge: A Symbolic Music Generator
2: 
3: This repository implements the design described in the **Software Design Specification: GTTM + Schrödinger Bridge** document. It provides a modular architecture for generating long-form, EDO-generic symbolic music using functional programming principles.
4: 
5: The system is designed for MIDI-oriented symbolic music generation, with future support for richer rendering and optional neural priors.
6: 
7: ---
8: 
9: ## Abstract
10: 
11: This project defines a modular software architecture for generating long-form symbolic music using a hybrid of:
12: 
13: 1. **GTTM-inspired structural energies**
14: 2. **Corpus-based statistical priors**
15: 3. **Optional neural predictive models**
16: 4. **Schrödinger Bridge inference**
17: 
18: The goal is to produce coherent musical trajectories between endpoint passages while maintaining long-range structure, novelty, and musical consistency.
19: 
20: The design targets progressive rock and jazz fusion compositions of approximately **5–15 minutes**. It supports multiple equal divisions of the octave, including **12-EDO** and **19-EDO**, using a single configurable parameter.
21: 
22: The immediate output format is **MIDI**. Audio rendering is considered a downstream task.
23: 
24: ---
25: 
26: ## 1. Scope and Objectives
27: 
28: ### 1.1 Primary Objectives
29: 
30: The main goals of this project are to:
31: 
32: - Generate 5–15 minute pieces with multi-level musical structure, including:
33:   - meter
34:   - grouping
35:   - harmonic motion
36:   - tension arcs
37: - Ensure that generated music remains novel rather than simply derivative of a training corpus.
38: - Support two generation plans:
39:   - **Method A:** Generate start and end passages, then compute a Schrödinger Bridge trajectory between them under a combined prior.
40:   - **Method B:** Generate start and middle passages, compute a bridge from start to middle, then a second bridge from middle back to start.
41: - Support both:
42:   - **Algorithmic mode:** GTTM + Schrödinger Bridge only
43:   - **Hybrid mode:** GTTM + Schrödinger Bridge with an optional neural predictive model
44: - Support EDO as a configurable parameter `N`, rather than hard-coding the system to 12-EDO.
45: - Treat both **12-EDO** and **19-EDO** as first-class use cases.
46: 
47: ### 1.2 Non-Goals for the Initial Implementation
48: 
49: The initial implementation does not focus on:
50: 
51: - Direct audio generation
52: - Full timbral modeling
53: - Advanced production-level mixing or mastering
54: 
55: ---
56: 
57: ## 2. Design Principles
58: 
59: ### 2.1 Functional Style and Modularity
60: 
61: The implementation should follow a functional-programming-inspired style where practical in Python.
62: 
63: The codebase should:
64: 
65: - Prefer immutable configuration and data objects using `dataclasses` with `frozen=True`.
66: - Prefer pure functions with minimal hidden side effects.
67: - Avoid hidden global state.
68: - Thread randomness explicitly, similar to the style used in JAX.
69: - Define clear protocol-style interfaces for pluggable components.
70: - Keep modules separated by responsibility to avoid circular dependencies.
71: 
72: ### 2.2 Backend-Agnostic Numerics
73: 
74: Core algorithms should be written against a small backend interface.
75: 
76: The initial backend is **NumPy**, but the design should preserve the possibility of using **JAX** later.
77: 
78: ---
79: 
80: ## 3. Setup and Installation
81: 
82: This project uses a standard Python virtual environment to manage dependencies such as MIDI generation tools and testing frameworks.
83: 
84: ### 3.1 Clone the Repository
85: 
86: First, clone the repository and navigate into the project directory:
87: 
88: ```bash
89: git clone https://github.com/iCog-Labs-Dev/musicGeneration.git
90: cd musicGeneration
91: ```
92: 
93: ### 3.2 Create a Virtual Environment
94: 
95: Create a new Python virtual environment:
96: 
97: ```bash
98: python -m venv venv
99: ```
100: 
101: ### 3.3 Activate the Virtual Environment
102: 
103: On **Linux/macOS**:
104: 
105: ```bash
106: source venv/bin/activate
107: ```
108: 
109: On **Windows Command Prompt**:
110: 
111: ```cmd
112: venv\Scripts\activate
113: ```
114: 
115: On **Windows PowerShell**:
116: 
117: ```powershell
118: venv\Scripts\Activate.ps1
119: ```
120: 
121: ### 3.4 Install Required Dependencies
122: 
123: This project tracks its dependencies in a `requirements.txt` file.
124: 
125: After activating the virtual environment, install all required libraries by running:
126: 
127: ```bash
128: pip install -r requirements.txt
129: ```
130: 
131: This installs the required packages, including dependencies such as `mido` and `pytest`.
132: 
133: ---
134: 
135: ## 4. Running Tests
136: 
137: The project uses `pytest` for the test suite.
138: 
139: To run all tests, execute:
140: 
141: ```bash
142: pytest
143: ```
144: 
145: This verifies that:
146: 
147: - Python module paths are configured correctly.
148: - Functional math utilities behave as expected.
149: - Planning and routing logic works correctly.
150: - MIDI exports remain deterministic.
151: 
152: ---
153: 
154: ## 5. CLI Workflow
155: 
156: The current CLI lives at `aimusic.app.cli` and supports three artifact-oriented commands:
157: 
158: - `generate`: run the current Method A pipeline, decode a `BeatState` path into a multi-track `Score`, export multitrack MIDI, and write a run manifest.
159: - `export`: render an existing serialized `Score` JSON file to multitrack MIDI.
160: - `inspect`: print a compact report from a saved run manifest.
161: 
162: ### 5.1 Generate a New Score
163: 
164: This command runs the current implementation end to end and writes three files into the output directory:
165: 
166: - `*_score.json`
167: - `*.mid`
168: - `*_manifest.json`
169: 
170: Basic example:
171: 
172: ```bash
173: python3 -m aimusic.app.cli generate \
174:   --seed 11 \
175:   --beats 8 \
176:   --meter 4/4 \
177:   --groove-family straight \
178:   --tempo-bpm 120 \
179:   --out ./outputs
180: ```
181: 
182: Example with instrument overrides:
183: 
184: ```bash
185: python3 -m aimusic.app.cli generate \
186:   --beats 8 \
187:   --meter 4/4 \
188:   --groove-family straight \
189:   --track-program bass=34 \
190:   --track-program comping=5 \
191:   --track-program lead=88 \
192:   --drum-track drums \
193:   --out ./outputs
194: ```
195: 
196: Useful flags:
197: 
198: - `--sample-path` switches from MAP extraction to sampled bridge-path extraction.
199: - `--drum-density`, `--bass-density`, `--comping-density`, and `--lead-density` control decode density.
200: - `--edo`, `--pitch-bend-range`, and `--rendering-method` control MIDI rendering behavior.
201: - `--track-program track=program` overrides the General MIDI program for a symbolic track.
202: - `--drum-track track` forces a symbolic track onto the percussion channel.
203: 
204: Default symbolic-track mappings:
205: 
206: - `bass -> 33`
207: - `comping -> 4`
208: - `lead -> 81`
209: - `drums -> percussion channel`
210: 
211: ### 5.2 Export a Saved Score to MIDI
212: 
213: If you already have a serialized `Score` JSON artifact, you can render it directly:
214: 
215: ```bash
216: python3 -m aimusic.app.cli export ./outputs/example_score.json --out ./outputs/example.mid
217: ```
218: 
219: Export with instrument overrides:
220: 
221: ```bash
222: python3 -m aimusic.app.cli export ./outputs/example_score.json \
223:   --out ./outputs/example.mid \
224:   --track-program lead=81 \
225:   --track-program bass=38 \
226:   --drum-track drums
227: ```
228: 
229: For score-based export, the CLI defaults to `--base-tuning 0` so decoded score pitch heights map correctly into MIDI note space.
230: 
231: ### 5.3 Inspect a Run Manifest
232: 
233: ```bash
234: python3 -m aimusic.app.cli inspect ./outputs/example_manifest.json
235: ```
236: 
237: ---
238: 
239: ## 6. Conceptual Pipeline
240: 
241: The system is organized as a layered generation pipeline.
242: 
243: A typical run follows this sequence:
244: 
245: ```text
246: Configs + vocabularies + priors
247: -> endpoint plan, Method A or Method B
248: -> build sparse layered graph of BeatState candidates
249: -> solve Schrödinger Bridge on that graph
250: -> sample or MAP a BeatState trajectory
251: -> decode BeatState trajectory to multi-track symbolic Score
252: -> render Score to MIDI using aimusic.render
253: ```
254: 
255: ---
256: 
257: ## 7. Core Representations
258: 
259: ### 6.1 EDO Configuration
260: 
261: Pitch classes are represented in `Z_N`, where `N` is the number of equal divisions of the octave.
262: 
263: Pitch heights are represented as integers measured in EDO steps.
264: 
265: Examples:
266: 
267: - `N = 12` for 12-EDO
268: - `N = 19` for 19-EDO
269: 
270: ### 6.2 Beat-Level Structural State
271: 
272: The beat-level structural state is represented using `BeatState`.
273: 
274: A `BeatState` is a compact token-based representation of the musical state at a beat.
275: 
276: It includes:
277: 
278: ```text
279: meter_id
280: beat_in_bar
281: boundary_lvl
282: key_id
283: chord_id
284: role_id
285: head_id
286: groove_id
287: ```
288: 
289: ### 6.3 Score-Level Representation
290: 
291: The score-level representation uses `NoteEvent`.
292: 
293: A `NoteEvent` represents a single note using:
294: 
295: ```text
296: ton
297: toff
298: h
299: v
300: e
301: track
302: ```
303: 
304: Where:
305: 
306: - `ton` is the note onset time.
307: - `toff` is the note offset time.
308: - `h` is the pitch height.
309: - `v` is the velocity.
310: - `e` is the EDO or tuning-related field.
311: - `track` identifies the musical track or instrument layer.
312: 
313: ---
314: ## 8. Repository Organization
315: 
316: The project is organized around the main `aimusic/` package, with tests kept separately under `tests/`. The codebase is grouped by responsibility so that core data structures, theory utilities, scoring logic, planning logic, rendering, and application entrypoints remain independent and easier to maintain.
317: 
318: ```text
319: musicGeneration/
320: ├── aimusic/
321: │   ├── __init__.py
322: │   ├── app/
323: │   │   ├── __init__.py
324: │   │   └── main.py
325: │   ├── core/
326: │   │   ├── __init__.py
327: │   │   ├── config.py
328: │   │   ├── core_types.py
329: │   │   ├── rng.py
330: │   │   └── vocab.py
331: │   ├── planning/
332: │   │   ├── __init__.py
333: │   │   ├── candidates.py
334: │   │   ├── graph.py
335: │   │   ├── plans.py
336: │   │   └── sb.py
337: │   ├── scoring/
338: │   │   ├── __init__.py
339: │   │   ├── gttm_features.py
340: │   │   ├── priors.py
341: │   │   └── rhythm_features.py
342: │   ├── theory/
343: │   │   ├── __init__.py
344: │   │   ├── edo.py
345: │   │   └── tonal.py
346: │   └── render/
347: │       ├── __init__.py
348: │       └── midi_render.py
349: ├── tests/
350: ├── requirements.txt
351: └── README.md
352: ```
353: 
354: | Path | Responsibility |
355: | --- | --- |
356: | `aimusic/` | Main Python package for the symbolic music generation system. |
357: | `aimusic.app.main` | Application and demo entrypoint for running generation workflows. |
358: | `aimusic.core.config` | Immutable configuration dataclasses for generation, EDO settings, scoring, and planning. |
359: | `aimusic.core.core_types` | Canonical shared data types such as `BeatState`, `Layer`, `Edge`, `Score`, and related structures. |
360: | `aimusic.core.vocab` | Token vocabularies for meters, grooves, chords, keys, roles, and other symbolic categories. |
361: | `aimusic.core.rng` | Deterministic random-number-generation helpers used by sampling and planning code. |
362: | `aimusic.theory.edo` | EDO pitch math, pitch-class operations, and microtonal helper functions. |
363: | `aimusic.theory.tonal` | Tonal-system definitions, chord templates, tonal distances, and harmonic utilities. |
364: | `aimusic.scoring.gttm_features` | GTTM-inspired feature functions and weighted structural-energy computation. |
365: | `aimusic.scoring.priors` | Prior model interfaces, including `NullPrior`, placeholder `NeuralPrior`, manifests, and prior scoring utilities. |
366: | `aimusic.scoring.rhythm_features` | Rhythm-related scoring helpers and compatibility layer over beat-state scoring. |
367: | `aimusic.planning.candidates` | Candidate proposal and hard-gating logic for valid beat-level states. |
368: | `aimusic.planning.graph` | Sparse layered-graph construction, layer expansion, edge building, and pruning. |
369: | `aimusic.planning.plans` | Endpoint generation, section metadata, and orchestration for Method A and future Method B workflows. |
370: | `aimusic.planning.sb` | Schrödinger Bridge solver, bridge extraction, trajectory sampling, and MAP path extraction. |
371: | `aimusic.render` | Rendering package for converting symbolic scores into output formats such as MIDI. |
372: | `aimusic.render.midi_render` | MIDI generation and deterministic MIDI file export, kept separate from planning logic. |
373: | `tests/` | Test suite for validating core math, planning, scoring, routing, and deterministic MIDI behavior. |
374: | `requirements.txt` | Project dependency list used to install required Python packages. |
375: | `README.md` | Project overview, setup instructions, architecture notes, and development checklist. |
376: 
377: ---
378: 
379: ## 8. Implementation Checklist
380: 
381: The current implementation progress is tracked below.
382: 
383: - [x] Define configs and token vocabularies, starting with 12-EDO and then extending to 19-EDO.
384: - [x] Implement GTTM feature energies and a simple rule-based tonal distance metric.
385: - [x] Implement candidate generation and sparse graph building with pruning.
386: - [x] Implement the Schrödinger Bridge solver on sparse edges using the NumPy backend.
387: - [ ] Implement Method A plan, then Method B.
388: - [ ] Implement decoder components for drums, bass, comping, and lead.
389: - [ ] Implement MIDI rendering.
390:   - [x] 12-EDO direct mapping implemented.
391:   - [ ] 19-EDO MPE support pending.
392: - [ ] Add the placeholder `NeuralPrior` seam and artifact contract.
393: - [ ] Integrate the external neural prior implementation when available.
394: - [ ] Add section-wise Schrödinger Bridge generation and richer diagnostics.
395: 
396: ---
397: 
398: ## 9. Notes for Development
399: 
400: When developing this project, remember to:
401: 
402: - Activate the virtual environment before running commands.
403: - Install dependencies from `requirements.txt`.
404: - Run tests with `pytest` after making changes.
405: - Keep new modules responsibility-focused.
406: - Avoid introducing circular imports.
407: - Preserve deterministic behavior where possible, especially for sampling and MIDI export.
408: - Keep EDO logic generic and avoid hard-coding assumptions specific to 12-EDO.
409: 
410: ---
411: Core algorithms should be written against a small backend interface, starting with NumPy and preserving the possibility of using JAX later.
412: 
413: ## 3. Conceptual Pipeline
414: 
415: The system is organized as a layered pipeline. A typical run executes:
416: 
417: 1.  `Configs + vocabularies + priors`
418: 2.  `-> endpoint plan (A or B)`
419: 3.  `-> build sparse layered graph of BeatState candidates`
420: 4.  `-> solve Schrodinger bridge on that graph`
421: 5.  `-> sample or MAP a BeatState trajectory`
422: 6.  `-> decode BeatState trajectory to multi-track symbolic Score`
423: 7.  `-> render Score to MIDI`
424: 
425: ## 4. Core Representations
426: 
427: -   **EDO Configuration:** Pitch classes are in Z_N, and pitch heights are integers measured in EDO steps.
428: -   **Beat-level Structural State (`St`):** A compact, token-based representation of the musical state at a beat: `(meter_id, beat_in_bar, boundary_lvl, key_id, chord_id, role_id, head_id, groove_id)`.
429: -   **Score-level Representation (`NoteEvent`):** A tuple representing a single note: `(ton, toff, h, v, e, track)`.
430: 
431: ## 13. Repository Organization
432: 
433: The implementation now lives under the `aimusic/` package and is grouped by responsibility:
434: 
435: | Package / Module                     | Responsibility                                               |
436: | ------------------------------------ | ------------------------------------------------------------ |
437: | `aimusic.core.config`                | Immutable configuration dataclasses.                         |
438: | `aimusic.core.core_types`            | Canonical shared types such as `BeatState`, `Layer`, `Edge`, and `Score`. |
439: | `aimusic.core.vocab`                 | Token vocabularies for meters, grooves, chords, keys, and roles. |
440: | `aimusic.core.rng`                   | Deterministic RNG helpers for pure sampling code.            |
441: | `aimusic.theory.edo`                 | EDO pitch math and rendering helpers.                        |
442: | `aimusic.theory.tonal`               | Tonal system definition, chord templates, tonal distances.   |
443: | `aimusic.scoring.gttm_features`      | Feature functions and weighted energy computation.           |
444: | `aimusic.scoring.priors`             | `NullPrior`, placeholder `NeuralPrior`, manifests, and prior scoring helpers. |
445: | `aimusic.scoring.rhythm_features`    | Compatibility facade over the GTTM beat-state scoring layer. |
446: | `aimusic.planning.candidates`        | Hard gating and candidate proposal functions.                |
447: | `aimusic.planning.graph`             | Layer expansion, sparse edge building, pruning.              |
448: | `aimusic.planning.plans`             | Endpoint generation, section metadata, and Method A orchestration. |
449: | `aimusic.planning.sb`                | Schrödinger bridge solver, bridge extraction, sampling, and MAP path extraction. |
450: | `aimusic.decode`                     | BeatState path to multi-track symbolic Score decoding.       |
451: | `aimusic.app.main`                   | Application / demo entrypoints.                              |
452: 
453: The test suite lives under `tests/` and imports the packaged modules directly.
454: 
455: ## 17. Implementation Checklist (Practical)
456: 
457: A recommended implementation order:
458: 
459: 1.  Define configs and token vocabularies (12-EDO first, then 19-EDO).
460: 2.  Implement GTTM feature energies and tonal distance metric (simple, rule-based).
461: 3.  Implement candidate generation and sparse graph builder with pruning.
462: 4.  Implement SB solver on sparse edges (NumPy backend).
463: 5.  Implement Method A plan, then Method B.
464: 6.  Implement decoder (drums, bass, comping, lead) and MIDI rendering.
465: 7.  Add the placeholder `NeuralPrior` seam and artifact contract.
466: 8.  Integrate the external neural prior implementation when it is available.
467: 9.  Add section-wise SB and richer diagnostics.

(End of file - total 467 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\epics_and_phases.md",
  "limit": 150
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\epics_and_phases.md</path>
<type>file</type>
<content>
1: # EPICs and Phases for the Full Music Generation Pipeline
2: 
3: ## Planning Basis
4: 
5: This plan is based on the current repository state plus the project design documents:
6: 
7: - `Software Design GTTM SB.pdf`
8: - `dev_plan.md`
9: - `readme.md`
10: - `reports.md`
11: 
12: It targets the full symbolic music generation pipeline:
13: 
14: 1. Configs, vocabularies, tonal system, and priors
15: 2. Endpoint planning (Method A first)
16: 3. Sparse layered `BeatState` graph construction
17: 4. Schrodinger Bridge inference
18: 5. Sampling or MAP trajectory extraction
19: 6. `BeatState` path decoding into a symbolic score
20: 7. MIDI rendering and export
21: 8. Diagnostics, CLI, and evaluation
22: 
23: The immediate output remains symbolic score plus MIDI. Audio synthesis is out of scope for the MVP.
24: 
25: ## Current Repository Baseline
26: 
27: The repo already contains useful foundations, but it is still well short of the full pipeline:
28: 
29: - `config.py` currently defines only `EDOConfig` and `MicrotonalRendering`.
30: - `edo.py` provides EDO pitch-class math and MIDI conversion helpers.
31: - `tonal.py` provides EDO-generic chord templates, functional classification, and tonal distance utilities.
32: - `gttm_features.py` contains an early structural prototype built around `MusicalEvent`, grouping, time-span reduction, and prolongational stubs.
33: - `rhythm_features.py` introduces a `BeatState`-like structure and simple meter/boundary/groove scoring heuristics.
34: - Tests currently cover EDO math, tonal utilities, early GTTM logic, and rhythm scoring.
35: 
36: The major missing pieces are:
37: 
38: - Unified core types for `BeatState`, `NoteEvent`, `Score`, `Layer`, and `Edge`
39: - Vocabulary layer for meters, keys, chords, roles, groove families, and head tokens
40: - Prior interfaces and corpus-backed priors
41: - BeatState-centric GTTM energy library
42: - Candidate generation and sparse graph expansion
43: - Schrodinger Bridge solver, sampling, and MAP extraction
44: - Endpoint planning and orchestration logic
45: - Decoder and track generators
46: - MIDI renderer, CLI, diagnostics, and end-to-end evaluation
47: 
48: ## Delivery Principles
49: 
50: - Keep EDO as a first-class parameter, with 12-EDO and 19-EDO both supported.
51: - Use immutable dataclasses and pure functions wherever practical.
52: - Thread RNG explicitly through all sampling code.
53: - Keep numerics backend-agnostic, with NumPy first and JAX-compatible design later.
54: - Make Method A the first end-to-end target before Method B and full neural-prior integration.
55: - Treat diagnostics and tests as part of the pipeline, not post-hoc work.
56: 
57: ## EPIC Backlog
58: 
59: ### EPIC 1: Core Domain Model and Configuration Spine
60: 
61: **Goal:** Establish the shared types, vocabularies, and config objects that every downstream module will depend on.
62: 
63: **Primary modules:** `config.py`, `core_types.py`, `vocab.py`, `edo.py`, `tonal.py`
64: 
65: **Tasks**
66: 
67: - [x] Add immutable config dataclasses for `StyleConfig`, `PriorWeights`, `SBConfig`, `DecodeConfig`, and `PlanConfig`.
68: - [x] Define canonical immutable types for `BeatState`, `NoteEvent`, `Score`, `Layer`, `Edge`, and endpoint distributions.
69: - [x] Create token vocabularies for meters, beat positions, boundaries, keys, chord ids, role ids, head ids, and groove ids.
70: - [x] Define serialization and pretty-print helpers so states and scores can be inspected in logs and tests.
71: - [x] Unify the repository around one `BeatState` definition instead of the current split between `gttm_features.py` and `rhythm_features.py`.
72: - [x] Decide where musical role semantics live (`hold`, `prep`, `change`, `cad`) and encode them in the vocabulary layer.
73: - [x] Add validation helpers to reject impossible config combinations early.
74: - [x] Add RNG utility helpers so future sampling functions share one reproducible interface.
75: - [x] Refactor existing modules to import shared types instead of local placeholders.
76: - [x] Add unit tests for equality, hashing, config validation, and vocabulary integrity.
77: 
78: **Definition of done**
79: 
80: - [x] Every downstream module can depend on one shared set of frozen types.
81: - [x] All config objects required by the PDF spec exist and validate correctly.
82: - [x] Existing tests still pass after the type consolidation.
83: 
84: ### EPIC 2: BeatState-Centric GTTM Energy Library
85: 
86: **Goal:** Replace the current prototype scoring logic with a reusable feature library that computes `Egttm(s -> s'; t)` over `BeatState` transitions.
87: 
88: **Primary modules:** `gttm_features.py`, `rhythm_features.py`, `tonal.py`
89: 
90: **Tasks**
91: 
92: - [x] Refactor feature functions to accept `BeatState`, `next_state`, time index, and optional local window context.
93: - [x] Implement meter features for legal meter progression, beat-position validity, and boundary placement on strong positions.
94: - [x] Implement grouping features for phrase/subgroup boundaries aligned with bar and subdivision structure.
95: - [x] Implement harmonic features driven by tonal distance, chord compatibility, cadence pressure, and key motion.
96: - [x] Implement prolongational role features for `hold`, `prep`, `change`, and `cad` aligned with metrical strength.
97: - [x] Implement melodic head features for chord-tone anchoring, weak-beat approach tones, and resolution behavior.
98: - [x] Implement groove features for groove-family continuity and controlled change near boundaries.
99: - [x] Create a weighted feature registry so `Egttm` is an explicit sum of named feature functions.
100: - [x] Merge or clearly separate the current `rhythm_features.py` logic so there is no duplicated scoring authority.
101: - [x] Add caching for repeated tonal-neighbor and tonal-distance lookups.
102: - [x] Add unit tests for each feature family and for aggregate energy monotonicity on known musical examples.
103: 
104: **Definition of done**
105: 
106: - [x] `Egttm` operates on `BeatState` transitions rather than `MusicalEvent` stubs.
107: - [x] The six feature families described in the spec are represented in code.
108: - [x] Feature weights can be configured without editing scoring logic.
109: 
110: ### EPIC 3: Prior Interfaces and Neural Prior Seams
111: 
112: **Goal:** Build the data-side transition prior layer so the graph scorer can mix external learned priors with GTTM energy without blocking the algorithmic MVP.
113: 
114: **Primary modules:** `priors.py`, `vocab.py`, `config.py`
115: 
116: **Tasks**
117: 
118: - [x] Define a minimal prior protocol such as `logp_next(prev_state, next_state, t, context) -> float`.
119: - [x] Implement `NullPrior` for algorithmic-only mode.
120: - [x] Define a neural-prior contract for scalar and optional batched scoring so graph code does not depend on model internals.
121: - [x] Design a structural tokenization and context contract from symbolic examples into chord, key, role, groove, head, and boundary streams for a future neural model.
122: - [x] Decide whether the neural prior interface is whole-state, factorized, or mixed, and document the decision.
123: - [x] Add immutable config/artifact metadata for external neural checkpoints, tokenizers, and model-version manifests.
124: - [x] Implement a placeholder `NeuralPrior` adapter that satisfies the production interface but returns neutral or deterministic mock scores until the external model exists.
125: - [x] Add model manifest save/load helpers for externally produced prior artifacts.
126: - [x] Add tests for deterministic placeholder scores, scalar/batch parity, manifest loading, and scorer integration.
127: 
128: **Definition of done**
129: 
130: - [x] The scorer can run with `NullPrior` or placeholder `NeuralPrior` without changing graph code.
131: - [x] The structural tokenization and model-I/O contract are documented well enough for an external team to target.
132: - [x] The prior API is stable enough to accept an externally implemented neural model and artifact bundle.
133: 
134: ### EPIC 4: Candidate Generation and Sparse Graph Builder
135: 
136: **Goal:** Construct a bounded layered graph of plausible `BeatState` candidates over the planning horizon.
137: 
138: **Primary modules:** `candidates.py`, `graph.py`, `core_types.py`, `vocab.py`, `tonal.py`, `priors.py`, `gttm_features.py`
139: 
140: **Tasks**
141: 
142: - [x] Implement hard gating rules for meter continuity, beat positions, role legality, and boundary constraints.
143: - [x] Implement key proposals that mostly stay local and only modulate near permitted boundaries or cadential contexts.
144: - [x] Implement chord proposals from tonal neighbors, cadence targets, and corpus top-K suggestions.
145: - [x] Implement melodic head proposals consistent with chord, key, and metrical strength.
146: - [x] Implement groove proposals that preserve groove families but allow constrained boundary-driven switches.
147: - [x] Deduplicate candidate states using hashable `BeatState` objects.
148: - [x] Implement edge scoring as `lambda_data * logp_data - lambda_gttm * Egttm`.
149: - [x] Build layer expansion logic for `t = 0..T-1`.
150: - [x] Enforce `K_max` per layer and `D_max` per source state.

(Showing lines 1-150 of 478. Use offset=151 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\__init__.py"
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\__init__.py</path>
<type>file</type>
<content>
1: """aiMusic package."""
2: import logging
3: 
4: logging.basicConfig(
5:     level=logging.INFO,
6:     format="%(levelname)s: %(name)s %(message)s",
7:     force=True,
8: )

(End of file - total 8 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\pyproject.toml"
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\pyproject.toml</path>
<type>file</type>
<content>
1: [build-system]
2: requires = ["setuptools>=68"]
3: build-backend = "setuptools.build_meta"
4: 
5: [project]
6: name = "aimusic"
7: version = "0.1.0"
8: description = "Symbolic music generation with GTTM-inspired energies and Schrodinger bridge inference."
9: readme = "readme.md"
10: requires-python = ">=3.11"
11: dependencies = [
12:   "numpy",
13: ]
14: 
15: [tool.setuptools]
16: include-package-data = false
17: 
18: [tool.setuptools.packages.find]
19: include = ["aimusic*"]
20: 
21: [tool.pytest.ini_options]
22: testpaths = ["tests"]
23: python_files = ["test_*.py"]
24: 

(End of file - total 24 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Pro · 6.1s)

_Thinking:_

Now I have a thorough understanding of the project. Let me read a few more key source files to understand the core types and the main flow better, then provide the comprehensive analysis.

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\core\\core_types.py",
  "limit": 100
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\core\core_types.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from collections import Counter
4: from dataclasses import dataclass
5: from math import isclose, isfinite
6: from typing import TYPE_CHECKING, Any, Iterator, Tuple
7: 
8: if TYPE_CHECKING:
9:     from aimusic.core.vocab import TokenVocabulary, Vocabularies
10: 
11: 
12: ExpressiveControls = Tuple[float, ...]
13: 
14: 
15: def _require_int(name: str, value: int, *, minimum: int | None = None) -> None:
16:     """Validate that a field is an integer and optionally above a floor."""
17:     if not isinstance(value, int) or isinstance(value, bool):
18:         raise TypeError(f"{name} must be an int.")
19:     if minimum is not None and value < minimum:
20:         raise ValueError(f"{name} must be >= {minimum}.")
21: 
22: 
23: def _require_real(name: str, value: float, *, minimum: float | None = None) -> None:
24:     """Validate that a field is a finite real number."""
25:     if not isinstance(value, (int, float)) or isinstance(value, bool):
26:         raise TypeError(f"{name} must be a real number.")
27:     if not isfinite(float(value)):
28:         raise ValueError(f"{name} must be finite.")
29:     if minimum is not None and float(value) < minimum:
30:         raise ValueError(f"{name} must be >= {minimum}.")
31: 
32: 
33: def _safe_token_label(vocabulary: "TokenVocabulary[Any]", token_id: int) -> str | None:
34:     """Look up a token label while tolerating unknown ids."""
35:     if vocabulary.has_id(token_id):
36:         return vocabulary.token_for_id(token_id).label
37:     return None
38: 
39: 
40: def _format_token(field_name: str, token_id: int, label: str | None) -> str:
41:     """Render a token id in raw or label-aware form for logs."""
42:     if label is None:
43:         return f"{field_name}_id={token_id}"
44:     return f"{field_name}={label}[{token_id}]"
45: 
46: 
47: @dataclass(frozen=True)
48: class BeatState:
49:     """Canonical beat-level structural state.
50: 
51:     The project README defines:
52:       St = (meter_id, beat_in_bar, boundary_lvl, key_id, chord_id, role_id, head_id, groove_id)
53:     """
54: 
55:     meter_id: int
56:     beat_in_bar: int
57:     boundary_lvl: int
58:     key_id: int
59:     chord_id: int
60:     role_id: int
61:     head_id: int
62:     groove_id: int
63: 
64:     def __post_init__(self) -> None:
65:         for name in (
66:             "meter_id",
67:             "beat_in_bar",
68:             "boundary_lvl",
69:             "key_id",
70:             "chord_id",
71:             "role_id",
72:             "head_id",
73:             "groove_id",
74:         ):
75:             _require_int(name, getattr(self, name), minimum=0)
76: 
77:     def token_labels(self, vocabularies: "Vocabularies") -> dict[str, str | None]:
78:         """Resolve human-readable labels for the state's structural token ids."""
79:         return {
80:             "meter": _safe_token_label(vocabularies.meters, self.meter_id),
81:             "beat": _safe_token_label(vocabularies.beat_positions, self.beat_in_bar),
82:             "boundary": _safe_token_label(vocabularies.boundaries, self.boundary_lvl),
83:             "key": _safe_token_label(vocabularies.keys, self.key_id),
84:             "chord": _safe_token_label(vocabularies.chords, self.chord_id),
85:             "role": _safe_token_label(vocabularies.roles, self.role_id),
86:             "head": _safe_token_label(vocabularies.heads, self.head_id),
87:             "groove": _safe_token_label(vocabularies.grooves, self.groove_id),
88:         }
89: 
90:     def to_dict(self, vocabularies: "Vocabularies | None" = None) -> dict[str, object]:
91:         """Serialize the structural state to a log/test-friendly mapping."""
92:         data: dict[str, object] = {
93:             "meter_id": self.meter_id,
94:             "beat_in_bar": self.beat_in_bar,
95:             "boundary_lvl": self.boundary_lvl,
96:             "key_id": self.key_id,
97:             "chord_id": self.chord_id,
98:             "role_id": self.role_id,
99:             "head_id": self.head_id,
100:             "groove_id": self.groove_id,

(Showing lines 1-100 of 406. Use offset=101 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\app\\cli.py",
  "limit": 100
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\app\cli.py</path>
<type>file</type>
<content>
1: import argparse
2: import dataclasses
3: import json
4: import sys
5: from pathlib import Path
6: from typing import Any, Iterable, cast
7: 
8: from aimusic.core.config import EDOConfig
9: from aimusic.decode import decode_path_to_score
10: from aimusic.planning.plans import MethodARunConfig, run_method_a
11: from aimusic.render.midi_render import SymbolicNote, render_midi
12: from aimusic.theory.edo import EDO
13: 
14: from aimusic.core.diagnostics import (
15:     RunManifest,
16:     SBDiagnostics,
17:     StructuralDiagnostics,
18:     TimelineEvent,
19: )
20: from aimusic.core.config import DecodeConfig, EDOConfig, MicrotonalRendering, StyleConfig
21: from aimusic.core.core_types import Score
22: from aimusic.core.vocab import DEFAULT_GROOVE_FAMILIES, DEFAULT_METER_SIGNATURES
23: from aimusic.decode import decode_path_to_score
24: from aimusic.planning.plans import MethodARunConfig, run_method_a
25: from aimusic.render import render_midi
26: from aimusic.render.midi_render import TrackInstrumentConfig
27: from aimusic.theory.edo import EDO
28: 
29: ROLE_TENSION = {
30:     "hold": 0.20,
31:     "prep": 0.45,
32:     "change": 0.65,
33:     "cad": 0.90,
34: }
35: 
36: 
37: def _json_ready(value: Any) -> Any:
38:     if dataclasses.is_dataclass(value) and not isinstance(value, type):
39:         return _json_ready(dataclasses.asdict(value))
40:     if isinstance(value, dict):
41:         return {str(key): _json_ready(item) for key, item in value.items()}
42:     if isinstance(value, tuple | list):
43:         return [_json_ready(item) for item in value]
44:     if hasattr(value, "value"):
45:         enum_value = getattr(value, "value", None)
46:         if isinstance(enum_value, str):
47:             return enum_value
48:     return value
49: 
50: 
51: def _segment_timeline(values: Iterable[str]) -> list[TimelineEvent]:
52:     items = tuple(values)
53:     if not items:
54:         return []
55:     events: list[TimelineEvent] = []
56:     start = 0
57:     current = items[0]
58:     for index, label in enumerate(items[1:], start=1):
59:         if label == current:
60:             continue
61:         events.append(TimelineEvent(float(start), float(index), current))
62:         start = index
63:         current = label
64:     events.append(TimelineEvent(float(start), float(len(items)), current))
65:     return events
66: 
67: 
68: def _build_structural_diagnostics(path: tuple[Any, ...], vocabularies: Any) -> StructuralDiagnostics:
69:     decoded_states = path[:-1] if len(path) > 1 else path
70:     key_labels = [vocabularies.keys.token_for_id(state.key_id).label for state in decoded_states]
71:     chord_labels = [vocabularies.chords.token_for_id(state.chord_id).label for state in decoded_states]
72:     role_labels = [vocabularies.roles.token_for_id(state.role_id).label for state in decoded_states]
73:     groove_labels = [vocabularies.grooves.token_for_id(state.groove_id).label for state in decoded_states]
74:     boundaries = [float(index) for index, state in enumerate(decoded_states) if state.boundary_lvl > 0]
75:     tension_curve = [
76:         (
77:             float(index),
78:             min(
79:                 1.0,
80:                 ROLE_TENSION[vocabularies.roles.token_for_id(state.role_id).label]
81:                 + (0.05 * state.boundary_lvl),
82:             ),
83:         )
84:         for index, state in enumerate(decoded_states)
85:     ]
86:     return StructuralDiagnostics(
87:         key_timeline=_segment_timeline(key_labels),
88:         chord_timeline=_segment_timeline(chord_labels),
89:         role_timeline=_segment_timeline(role_labels),
90:         groove_timeline=_segment_timeline(groove_labels),
91:         boundaries=boundaries,
92:         tension_curve=tension_curve,
93:     )
94: 
95: 
96: def _build_edo(args: argparse.Namespace) -> EDO:
97:     return EDO(
98:         EDOConfig(
99:             n=args.edo,
100:             base_tuning=args.base_tuning,

(Showing lines 1-100 of 342. Use offset=101 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\planning\\plans.py",
  "limit": 100
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\planning\plans.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import logging
4: from dataclasses import dataclass, field
5: from typing import Optional, Sequence, Tuple
6: 
7: import numpy as np
8: 
9: _logger = logging.getLogger(__name__)
10: 
11: from aimusic.core.config import (
12:     DecodeConfig,
13:     EDOConfig,
14:     NeuralPriorConfig,
15:     PlanConfig,
16:     PlanMethod,
17:     PriorWeights,
18:     SBConfig,
19:     SectioningStrategy,
20:     StyleConfig,
21: )
22: from aimusic.core.core_types import BeatState, EndpointDistribution, Layer, Score
23: from aimusic.core.rng import RNGKey, random_unit
24: from aimusic.core.vocab import DEFAULT_VOCABULARIES, Vocabularies, build_default_vocabularies
25: from aimusic.decode import decode_path_to_score
26: from aimusic.planning.graph import SparseGraph, build_sparse_graph
27: from aimusic.render import render_midi
28: from aimusic.planning.sb import (
29:     SBProblem,
30:     SBSolution,
31:     SampledBridgePath,
32:     SolvedBridge,
33:     build_sb_problem,
34:     map_bridge_path,
35:     sample_bridge_path,
36:     solve_sb,
37: )
38: from aimusic.scoring.priors import NullPrior, Prior
39: from aimusic.theory.edo import EDO
40: from aimusic.theory.tonal import get_fifth_steps
41: 
42: 
43: def _require_int(name: str, value: int, *, minimum: int = 0) -> None:
44:     if not isinstance(value, int) or isinstance(value, bool):
45:         raise TypeError(f"{name} must be an int.")
46:     if value < minimum:
47:         raise ValueError(f"{name} must be >= {minimum}.")
48: 
49: 
50: def _require_real(name: str, value: float, *, minimum: float = 0.0) -> None:
51:     if not isinstance(value, (int, float)) or isinstance(value, bool):
52:         raise TypeError(f"{name} must be a real number.")
53:     if float(value) < minimum:
54:         raise ValueError(f"{name} must be >= {minimum}.")
55: 
56: 
57: def _state_sort_key(state: BeatState) -> tuple[int, int, int, int, int, int, int, int]:
58:     return (
59:         state.meter_id,
60:         state.beat_in_bar,
61:         state.boundary_lvl,
62:         state.key_id,
63:         state.chord_id,
64:         state.role_id,
65:         state.head_id,
66:         state.groove_id,
67:     )
68: 
69: 
70: @dataclass(frozen=True)
71: class PlanningSection:
72:     """Single section descriptor for structural planning diagnostics."""
73: 
74:     name: str
75:     start_time: int
76:     end_time: int
77:     boundary_level: int
78:     target_tension_arc: Tuple[float, ...] = (0.2, 0.85, 0.25)
79: 
80:     def __post_init__(self) -> None:
81:         if not isinstance(self.name, str) or not self.name.strip():
82:             raise ValueError("name must be a non-empty string.")
83:         _require_int("start_time", self.start_time, minimum=0)
84:         _require_int("end_time", self.end_time, minimum=1)
85:         if self.end_time <= self.start_time:
86:             raise ValueError("end_time must be > start_time.")
87:         _require_int("boundary_level", self.boundary_level, minimum=0)
88:         arc = tuple(float(item) for item in self.target_tension_arc)
89:         if len(arc) < 2:
90:             raise ValueError("target_tension_arc must contain at least two values.")
91:         for idx, value in enumerate(arc):
92:             _require_real(f"target_tension_arc[{idx}]", value)
93:         object.__setattr__(self, "target_tension_arc", arc)
94: 
95: 
96: @dataclass(frozen=True)
97: class MethodARunConfig:
98:     """Pure run configuration bundle for EPIC 6 Method A orchestration."""
99: 
100:     total_beats: int

(Showing lines 1-100 of 680. Use offset=101 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\decode.py",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\decode.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import logging
4: from typing import Iterable, Optional, Sequence, Tuple
5: 
6: _logger = logging.getLogger(__name__)
7: 
8: from aimusic.core.config import DecodeConfig
9: from aimusic.core.core_types import BeatState, NoteEvent, Score
10: from aimusic.core.vocab import ChordToken, GrooveToken, Vocabularies
11: from aimusic.theory.tonal import chord_pitch_classes, get_fifth_steps, pc
12: 
13: 
14: DEFAULT_TICKS_PER_BEAT = 480
15: DRUM_PITCHES = {
16:     "kick": 36,
17:     "snare": 38,
18:     "hat_closed": 42,
19:     "hat_open": 46,
20: }
21: 
22: 
23: def _require_non_empty_path(path: Sequence[BeatState]) -> Tuple[BeatState, ...]:
24:     items = tuple(path)
25:     if not items:
26:         raise ValueError("path must not be empty.")
27:     if any(not isinstance(state, BeatState) for state in items):
28:         raise TypeError("path must contain only BeatState instances.")
29:     return items
30: 
31: 
32: def _decode_states(
33:     path: Sequence[BeatState],
34:     *,
35:     include_terminal_state: bool,
36: ) -> Tuple[BeatState, ...]:
37:     states = _require_non_empty_path(path)
38:     if include_terminal_state or len(states) == 1:
39:         return states
40:     return states[:-1]
41: 
42: 
43: def _groove_token(state: BeatState, vocabularies: Vocabularies) -> GrooveToken:
44:     return vocabularies.grooves.token_for_id(state.groove_id)
45: 
46: 
47: def _chord_token(state: BeatState, vocabularies: Vocabularies) -> ChordToken:
48:     return vocabularies.chords.token_for_id(state.chord_id)
49: 
50: 
51: def _role_label(state: BeatState, vocabularies: Vocabularies) -> str:
52:     return vocabularies.roles.token_for_id(state.role_id).label
53: 
54: 
55: def _head_label(state: BeatState, vocabularies: Vocabularies) -> str:
56:     return vocabularies.heads.token_for_id(state.head_id).label
57: 
58: 
59: def _meter_beats(state: BeatState, vocabularies: Vocabularies) -> int:
60:     return vocabularies.meters.token_for_id(state.meter_id).beats_per_bar
61: 
62: 
63: def _strong_beats(state: BeatState, vocabularies: Vocabularies) -> Tuple[int, ...]:
64:     return vocabularies.meters.token_for_id(state.meter_id).strong_beats
65: 
66: 
67: def _tension_level(state: BeatState, vocabularies: Vocabularies) -> float:
68:     role = _role_label(state, vocabularies)
69:     tension = 0.2 + (0.18 * state.boundary_lvl)
70:     if role == "prep":
71:         tension += 0.15
72:     elif role == "change":
73:         tension += 0.2
74:     elif role == "cad":
75:         tension += 0.28
76:     return min(1.0, tension)
77: 
78: 
79: def _unit_to_velocity(tension: float, decode_config: DecodeConfig) -> float:
80:     low, high = decode_config.tension_velocity_range

(Showing lines 1-80 of 514. Use offset=81 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\EVALUATION.md",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\EVALUATION.md</path>
<type>file</type>
<content>
1: # Pipeline Evaluation & Diagnostics Guide
2: 
3: This document defines the evaluation criteria for the generated symbolic music and catalogs known failure modes within the GTTM + Schrödinger Bridge pipeline.
4: 
5: ## 1. Evaluation Criteria
6: 
7: When inspecting a generated run (via the `inspect` CLI command or listening to the `.mid` output), use the following criteria to evaluate the quality of the generation:
8: 
9: ### A. Structural Coherence
10: * **Metric:** The `tension_curve` captured in the run manifest.
11: * **Pass Criteria:** The tension curve should demonstrate deliberate arcs (e.g., resting at 0.1, climbing to 0.9, and resolving). Flatlines at 0.5 indicate a failure of the symbolic planner to assign meaningful prolongational roles.
12: * **Goal:** The piece must reflect human-like phrasing (e.g., A-B-A form) rather than random Markov-chain wandering.
13: 
14: ### B. Cadence Plausibility
15: * **Metric:** The `chord_timeline` and `role_timeline` boundaries.
16: * **Pass Criteria:** Phrases must end with culturally appropriate harmonic resolutions relative to the assigned N-EDO tuning. In standard configurations, this means observing a high-tension role (Dominant) stepping gracefully into a low-tension role (Tonic) at section boundaries.
17: 
18: ### C. Decode Validity
19: * **Metric:** Successful MIDI rendering and `SBConvergenceTrace`.
20: * **Pass Criteria:** The `map_bridge_path` must extract a strict 1:1 timeline of notes from the `SparseGraph`. The path score must yield a finite log-probability, proving that the generated notes are mathematically valid within the transition rules.
21: 
22: ---
23: 
24: ## 2. Failure Modes & Fallback Behaviors
25: 
26: The pipeline is designed to "fail fast" and deterministically. If a generation run crashes, it is typically due to one of the following architectural failure modes.
27: 
28: ### A. Empty Layers
29: * **Cause:** The graph builder (pre-solver) applied constraints that were too strict, resulting in a specific beat (`time_index`) having zero valid `BeatState` nodes.
30: * **Detection:** Handled during problem construction.
31: * **Fallback Behavior:** The pipeline immediately raises an `SBContractError` ("SparseGraph must contain at least two layers" or similar reachability errors). The run is aborted before wasting compute on matrix math.
32: 
33: ### B. Solver Instability
34: * **Cause:** The iterative proportional fitting (Sinkhorn) within `sb.py` failed to converge. This occurs if the input distributions (`pi0`, `piT`) are heavily disjointed from the edge weights, causing extreme floating-point underflow.
35: * **Detection:** Tracked via `final_max_delta` against the configured `tolerance`.
36: * **Fallback Behavior:** If `iterations` hit the `max_iterations` ceiling without dipping below the tolerance threshold, the system raises an `SBSolverError` detailing the non-convergence to prevent generating mathematically unconfident music.
37: 
38: ### C. Decode Dead Ends
39: * **Cause:** The solver converged, but during Maximum A Posteriori (MAP) path extraction, the trace entered a state with zero valid outgoing edges (an absolute probability of 0.0).
40: * **Detection:** Handled during the backpointer reconstruction phase in `map_bridge_path`.
41: * **Fallback Behavior:** The system traps the dead end and raises a `ValueError` ("Bridge backpointer reconstruction failed" or "No outgoing bridge transitions").

(End of file - total 41 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Pro · 7.0s)

_Thinking:_

Now I have a very thorough understanding of the project. Let me read a few more source files to understand the SB solver and GTTM features since those are the core algorithms.

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\planning\\sb.py",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\planning\sb.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import logging
4: from dataclasses import dataclass
5: from math import isfinite
6: from typing import Dict, Mapping, Optional, Sequence, Tuple
7: 
8: import numpy as np
9: 
10: _logger = logging.getLogger(__name__)
11: 
12: from aimusic.core.config import SBBackend, SBConfig
13: from aimusic.core.core_types import BeatState, Edge, EndpointDistribution, Layer
14: from aimusic.planning.graph import SparseGraph
15: from aimusic.core.rng import RNGKey, random_unit
16: 
17: 
18: @dataclass(frozen=True)
19: class SBProblemDiagnostics:
20:     """Deterministic structural summary of an SB problem instance."""
21: 
22:     horizon_t: int
23:     layer_sizes: Tuple[int, ...]
24:     edge_counts_by_time: Tuple[int, ...]
25:     total_edge_count: int
26:     zero_outdegree_count: int
27:     zero_indegree_count: int
28:     pi0_support_size: int
29:     piT_support_size: int
30: 
31: 
32: @dataclass(frozen=True)
33: class SBProblem:
34:     """Solver-ready SB problem contract over a sparse BeatState graph."""
35: 
36:     graph: SparseGraph
37:     pi0: EndpointDistribution
38:     piT: EndpointDistribution
39:     sb_config: SBConfig
40:     diagnostics: SBProblemDiagnostics
41: 
42: 
43: @dataclass(frozen=True)
44: class SBConvergenceTrace:
45:     """Compact convergence metadata for SB solver iterations."""
46: 
47:     iterations: int
48:     converged: bool
49:     final_max_delta: float
50:     residual_history: Tuple[float, ...] = ()
51: 
52:     def __post_init__(self) -> None:
53:         if not isinstance(self.iterations, int) or self.iterations < 0:
54:             raise ValueError("iterations must be a non-negative int.")
55:         if not isinstance(self.converged, bool):
56:             raise TypeError("converged must be a bool.")
57:         if not isinstance(self.final_max_delta, (int, float)) or not isfinite(
58:             float(self.final_max_delta)
59:         ):
60:             raise ValueError("final_max_delta must be finite.")
61:         residual_history = tuple(float(item) for item in self.residual_history)
62:         for value in residual_history:
63:             if not isfinite(value):
64:                 raise ValueError("residual_history must contain only finite values.")
65:             if value < 0.0:
66:                 raise ValueError("residual_history must contain non-negative values.")
67:         object.__setattr__(self, "residual_history", residual_history)
68: 
69: 
70: @dataclass(frozen=True)
71: class BridgeMarginals:
72:     """Bridge mass diagnostics aligned with graph nodes and edges."""
73: 
74:     node_marginals_by_layer: tuple[tuple[float, ...], ...]
75:     edge_marginals_by_time: tuple[tuple[float, ...], ...]
76: 
77:     def __post_init__(self) -> None:
78:         node_layers = tuple(
79:             tuple(float(value) for value in layer) for layer in self.node_marginals_by_layer
80:         )

(Showing lines 1-80 of 1173. Use offset=81 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\scoring\\gttm_features.py",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\scoring\gttm_features.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from dataclasses import dataclass, field
4: from enum import Enum
5: from functools import lru_cache
6: from typing import Callable, Dict, List, Mapping, Optional
7: 
8: from aimusic.core.config import PriorWeights
9: from aimusic.core.core_types import BeatState
10: from aimusic.theory.tonal import (
11:     basic_space_distance,
12:     is_dominant,
13:     is_tonic_family,
14:     nearest_roots,
15:     tonal_distance,
16: )
17: from aimusic.core.vocab import (
18:     DEFAULT_VOCABULARIES,
19:     ChordToken,
20:     GrooveToken,
21:     HeadToken,
22:     KeyToken,
23:     MeterToken,
24:     RoleToken,
25:     Vocabularies,
26: )
27: 
28: 
29: # ==========================================
30: # 1. Legacy structural prototype
31: # Kept for the existing reduction-structure tests.
32: # ==========================================
33: @dataclass(frozen=True)
34: class MetricalGrid:
35:     beat_index: int
36:     level: int
37: 
38: 
39: @dataclass(frozen=True)
40: class MusicalEvent:
41:     root_pc: int
42:     quality: str
43:     bass_pc: int
44:     duration: float
45:     meter: MetricalGrid
46: 
47: 
48: @dataclass
49: class Group:
50:     level_name: str
51:     events: List[MusicalEvent] = field(default_factory=list)
52:     sub_groups: List["Group"] = field(default_factory=list)
53: 
54:     def get_all_events(self) -> List[MusicalEvent]:
55:         if not self.sub_groups:
56:             return self.events
57:         all_events: List[MusicalEvent] = []
58:         for sub_group in self.sub_groups:
59:             all_events.extend(sub_group.get_all_events())
60:         return all_events
61: 
62: 
63: @dataclass
64: class TimeSpanNode:
65:     head: Optional[MusicalEvent] = None
66:     children: List["TimeSpanNode"] = field(default_factory=list)
67: 
68: 
69: def reduce_time_span(group: Group) -> TimeSpanNode:
70:     """Convert a Group into a simplified time-span reduction tree."""
71:     node = TimeSpanNode()
72:     if not group.sub_groups:
73:         node.head = group.events[0]
74:         return node
75: 
76:     for sub_group in group.sub_groups:
77:         node.children.append(reduce_time_span(sub_group))
78: 
79:     node.head = node.children[0].head
80:     return node

(Showing lines 1-80 of 877. Use offset=81 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\planning\\candidates.py",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\planning\candidates.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from dataclasses import dataclass
4: from typing import Mapping, Optional, Sequence, Tuple, Iterator
5: import numpy as np
6: 
7: from aimusic.core.config import StyleConfig
8: from aimusic.core.core_types import BeatState
9: from aimusic.scoring.gttm_features import beats_per_bar, is_strong_beat
10: from aimusic.scoring.priors import NullPrior, Prior, PriorContext, PriorQuery, prior_logps
11: from aimusic.theory.tonal import get_fifth_steps, nearest_roots
12: from aimusic.core.vocab import ChordToken, DEFAULT_VOCABULARIES, GrooveToken, Vocabularies
13: 
14: 
15: LEGAL_ROLE_SUCCESSORS: Mapping[str, frozenset[str]] = {
16:     "hold": frozenset({"hold", "prep", "change"}),
17:     "prep": frozenset({"prep", "change", "cad"}),
18:     "change": frozenset({"hold", "change", "cad"}),
19:     "cad": frozenset({"hold", "prep"}),
20: }
21: 
22: ANCHOR_HEAD_LABELS = frozenset({"root", "third", "fifth", "seventh"})
23: APPROACH_HEAD_LABELS = frozenset({"upper_approach", "lower_approach"})
24: 
25: 
26: def _state_sort_key(state: BeatState) -> tuple[int, int, int, int, int, int, int, int]:
27:     return (
28:         state.meter_id,
29:         state.beat_in_bar,
30:         state.boundary_lvl,
31:         state.key_id,
32:         state.chord_id,
33:         state.role_id,
34:         state.head_id,
35:         state.groove_id,
36:     )
37: 
38: 
39: def _resolved_vocabs(vocabularies: Optional[Vocabularies]) -> Vocabularies:
40:     return DEFAULT_VOCABULARIES if vocabularies is None else vocabularies
41: 
42: 
43: def _resolved_style(style_config: Optional[StyleConfig]) -> StyleConfig:
44:     return StyleConfig() if style_config is None else style_config
45: 
46: 
47: def _resolved_prior(prior: Optional[Prior]) -> Prior:
48:     return NullPrior() if prior is None else prior
49: 
50: 
51: def _edo_size(vocabularies: Vocabularies) -> int:
52:     return len(vocabularies.keys)
53: 
54: 
55: def _meter_token(state: BeatState, vocabularies: Vocabularies):
56:     return vocabularies.meters.token_for_id(state.meter_id)
57: 
58: 
59: def _boundary_token(state: BeatState, vocabularies: Vocabularies):
60:     return vocabularies.boundaries.token_for_id(state.boundary_lvl)
61: 
62: 
63: def _role_label(state: BeatState, vocabularies: Vocabularies) -> str:
64:     return vocabularies.roles.token_for_id(state.role_id).label
65: 
66: 
67: def _head_label(state: BeatState, vocabularies: Vocabularies) -> str:
68:     return vocabularies.heads.token_for_id(state.head_id).label
69: 
70: 
71: def _key_root(state: BeatState, vocabularies: Vocabularies) -> int:
72:     return vocabularies.keys.token_for_id(state.key_id).root_pc
73: 
74: 
75: def _chord_token_by_id(chord_id: int, vocabularies: Vocabularies) -> ChordToken:
76:     return vocabularies.chords.token_for_id(chord_id)
77: 
78: 
79: def _groove_token_by_id(groove_id: int, vocabularies: Vocabularies) -> GrooveToken:
80:     return vocabularies.grooves.token_for_id(groove_id)

(Showing lines 1-80 of 587. Use offset=81 to continue.)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "D:\\@icog_projects\\musicGeneration\\aimusic\\planning\\graph.py",
  "limit": 80
}
```

**Output:**
```
<path>D:\@icog_projects\musicGeneration\aimusic\planning\graph.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import logging
4: from dataclasses import dataclass
5: from typing import Optional, Tuple
6: 
7: _logger = logging.getLogger(__name__)
8: 
9: from aimusic.planning.candidates import (
10:     CandidateGenerationResult,
11:     CandidateRejection,
12:     get_valid_next_states,
13:     is_legal_transition,
14: )
15: from aimusic.core.config import PriorWeights, SBConfig, StyleConfig
16: from aimusic.core.core_types import BeatState, Edge, Layer
17: from aimusic.scoring.priors import (
18:     NullPrior,
19:     Prior,
20:     PriorContext,
21:     PriorQuery,
22:     calculate_transition_log_weights,
23: )
24: from aimusic.theory.tonal import basic_space_distance, tonal_distance
25: from aimusic.core.vocab import DEFAULT_VOCABULARIES, Vocabularies
26: import numpy as np
27: 
28: def _state_sort_key(state: BeatState) -> tuple[int, int, int, int, int, int, int, int]:
29:     return (
30:         state.meter_id,
31:         state.beat_in_bar,
32:         state.boundary_lvl,
33:         state.key_id,
34:         state.chord_id,
35:         state.role_id,
36:         state.head_id,
37:         state.groove_id,
38:     )
39: 
40: 
41: def _edge_sort_key(edge: Edge) -> tuple[float, tuple[int, int, int, int, int, int, int, int]]:
42:     return (-edge.log_weight, _state_sort_key(edge.target))
43: 
44: 
45: def _resolved_vocabs(vocabularies: Optional[Vocabularies]) -> Vocabularies:
46:     return DEFAULT_VOCABULARIES if vocabularies is None else vocabularies
47: 
48: 
49: def _resolved_prior(prior: Optional[Prior]) -> Prior:
50:     return NullPrior() if prior is None else prior
51: 
52: 
53: def _edo_size(vocabularies: Vocabularies) -> int:
54:     return len(vocabularies.keys)
55: 
56: 
57: def _estimate_endpoint_distance(
58:     state: BeatState,
59:     end_layer: Layer,
60:     vocabularies: Vocabularies,
61:     edo: Optional[int] = None,
62: ) -> float:
63:     """Cheap distance-to-go heuristic used for K_max pruning."""
64:     if len(end_layer) == 0:
65:         return 0.0
66: 
67:     resolved_edo = _edo_size(vocabularies) if edo is None else edo
68:     source_key = vocabularies.keys.token_for_id(state.key_id)
69:     source_chord = vocabularies.chords.token_for_id(state.chord_id)
70: 
71:     distances = []
72:     for target in end_layer:
73:         target_key = vocabularies.keys.token_for_id(target.key_id)
74:         target_chord = vocabularies.chords.token_for_id(target.chord_id)
75:         harmonic = basic_space_distance(
76:             source_chord.root_pc,
77:             source_chord.quality,
78:             target_chord.root_pc,
79:             target_chord.quality,
80:             resolved_edo,

(Showing lines 1-80 of 470. Use offset=81 to continue.)
</content>
```

---

## Assistant (Build · DeepSeek V4 Pro · 102.6s)

_Thinking:_

Now I have a very thorough understanding of this project. Let me compile my comprehensive analysis for the user. I have all the information I need:

1. The project structure, type, and purpose
2. The technology stack (Python 3.11+, numpy, mido, pytest, flake8, mypy)
3. The system architecture (pipeline: configs -> endpoint planning -> sparse graph -> SB solver -> path extraction -> decode to score -> MIDI render)
4. Repository structure
5. Codebase understanding (core types, GTTM features, SB solver, candidate generation, etc.)
6. Installation workflow
7. Features breakdown
8. No database, no REST API
9. Security (standalone CLI, no auth needed)
10. Performance
11. The EPICs and roadmap

Let me write up the comprehensive analysis now.

Now I have a thorough understanding of the entire codebase. Here is the complete analysis:

---

# COMPREHENSIVE PROJECT ANALYSIS: `aimusic`

---

## 1. PROJECT OVERVIEW (Non-Technical)

**What it does:** Generates original instrumental music (progressive rock / jazz fusion style) automatically — 5 to 15 minute pieces that actually make structural sense (verses, choruses, tension arcs), not just random notes.

**Real-world analogy:** Imagine a master jazz composer who can write down a full piece just by being told: "Start with a calm intro in 4/4, end with a dramatic cadence, make it about 8 bars long, use a straight groove." That's what this tool does — it's an algorithmic composer.

**Who uses it:**
- Music researchers studying algorithmic composition
- Game developers needing royalty-free background music
- Musicians seeking AI-generated inspiration/starting points
- Researchers in computational creativity

**Output:** A `.mid` (MIDI) file that can be opened in any DAW (Logic, Ableton, FL Studio) and played back with virtual instruments.

---

## 2. PROJECT PURPOSE AND VISION

**Main goal:** Generate long-form, structurally coherent symbolic music using a hybrid approach: classical music theory rules + modern mathematical optimization (Schrödinger Bridge).

**What makes it different:**
- Not a black-box neural network that memorizes patterns — it uses **music theory rules** (GTTM — Generative Theory of Tonal Music) to ensure coherence
- Uses **Schrödinger Bridge inference** — a mathematical technique from optimal transport theory — to "connect" a start passage to an end passage smoothly
- Supports **any tuning system** (12-EDO standard, 19-EDO microtonal, etc.) via a single config parameter
- Plans the whole piece as a **graph of possible musical states**, then finds the optimal path through it

**If this didn't exist:** You'd have no open-source tool that combines classical music theory with modern stochastic optimal control to generate structurally sound long-form music.

---

## 3. TECHNOLOGY STACK ANALYSIS

| Technology | Role | Why chosen |
|---|---|---|
| **Python 3.11+** | Primary language | Fast iteration, rich math ecosystem, low barrier for contributors |
| **NumPy** | Numerical computation | Sparse matrix operations for the Schrödinger Bridge solver (log-space Sinkhorn algorithm); JAX-compatible design for future GPU acceleration |
| **mido** | MIDI I/O | Reads/writes `.mid` files; handles multi-track, tempo, program changes, pitch bends (including MPE microtonal) |
| **pytest** | Testing framework | 19 test files covering all modules; fast, standard, well-supported |
| **flake8** | Linting | Catches logic errors (F rules) and syntax errors (E999) |
| **mypy** | Static type checking | Ensures type safety across frozen dataclasses and protocol interfaces |
| **setuptools** | Build/packaging | Standard Python packaging via `pyproject.toml` |
| **GitHub Actions** | CI/CD | Auto-runs lint, typecheck, and tests on push/PR |

**No database, no web server, no Docker** — this is a pure computational CLI tool.

---

## 4. SYSTEM ARCHITECTURE

### High-Level Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                        CLI (argparse)                            │
│                  generate | export | inspect                     │
└──────────────────────────┬───────────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────────┐
│                   ORCHESTRATION (plans.py)                        │
│         run_method_a(): wires the full pipeline                  │
└──────────────────────────┬───────────────────────────────────────┘
                           │
    ┌──────────────────────┼──────────────────────┐
    ▼                      ▼                      ▼
┌──────────┐    ┌──────────────────┐    ┌──────────────────┐
│ ENDPOINT │    │  SPARSE GRAPH    │    │  SCHRÖDINGER     │
│  PLANS   │    │  CONSTRUCTION    │    │  BRIDGE SOLVER   │
│ plans.py │───▶│  graph.py        │───▶│  sb.py           │
│          │    │  + candidates.py │    │  (log-space      │
│          │    │  + priors.py     │    │   Sinkhorn)      │
└──────────┘    └──────────────────┘    └────────┬─────────┘
                                                 │
                      ┌──────────────────────────▼──────────┐
                      │  PATH EXTRACTION (MAP or SAMPLING)  │
                      └──────────────────────────┬──────────┘
                                                 │
                      ┌──────────────────────────▼──────────┐
                      │  DECODER (decode.py)                │
                      │  BeatState path → 4-track Score     │
                      │  (drums, bass, comping, lead)        │
                      └──────────────────────────┬──────────┘
                                                 │
                      ┌──────────────────────────▼──────────┐
                      │  MIDI RENDER (render/midi_render.py)│
                      │  Score → .mid file + manifest       │
                      └─────────────────────────────────────┘

SUPPORTING LAYERS:
┌──────────────────────────────────────────────────────────────┐
│  SCORING LAYER            │  MUSIC THEORY LAYER               │
│  gttm_features.py (17     │  theory/edo.py (EDO math)         │
│  feature functions)       │  theory/tonal.py (chords, tonal   │
│  priors.py (prior         │    distances, Lerdahl space)      │
│  interfaces)              │                                   │
└──────────────────────────────────────────────────────────────┘
┌──────────────────────────────────────────────────────────────┐
│  CORE DOMAIN LAYER                                           │
│  core/config.py   core/core_types.py   core/vocab.py         │
│  core/rng.py      core/diagnostics.py                        │
└──────────────────────────────────────────────────────────────┘
```

### Request/Response Lifecycle (user action → MIDI output)

1. **User runs CLI:** `python -m aimusic.app.cli generate --seed 11 --beats 8 --meter 4/4`
2. **CLI parses args** and builds `EDOConfig`, `StyleConfig`, `DecodeConfig`, etc.
3. **`run_method_a()`** (orchestrator) is called with a `MethodARunConfig`
4. **Step 1 — Endpoint Planning:** Generates a start `EndpointDistribution` and end `EndpointDistribution` — these are probability distributions over possible musical states at beat 0 and beat T
5. **Step 2 — Graph Construction:** For each beat t=0..T, generates candidate `BeatState`s (meter, key, chord, role, boundary, head, groove) using hard-gating rules. Connects valid transitions as edges with weights = `λ_data * logp_data − λ_gttm * E_gttm`
6. **Step 3 — Schrödinger Bridge:** Runs iterative proportional fitting (log-space Sinkhorn) to find transition probabilities that satisfy both the prior (edge weights) and the endpoint constraints
7. **Step 4 — Path Extraction:** Either Maximum A Posteriori (MAP) path or random sampling from the conditioned distribution
8. **Step 5 — Decode:** Converts the `BeatState` sequence into a 4-track `Score` (bass, comping, lead, drums) with actual note pitches, velocities, and timings
9. **Step 6 — MIDI Render:** Converts `NoteEvent` objects to MIDI messages (Note On/Off, program changes, tempo, pitch bends for microtonal)
10. **Output:** Three files — `*_score.json`, `*.mid`, `*_manifest.json`

---

## 5. REPOSITORY STRUCTURE DEEP DIVE

### `aimusic/core/` — Foundation Layer

| File | Purpose | Key contents |
|---|---|---|
| `config.py` | 7 frozen dataclasses + 5 enums defining all configuration | `EDOConfig`, `StyleConfig`, `PriorWeights`, `SBConfig`, `DecodeConfig`, `PlanConfig`, `NeuralPriorConfig` |
| `core_types.py` | Canonical immutable data types | `BeatState` (8 token IDs), `NoteEvent` (6 fields: ton, toff, h, v, e, track), `Score`, `Layer`, `Edge`, `EndpointDistribution` |
| `vocab.py` | Token vocabularies for all musical categories | `MeterToken`, `BeatPositionToken`, `BoundaryToken`, `KeyToken`, `ChordToken`, `RoleToken`, `HeadToken`, `GrooveToken`; `build_default_vocabularies()` |
| `rng.py` | Deterministic random number generation | `RNGKey` (JAX-style explicit RNG threading), `random_unit()`, `randint()`, `choice()`, `shuffle()` |
| `diagnostics.py` | Pipeline introspection structures | `StructuralDiagnostics`, `SBDiagnostics`, `RunManifest`, tension curve computation |

### `aimusic/theory/` — Music Theory Engine

| File | Purpose |
|---|---|
| `edo.py` | EDO pitch math: `pitch_class()` (mod N), `to_midi()` for 12-EDO direct mapping and N-EDO MPE microtonal rendering |
| `tonal.py` | Chord templates (20+ qualities), functional classifiers (`is_dominant`, `is_tonic_family`), **Lerdahl's Tonal Pitch Space** `tonal_distance()`, `basic_space_distance()`, LRU-cached |

### `aimusic/scoring/` — Scoring & Priors

| File | Purpose |
|---|---|
| `gttm_features.py` | **EPIC 2** — 17 registered GTTM feature functions across 6 families: meter, grouping, harmonic, prolongational role, melodic head, groove. `calculate_gttm_energy()`, `feature_registry` |
| `priors.py` | **EPIC 3** — Prior protocol interfaces: `NullPrior` (constant 0), `NeuralPrior` (placeholder for future model), `calculate_transition_log_weight()` — the edge scoring formula |
| `rhythm_features.py` | Compatibility facade wrapping `gttm_features.py` for legacy rhythm tests |

### `aimusic/planning/` — Planning & Optimization

| File | Purpose |
|---|---|
| `candidates.py` | **EPIC 4** — Hard-gating rules for legal BeatState transitions, proposal functions for each dimension, `get_valid_next_states()`, `is_legal_transition()` |
| `graph.py` | **EPIC 4** — Sparse layered graph construction: `build_sparse_graph()`, edge pruning by `K_max`/`D_max`, endpoint-aware pruning |
| `sb.py` | **EPIC 5** — Schrödinger Bridge solver: `solve_sb()` (log-space Sinkhorn/iterative proportional fitting), `map_bridge_path()` (Viterbi-style MAP), `sample_bridge_path()`, rigorous contract validation |
| `plans.py` | **EPIC 6** — Method A orchestration: `run_method_a()` wires endpoint generation → graph → SB solve → path extraction → decode → MIDI render |

### `aimusic/decode.py` — Decoder

| File | Purpose |
|---|---|
| `decode.py` | **EPIC 7** — Converts BeatState path to multi-track Score. Four generators: `generate_bass_events()`, `generate_comping_events()`, `generate_lead_events()`, `generate_drum_events()`. `decode_path_to_score()` assembles all tracks. |

### `aimusic/render/` — Output

| File | Purpose |
|---|---|
| `midi_render.py` | **EPIC 8** — `render_midi()`: 12-EDO direct channel mapping, N-EDO MPE microtonal pitch bends, multitrack MIDI with program changes, velocity, timbre (CC74), aftertouch |

### `aimusic/app/` — Entry Points

| File | Purpose |
|---|---|
| `cli.py` | **EPIC 9** — Three subcommands: `generate`, `export`, `inspect`. Full argparse interface with `--seed`, `--beats`, `--meter`, `--edo`, `--sample-path`, track instrument overrides |
| `main.py` | Entry point: `main()` delegates to CLI, `run_edo_demo()` for quick demos |

### `tests/` — 19 test files covering every module

### Configuration files:
- `pyproject.toml` — build system, pytest config
- `requirements.txt` — numpy, mido, pytest, flake8, mypy
- `.flake8` — lint rules
- `mypy.ini` — type checking config
- `.github/workflows/ci.yml` — CI pipeline

---

## 6. CODEBASE UNDERSTANDING

### Most Important Files (ranked)

1. **`aimusic/planning/sb.py`** (1173 lines) — The heart of the system. Implements the Schrödinger Bridge solver using log-space iterative proportional fitting (Sinkhorn). This is the most mathematically sophisticated module.

2. **`aimusic/planning/plans.py`** (680 lines) — The orchestrator that wires the entire pipeline together. `run_method_a()` is THE main entrypoint.

3. **`aimusic/scoring/gttm_features.py`** (877 lines) — 17 feature functions that encode music theory rules as energy scores. This is where musical "correctness" lives.

4. **`aimusic/planning/candidates.py`** (587 lines) — Hard-gating rules that determine what musical states are legal at each beat. The combinatorial engine.

5. **`aimusic/core/core_types.py`** (406 lines) — `BeatState`, `NoteEvent`, `Score` — the fundamental data structures everything else operates on.

6. **`aimusic/decode.py`** (514 lines) — Converts abstract BeatState sequences into concrete notes. The bridge between "planning" and "sound."

7. **`aimusic/render/midi_render.py`** (488 lines) — Converts symbolic scores into actual MIDI files.

### Design Patterns Used

- **Immutability everywhere:** All data classes are `frozen=True`. States are never mutated — new instances are created. This is the functional programming paradigm.
- **Protocol interfaces:** `Prior`, `BatchedPrior`, `NeuralPriorModel` — pluggable components through Python's structural typing (Protocol).
- **Explicit dependency injection:** No global state. RNG keys, configs, and vocabularies are passed explicitly.
- **Factory functions:** `build_default_vocabularies()`, `build_sparse_graph()`, `build_sb_problem()` — creation logic separated from data types.
- **Strategy pattern:** The `Prior` protocol allows swapping between `NullPrior` (algorithmic mode) and `NeuralPrior` (hybrid mode).
- **Chain of responsibility:** The pipeline itself: config → plan → graph → SB → extract → decode → render.
- **LRU caching:** Used in `tonal.py` for expensive tonal distance computations.

### Main Execution Flow (step-by-step)

```
CLI.parse_args()
  → _build_edo(), _build_style_config(), _build_decode_config()
  → _build_plan_config()
  → RNGKey.from_seed(seed)
  → run_method_a(MethodARunConfig(
        total_beats=N,
        style_config=...,
        sb_config=...,
        decode_config=...,
        ...
    ))
    ├── generate_start_endpoint_distribution()
    │     → Sample initial BeatState from configured priors/rules
    ├── generate_end_endpoint_distribution()
    │     → Sample target BeatState from configured priors/rules
    ├── build_sparse_graph(layers)
    │     ├── For each time step t:
    │     │   ├── get_valid_next_states()  [candidates.py]
    │     │   │   ├── Propose meter, boundary, role, key, chord, head, groove
    │     │   │   └── Apply hard-gating rules (is_legal_transition)
    │     │   ├── Score all valid edges:
    │     │   │   └── calculate_transition_log_weights() [priors.py]
    │     │   │       = λ_data * logp_data − λ_gttm * E_gttm
    │     │   └── Prune by K_max (per layer) and D_max (per source)
    │     └── Return SparseGraph(layers, edges, diagnostics)
    ├── build_sb_problem(graph, pi0, piT, sb_config)
    ├── solve_sb(problem, rng_key)
    │     ├── Initialize forward/backward marginals
    │     ├── Loop (Sinkhorn iterations):
    │     │   ├── Forward pass: update using pi0 constraint
    │     │   └── Backward pass: update using piT constraint
    │     └── Check convergence (max_delta < tolerance)
    ├── map_bridge_path() OR sample_bridge_path()
    │     ├── Viterbi-style backpointer reconstruction (MAP)
    │     └── Returns: tuple of BeatState for each time step
    ├── decode_path_to_score(path, vocabularies, decode_config)
    │     ├── generate_bass_events()  → root/fifth patterns
    │     ├── generate_comping_events() → chord voicings
    │     ├── generate_lead_events() → melodic line
    │     └── generate_drum_events() → kick/snare/hat
    │     └── Return Score(note_events, ticks_per_beat, tempo_bpm)
    └── render_midi(score, ...)
          → .mid file + manifest
```

### Key Algorithm: Schrödinger Bridge Solver

The SB solver (`sb.py`) solves the **Schrödinger Bridge problem** over a discrete state space:

Given:
- A prior Markov transition kernel `K(s→s')` (derived from GTTM energy + data prior)
- Start distribution `π₀` and end distribution `π_T` over musical states
- Find: The Markov bridge `P*(s→s')` that is closest to the prior (in KL divergence) while respecting the endpoint constraints

The algorithm used is **iterative proportional fitting** (Sinkhorn) in log-space:
1. Initialize `B(s→s') = K(s→s')` for all edges
2. **Forward pass:** Scale each row so marginals match `π₀`
3. **Backward pass:** Scale each column so marginals match `π_T`
4. Repeat until convergence (max_delta < tolerance)
5. Extract MAP path via Viterbi-style backpointers

---

## 7. INSTALLATION AND DEVELOPMENT WORKFLOW

```bash
# 1. Clone
git clone https://github.com/iCog-Labs-Dev/musicGeneration.git
cd musicGeneration

# 2. Virtual environment
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Linux/Mac:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
pytest

# 5. Generate music!
python -m aimusic.app.cli generate \
  --seed 11 \
  --beats 8 \
  --meter 4/4 \
  --groove-family straight \
  --tempo-bpm 120 \
  --out ./outputs

# 6. Inspect a run
python -m aimusic.app.cli inspect ./outputs/*_manifest.json

# 7. Re-export a score to MIDI with different instruments
python -m aimusic.app.cli export ./outputs/*_score.json \
  --out ./outputs/new.mid \
  --track-program lead=88
```

**CI commands:**
```
flake8 aimusic tests        # Lint
mypy                        # Typecheck
python -m unittest discover -s tests -p "test_*.py"  # Tests (CI)
pytest                      # Tests (local)
```

---

## 8. FEATURES BREAKDOWN

### Feature 1: Multi-EDO Support (12-EDO & 19-EDO)
- **Files:** `theory/edo.py`, `theory/tonal.py`, `core/vocab.py`
- **What it does:** All pitch math uses configurable `N` (divisions per octave). Chord templates and tonal distances work for any EDO size.
- **How:** `EDO.pitch_class(x) = x % N`, `EDO.to_midi()` handles 12-EDO direct mapping and N-EDO MPE pitch bends.

### Feature 2: GTTM Structural Energies
- **Files:** `scoring/gttm_features.py` (877 lines)
- **What it does:** Computes a scalar energy for every state transition based on 17 music theory rules organized in 6 families.
- **The 6 families:** Meter (4 features), Grouping (3), Harmonic (4), Prolongational Role (2), Melodic Head (2), Groove (2)
- **How:** Each feature function returns a float [0,1] penalty. `Egttm = sum(weight_i * feature_i)`. Lower = more "correct."

### Feature 3: Sparse Graph Construction
- **Files:** `planning/candidates.py`, `planning/graph.py`
- **What it does:** Builds a layered directed acyclic graph where each layer represents all possible musical states at a given beat.
- **Hard-gating rules:** Role transitions (`hold→prep`, `prep→cad`, etc.), beat position legality, boundary constraints, groove family continuity.
- **Pruning:** `K_max` limits states per layer, `D_max` limits outgoing edges per state.

### Feature 4: Schrödinger Bridge Inference
- **Files:** `planning/sb.py` (1173 lines)
- **What it does:** Finds the optimal transition distribution connecting start and endpoint distributions.
- **Key API:** `solve_sb()`, `map_bridge_path()`, `sample_bridge_path()`, `build_sb_problem()`

### Feature 5: Multi-track Decoding
- **Files:** `decode.py` (514 lines)
- **What it does:** Converts abstract BeatState → concrete 4-track score with bass (root/fifth patterns), comping (chord voicings with voice-leading), lead (melody anchored to chord tones), and drums (kick/snare/hat patterns based on groove family).

### Feature 6: MIDI Rendering
- **Files:** `render/midi_render.py`
- **What it does:** Renders `Score` to `.mid` with multi-track support, program changes, MPE pitch bends for microtonal, per-note expressive controls (velocity, timbre CC74, aftertouch).

---

## 9. DATABASE UNDERSTANDING

**There is no database.** The project is purely computational. All data flows through immutable dataclasses:
- `BeatState` → single beat's musical state (8 integer token IDs)
- `NoteEvent` → single note (onset, offset, pitch, velocity, tuning, track)
- `Score` → collection of `NoteEvent`s + metadata
- `Layer` / `Edge` → graph structure
- `RunManifest` → serialized diagnostics (JSON)

Serialization to JSON is used for persistence (`*_score.json`, `*_manifest.json`), not a database.

---

## 10. API UNDERSTANDING

**No REST API.** The only API is the internal Python interface:

- `Prior` protocol: `logp_next(prev_state, next_state, t, context) → float` — pluggable transition scoring
- `run_method_a()` — the main generation orchestrator
- `decode_path_to_score()` — BeatState → Score
- `render_midi()` — Score → MIDI bytes/file

The CLI is the external interface (`generate`, `export`, `inspect`).

---

## 11. SECURITY ANALYSIS

Since this is a local CLI tool with no network exposure:

- **Authentication/Authorization:** Not applicable (local tool)
- **Data protection:** No user data is collected or stored outside local files
- **Input validation:** Strong — all config dataclasses have `__post_init__` validation; all functions validate inputs with explicit type/value checking
- **Potential risks:** Minimal. The only external input is MIDI file reading via `mido`, and user-provided JSON manifests
- **Best practices followed:** Immutability reduces state-related bugs; explicit RNG threading ensures reproducibility; pure functions minimize side effects

---

## 12. PERFORMANCE ANALYSIS

**Current state (short pieces):**
- For `--beats 8` with typical `K_max=200, D_max=20`: runs in under a second
- The SB solver is O(T × K × D) per Sinkhorn iteration, converging in typically 10-50 iterations

**Bottlenecks as pieces grow:**
- **Candidate generation:** Combinatorial explosion in state space (8 dimensions). Mitigated by hard-gating rules and pruning.
- **SB solver:** O(T × K²) in worst case. The log-space implementation with NumPy is efficient for moderate sizes.
- **Graph construction:** Edge scoring calls GTTM features (potentially expensive tonal distances). LRU caching helps.

**Scalability path to 5-15 minute pieces (EPIC 10):**
- Section-wise SB solving (split long piece into sections, solve independently, stitch)
- Method B (mirror structure: start→middle, middle→end)
- JAX backend for GPU-accelerated Sinkhorn iterations on larger graphs

---

## 13. PRESENTATION SCRIPTS

### A) 2-Minute Non-Technical Explanation

> "We built an algorithmic music composer. You give it a few instructions — like the time signature, the groove style, and how long the piece should be — and it generates a complete, original piece of music as a MIDI file. What makes it special is that the music actually sounds structured — it has verses and choruses, tension and release, not just random notes. It does this by combining classical music theory rules (the kind taught in conservatories) with advanced mathematics from control theory. Think of it like a GPS for music: you tell it where to start and where to end, and it finds the most musical path between those two points."

### B) 5-Minute Technical Interview Explanation

> "This is a symbolic music generation system built in Python 3.11+ using a functional programming style. The core algorithm is a discrete Schrödinger Bridge — a stochastic optimal control problem solved via iterative proportional fitting (Sinkhorn) in log-space. The system represents musical state at each beat as a `BeatState` token — an 8-tuple covering meter, beat position, boundary, key, chord, prolongational role, melodic head, and groove. The pipeline: (1) generate start and end distributions over `BeatState`s, (2) build a sparse layered graph of candidate states with hard-gating rules from music theory, (3) score edges using a weighted combination of a data prior and 17 GTTM-inspired feature energies, (4) solve the Schrödinger Bridge to find optimal transition probabilities, (5) extract a path via Viterbi-style MAP or weighted sampling, (6) decode the abstract path into a concrete 4-track score (bass, comping, lead, drums), (7) render to MIDI. The system is EDO-agnostic — supports 12-EDO and 19-EDO via a single config parameter. The prior interface is pluggable: currently `NullPrior` for algorithmic mode, with a `NeuralPrior` seam for future integration of learned models."

### C) 15-Minute Detailed Engineering Presentation

**Slide 1: Problem Statement**
- Generating long-form music (5-15 min) that maintains structural coherence is hard
- Pure neural approaches often produce derivative, wandering output
- Need: explicit structure constraints + flexible stochastic optimization

**Slide 2: Core Idea — Schrödinger Bridge Over Musical State Space**
- Musical piece = trajectory through BeatState space
- Start and end distributions encode the desired beginning and ending musical context
- Prior transition kernel encodes music theory constraints (GTTM) and optionally learned preferences
- SB finds the Markov bridge closest to the prior that satisfies the endpoint constraints

**Slide 3: Data Model**
- `BeatState`: 8 integer token IDs (frozen dataclass, hashable, immutable)
- `NoteEvent`: 6 fields — ton, toff, pitch height, velocity, EDO info, track
- `Score`: immutable collection of `NoteEvent`s
- `Layer`: ordered collection of `BeatState`s at one time step
- `Edge`: directional transition with log-weight

**Slide 4: Architecture — 7-layer pipeline**
- core/ — configs, types, vocabularies, RNG
- theory/ — EDO math, tonal system (Lerdahl's Tonal Pitch Space)
- scoring/ — GTTM features (17 functions, 6 families), prior interfaces
- planning/ — candidates, graph construction, SB solver, orchestration
- decode.py — BeatState → Score (4 tracks)
- render/ — Score → MIDI
- app/ — CLI

**Slide 5: GTTM Energy Library**
- 6 feature families: meter, grouping, harmonic, prolongational role, melodic head, groove
- Each feature: function `f(prev, next, t) → float [0,1]` (penalty)
- Weighted sum: `Egttm = Σ w_i * f_i`
- Edge weight: `λ_data * logp − λ_gttm * Egttm`

**Slide 6: Candidate Generation & Graph Construction**
- Hard-gating rules enforce structural constraints (legal role transitions, beat positions, etc.)
- Combinatorial expansion across 8 dimensions, then deduplication
- Pruning: `K_max` per layer, `D_max` per source state, endpoint-aware distance pruning

**Slide 7: SB Solver — Implementation Details**
- Log-space Sinkhorn: `logsumexp`, `reduce_by_source`, `reduce_by_target`
- Underflow protection via log-domain operations
- Convergence: `max_delta < tolerance`
- Contract validation: reachability checks, dimensionality alignment
- Path extraction: Viterbi backpointers (MAP) or random sampling

**Slide 8: Decoder & MIDI Render**
- Bass: root/fifth patterns, register-aware
- Comping: chord voicings with voice-leading optimization
- Lead: head-anchored melody with leap clamping
- Drums: kick/snare/hat patterns from groove family
- MIDI: 12-EDO direct, N-EDO MPE pitch bends, multitrack, expressive controls

**Slide 9: Current Status & Future**
- EPICs 1-9 complete (~5,500 lines)
- EPIC 10 pending: long-form scaling (section-wise SB), Method B, neural prior integration
- JAX backend possible for GPU acceleration of Sinkhorn

---

## 14. LEARNING ROADMAP

### Beginner Concepts (start here)
- Python dataclasses (`frozen=True`) and immutability
- Music theory basics: time signatures, keys, chords, roles (tonic/dominant/subdominant)
- What MIDI is and how it represents music
- EDO (Equal Divisions of the Octave) — 12-EDO vs microtonal

### Intermediate Concepts
- Functional programming in Python: pure functions, no side effects, explicit state
- Graph algorithms: DAG construction, topological ordering, path extraction
- Probability distributions over discrete spaces
- Lerdahl's Generative Theory of Tonal Music (GTTM) — grouping structure, time-span reduction, prolongational reduction

### Advanced Concepts
- **Schrödinger Bridge problem:** Optimal transport / stochastic control — finding a Markov process that connects two distributions while staying close to a prior
- **Sinkhorn algorithm:** Iterative proportional fitting for matrix scaling
- **Log-space numerics:** Underflow protection, logsumexp trick
- **Viterbi algorithm:** MAP path extraction in a probabilistic graphical model
- **Tonal Pitch Space:** Lerdahl's geometric model of harmonic distance
- **MPE (MIDI Polyphonic Expression):** Microtonal pitch bending per note

### Technologies to Master
- NumPy (sparse operations, log-domain math)
- mido (MIDI protocol, MPE)
- mypy (structural typing, Protocols)
- pytest (fixtures, parameterized tests)

---

## 15. FINAL SUMMARY

| Aspect | Summary |
|---|---|
| **Project purpose** | Generate 5-15 minute structurally coherent symbolic music (progressive rock / jazz fusion) using GTTM music theory rules + Schrödinger Bridge optimization |
| **Architecture** | 7-layer pipeline: configs → endpoint plans → sparse graph → SB solver → path extraction → decode to Score → MIDI render |
| **Key technologies** | Python 3.11+, NumPy, mido, pytest, flake8, mypy |
| **Key algorithms** | Sinkhorn (iterative proportional fitting in log-space), Viterbi path extraction, Lerdahl's Tonal Pitch Space |
| **Design philosophy** | Functional style: immutable dataclasses, pure functions, explicit RNG threading, protocol interfaces for pluggable components |
| **Main challenges** | Scaling SB solver for 5-15 min pieces (combinatorial state space), maintaining musical coherence without neural priors, supporting arbitrary EDO systems |
| **Codebase size** | ~5,500 lines across 15 source modules + 19 test files |
| **Status** | EPICs 1-9 complete (MVP); EPIC 10 (long-form scaling, Method B, neural prior) pending |

### Your Understanding Checklist
- [ ] Can explain what a `BeatState` is and its 8 fields
- [ ] Can trace the full pipeline from CLI command to MIDI file
- [ ] Understands why frozen dataclasses and pure functions are used
- [ ] Can explain the GTTM energy formula and its 6 feature families
- [ ] Understands the SB solver at a high level (Sinkhorn, log-space)
- [ ] Knows the difference between Method A (start→end bridge) and Method B (start→middle→end)
- [ ] Can run tests (`pytest`) and generate a piece (`python -m aimusic.app.cli generate`)
- [ ] Understands how EDO generality works (configurable N instead of hard-coded 12)
- [ ] Knows the pluggable Prior interface (`NullPrior` vs `NeuralPrior`)

---

