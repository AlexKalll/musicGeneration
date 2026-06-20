# Codebase go-through

**Session ID:** ses_16457e955ffeRJA3s2a79pCGhx
**Created:** 6/6/2026, 9:39:04 AM
**Updated:** 6/8/2026, 8:47:20 AM

---

## User

/analyse this my codebase here in this project in detail without any edits as I just forked and cloned from (venvwsl) kalfarm@DESKTOP-JQGP4NU:/mnt/c/Users/kalfarm/.config/musicGeneration$ git remote -v
origin  git@github.com:AlexKalll/musicGeneration.git (fetch)
origin  git@github.com:AlexKalll/musicGeneration.git (push)
upstream        https://github.com/iCog-Labs-Dev/musicGeneration.git (fetch)
upstream        https://github.com/iCog-Labs-Dev/musicGeneration.git (push)
(venvwsl) kalfarm@DESKTOP-JQGP4NU:/mnt/c/Users/kalfarm/.config/musicGeneration$ . and I plan to use the ~/venvwsl  for python env for thip project, but since I don't understand the whole project from scratch I want you to teach me from scratch to the end in detail each and everything and with a mechanism to move to that source code when I click what you provide 

---

## Assistant (Build · DeepSeek V4 Flash Free · 4.6s)

_Thinking:_

The user wants me to analyze their project in detail, starting from the very beginning. They want to understand everything about the codebase. Let me first explore the project structure comprehensively and then provide a detailed walkthrough.

Let me start by examining the project structure.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration</path>
<type>directory</type>
<entries>
.flake8
.git/
.github/
.gitignore
.mypy_cache/
.pytest_cache/
aimusic.egg-info/
aimusic/
epics_and_phases.md
mypy.ini
notebooks/
outputs/
pyproject.toml
readme.md
requirements.txt
session-ses_18a6.md
tests/
wheels/

(18 entries)
</entries>
```

**Tool: bash**

**Input:**
```json
{
  "command": "find /mnt/c/Users/kalfarm/.config/musicGeneration -maxdepth 2 -type f | head -80",
  "description": "List project files top 2 levels"
}
```

**Output:**
```
/mnt/c/Users/kalfarm/.config/musicGeneration/.flake8
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/COMMIT_EDITMSG
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/config
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/description
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/FETCH_HEAD
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/HEAD
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/index
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/opencode
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/ORIG_HEAD
/mnt/c/Users/kalfarm/.config/musicGeneration/.git/packed-refs
/mnt/c/Users/kalfarm/.config/musicGeneration/.gitignore
/mnt/c/Users/kalfarm/.config/musicGeneration/.mypy_cache/.gitignore
/mnt/c/Users/kalfarm/.config/musicGeneration/.mypy_cache/CACHEDIR.TAG
/mnt/c/Users/kalfarm/.config/musicGeneration/.pytest_cache/.gitignore
/mnt/c/Users/kalfarm/.config/musicGeneration/.pytest_cache/CACHEDIR.TAG
/mnt/c/Users/kalfarm/.config/musicGeneration/.pytest_cache/README.md
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/decode.py
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/__init__.py
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info/dependency_links.txt
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info/PKG-INFO
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info/requires.txt
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info/SOURCES.txt
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info/top_level.txt
/mnt/c/Users/kalfarm/.config/musicGeneration/epics_and_phases.md
/mnt/c/Users/kalfarm/.config/musicGeneration/mypy.ini
/mnt/c/Users/kalfarm/.config/musicGeneration/notebooks/01_generate_and_play.ipynb
/mnt/c/Users/kalfarm/.config/musicGeneration/notebooks/generate_and_play.py
/mnt/c/Users/kalfarm/.config/musicGeneration/outputs/notebook_42.wav
/mnt/c/Users/kalfarm/.config/musicGeneration/pyproject.toml
/mnt/c/Users/kalfarm/.config/musicGeneration/readme.md
/mnt/c/Users/kalfarm/.config/musicGeneration/requirements.txt
/mnt/c/Users/kalfarm/.config/musicGeneration/session-ses_18a6.md
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_candidates.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_config.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_core_types.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_decode.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_graph.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_gttm.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_gttm_beatstate.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_midi_render.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_plans.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_priors.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_rhythm.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_rng.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_sb.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_tonal.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/test_vocab.py
/mnt/c/Users/kalfarm/.config/musicGeneration/tests/__init__.py
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/AGENTS.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/AI Music Generation Dev Plan.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/AI Music Generation Dev Plan.pdf
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/contribution_guide.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/gttm_sb_midi_edo_notes.pdf
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/project_explaination_1st.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/reporting_guide.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/session-ses_18a6.md
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels/Software Design GTTM SB.pdf

```

**Tool: bash**

**Input:**
```json
{
  "command": "find /mnt/c/Users/kalfarm/.config/musicGeneration -maxdepth 1 -type d",
  "description": "List top-level directories"
}
```

**Output:**
```
/mnt/c/Users/kalfarm/.config/musicGeneration
/mnt/c/Users/kalfarm/.config/musicGeneration/.git
/mnt/c/Users/kalfarm/.config/musicGeneration/.github
/mnt/c/Users/kalfarm/.config/musicGeneration/.mypy_cache
/mnt/c/Users/kalfarm/.config/musicGeneration/.pytest_cache
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic
/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic.egg-info
/mnt/c/Users/kalfarm/.config/musicGeneration/notebooks
/mnt/c/Users/kalfarm/.config/musicGeneration/outputs
/mnt/c/Users/kalfarm/.config/musicGeneration/tests
/mnt/c/Users/kalfarm/.config/musicGeneration/wheels

```

---

## Assistant (Build · DeepSeek V4 Flash Free · 3.4s)

_Thinking:_

Let me now read the key files to understand the project.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/readme.md"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/readme.md</path>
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
154: ## 5. Conceptual Pipeline
155: 
156: The system is organized as a layered generation pipeline.
157: 
158: A typical run follows this sequence:
159: 
160: ```text
161: Configs + vocabularies + priors
162: -> endpoint plan, Method A or Method B
163: -> build sparse layered graph of BeatState candidates
164: -> solve Schrödinger Bridge on that graph
165: -> sample or MAP a BeatState trajectory
166: -> decode BeatState trajectory to multi-track symbolic Score
167: -> render Score to MIDI using aimusic.render
168: ```
169: 
170: ---
171: 
172: ## 6. Core Representations
173: 
174: ### 6.1 EDO Configuration
175: 
176: Pitch classes are represented in `Z_N`, where `N` is the number of equal divisions of the octave.
177: 
178: Pitch heights are represented as integers measured in EDO steps.
179: 
180: Examples:
181: 
182: - `N = 12` for 12-EDO
183: - `N = 19` for 19-EDO
184: 
185: ### 6.2 Beat-Level Structural State
186: 
187: The beat-level structural state is represented using `BeatState`.
188: 
189: A `BeatState` is a compact token-based representation of the musical state at a beat.
190: 
191: It includes:
192: 
193: ```text
194: meter_id
195: beat_in_bar
196: boundary_lvl
197: key_id
198: chord_id
199: role_id
200: head_id
201: groove_id
202: ```
203: 
204: ### 6.3 Score-Level Representation
205: 
206: The score-level representation uses `NoteEvent`.
207: 
208: A `NoteEvent` represents a single note using:
209: 
210: ```text
211: ton
212: toff
213: h
214: v
215: e
216: track
217: ```
218: 
219: Where:
220: 
221: - `ton` is the note onset time.
222: - `toff` is the note offset time.
223: - `h` is the pitch height.
224: - `v` is the velocity.
225: - `e` is the EDO or tuning-related field.
226: - `track` identifies the musical track or instrument layer.
227: 
228: ---
229: ## 7. Repository Organization
230: 
231: The project is organized around the main `aimusic/` package, with tests kept separately under `tests/`. The codebase is grouped by responsibility so that core data structures, theory utilities, scoring logic, planning logic, rendering, and application entrypoints remain independent and easier to maintain.
232: 
233: ```text
234: musicGeneration/
235: ├── aimusic/
236: │   ├── __init__.py
237: │   ├── app/
238: │   │   ├── __init__.py
239: │   │   └── main.py
240: │   ├── core/
241: │   │   ├── __init__.py
242: │   │   ├── config.py
243: │   │   ├── core_types.py
244: │   │   ├── rng.py
245: │   │   └── vocab.py
246: │   ├── planning/
247: │   │   ├── __init__.py
248: │   │   ├── candidates.py
249: │   │   ├── graph.py
250: │   │   ├── plans.py
251: │   │   └── sb.py
252: │   ├── scoring/
253: │   │   ├── __init__.py
254: │   │   ├── gttm_features.py
255: │   │   ├── priors.py
256: │   │   └── rhythm_features.py
257: │   ├── theory/
258: │   │   ├── __init__.py
259: │   │   ├── edo.py
260: │   │   └── tonal.py
261: │   └── render/
262: │       ├── __init__.py
263: │       └── midi_render.py
264: ├── tests/
265: ├── requirements.txt
266: └── README.md
267: ```
268: 
269: | Path | Responsibility |
270: | --- | --- |
271: | `aimusic/` | Main Python package for the symbolic music generation system. |
272: | `aimusic.app.main` | Application and demo entrypoint for running generation workflows. |
273: | `aimusic.core.config` | Immutable configuration dataclasses for generation, EDO settings, scoring, and planning. |
274: | `aimusic.core.core_types` | Canonical shared data types such as `BeatState`, `Layer`, `Edge`, `Score`, and related structures. |
275: | `aimusic.core.vocab` | Token vocabularies for meters, grooves, chords, keys, roles, and other symbolic categories. |
276: | `aimusic.core.rng` | Deterministic random-number-generation helpers used by sampling and planning code. |
277: | `aimusic.theory.edo` | EDO pitch math, pitch-class operations, and microtonal helper functions. |
278: | `aimusic.theory.tonal` | Tonal-system definitions, chord templates, tonal distances, and harmonic utilities. |
279: | `aimusic.scoring.gttm_features` | GTTM-inspired feature functions and weighted structural-energy computation. |
280: | `aimusic.scoring.priors` | Prior model interfaces, including `NullPrior`, placeholder `NeuralPrior`, manifests, and prior scoring utilities. |
281: | `aimusic.scoring.rhythm_features` | Rhythm-related scoring helpers and compatibility layer over beat-state scoring. |
282: | `aimusic.planning.candidates` | Candidate proposal and hard-gating logic for valid beat-level states. |
283: | `aimusic.planning.graph` | Sparse layered-graph construction, layer expansion, edge building, and pruning. |
284: | `aimusic.planning.plans` | Endpoint generation, section metadata, and orchestration for Method A and future Method B workflows. |
285: | `aimusic.planning.sb` | Schrödinger Bridge solver, bridge extraction, trajectory sampling, and MAP path extraction. |
286: | `aimusic.render` | Rendering package for converting symbolic scores into output formats such as MIDI. |
287: | `aimusic.render.midi_render` | MIDI generation and deterministic MIDI file export, kept separate from planning logic. |
288: | `tests/` | Test suite for validating core math, planning, scoring, routing, and deterministic MIDI behavior. |
289: | `requirements.txt` | Project dependency list used to install required Python packages. |
290: | `README.md` | Project overview, setup instructions, architecture notes, and development checklist. |
291: 
292: ---
293: 
294: ## 8. Implementation Checklist
295: 
296: The current implementation progress is tracked below.
297: 
298: - [x] Define configs and token vocabularies, starting with 12-EDO and then extending to 19-EDO.
299: - [x] Implement GTTM feature energies and a simple rule-based tonal distance metric.
300: - [x] Implement candidate generation and sparse graph building with pruning.
301: - [x] Implement the Schrödinger Bridge solver on sparse edges using the NumPy backend.
302: - [ ] Implement Method A plan, then Method B.
303: - [ ] Implement decoder components for drums, bass, comping, and lead.
304: - [ ] Implement MIDI rendering.
305:   - [x] 12-EDO direct mapping implemented.
306:   - [ ] 19-EDO MPE support pending.
307: - [ ] Add the placeholder `NeuralPrior` seam and artifact contract.
308: - [ ] Integrate the external neural prior implementation when available.
309: - [ ] Add section-wise Schrödinger Bridge generation and richer diagnostics.
310: 
311: ---
312: 
313: ## 9. Notes for Development
314: 
315: When developing this project, remember to:
316: 
317: - Activate the virtual environment before running commands.
318: - Install dependencies from `requirements.txt`.
319: - Run tests with `pytest` after making changes.
320: - Keep new modules responsibility-focused.
321: - Avoid introducing circular imports.
322: - Preserve deterministic behavior where possible, especially for sampling and MIDI export.
323: - Keep EDO logic generic and avoid hard-coding assumptions specific to 12-EDO.
324: 
325: ---
326: Core algorithms should be written against a small backend interface, starting with NumPy and preserving the possibility of using JAX later.
327: 
328: ## 3. Conceptual Pipeline
329: 
330: The system is organized as a layered pipeline. A typical run executes:
331: 
332: 1.  `Configs + vocabularies + priors`
333: 2.  `-> endpoint plan (A or B)`
334: 3.  `-> build sparse layered graph of BeatState candidates`
335: 4.  `-> solve Schrodinger bridge on that graph`
336: 5.  `-> sample or MAP a BeatState trajectory`
337: 6.  `-> decode BeatState trajectory to multi-track symbolic Score`
338: 7.  `-> render Score to MIDI`
339: 
340: ## 4. Core Representations
341: 
342: -   **EDO Configuration:** Pitch classes are in Z_N, and pitch heights are integers measured in EDO steps.
343: -   **Beat-level Structural State (`St`):** A compact, token-based representation of the musical state at a beat: `(meter_id, beat_in_bar, boundary_lvl, key_id, chord_id, role_id, head_id, groove_id)`.
344: -   **Score-level Representation (`NoteEvent`):** A tuple representing a single note: `(ton, toff, h, v, e, track)`.
345: 
346: ## 13. Repository Organization
347: 
348: The implementation now lives under the `aimusic/` package and is grouped by responsibility:
349: 
350: | Package / Module                     | Responsibility                                               |
351: | ------------------------------------ | ------------------------------------------------------------ |
352: | `aimusic.core.config`                | Immutable configuration dataclasses.                         |
353: | `aimusic.core.core_types`            | Canonical shared types such as `BeatState`, `Layer`, `Edge`, and `Score`. |
354: | `aimusic.core.vocab`                 | Token vocabularies for meters, grooves, chords, keys, and roles. |
355: | `aimusic.core.rng`                   | Deterministic RNG helpers for pure sampling code.            |
356: | `aimusic.theory.edo`                 | EDO pitch math and rendering helpers.                        |
357: | `aimusic.theory.tonal`               | Tonal system definition, chord templates, tonal distances.   |
358: | `aimusic.scoring.gttm_features`      | Feature functions and weighted energy computation.           |
359: | `aimusic.scoring.priors`             | `NullPrior`, placeholder `NeuralPrior`, manifests, and prior scoring helpers. |
360: | `aimusic.scoring.rhythm_features`    | Compatibility facade over the GTTM beat-state scoring layer. |
361: | `aimusic.planning.candidates`        | Hard gating and candidate proposal functions.                |
362: | `aimusic.planning.graph`             | Layer expansion, sparse edge building, pruning.              |
363: | `aimusic.planning.plans`             | Endpoint generation, section metadata, and Method A orchestration. |
364: | `aimusic.planning.sb`                | Schrödinger bridge solver, bridge extraction, sampling, and MAP path extraction. |
365: | `aimusic.decode`                     | BeatState path to multi-track symbolic Score decoding.       |
366: | `aimusic.app.main`                   | Application / demo entrypoints.                              |
367: 
368: The test suite lives under `tests/` and imports the packaged modules directly.
369: 
370: ## 17. Implementation Checklist (Practical)
371: 
372: A recommended implementation order:
373: 
374: 1.  Define configs and token vocabularies (12-EDO first, then 19-EDO).
375: 2.  Implement GTTM feature energies and tonal distance metric (simple, rule-based).
376: 3.  Implement candidate generation and sparse graph builder with pruning.
377: 4.  Implement SB solver on sparse edges (NumPy backend).
378: 5.  Implement Method A plan, then Method B.
379: 6.  Implement decoder (drums, bass, comping, lead) and MIDI rendering.
380: 7.  Add the placeholder `NeuralPrior` seam and artifact contract.
381: 8.  Integrate the external neural prior implementation when it is available.
382: 9.  Add section-wise SB and richer diagnostics.

(End of file - total 382 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/pyproject.toml"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/pyproject.toml</path>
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

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/requirements.txt"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/requirements.txt</path>
<type>file</type>
<content>
1: flake8
2: mypy
3: numpy
4: mido
5: pytest

(End of file - total 5 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
app/
core/
decode.py
planning/
render/
scoring/
theory/

(9 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/epics_and_phases.md"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/epics_and_phases.md</path>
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
151: - [x] Add heuristic pruning using incoming log-mass and distance-to-go toward endpoint constraints.
152: - [x] Return graph diagnostics such as layer sizes, rejected candidates, and prune reasons.
153: - [x] Add unit tests for no-illegal-transition guarantees and pruning behavior.
154: 
155: **Definition of done**
156: 
157: - [x] The graph builder can create a sparse layered graph for a small horizon without exploding in state count.
158: - [x] Every retained edge can be traced back to a legal proposal and a scored transition.
159: - [x] The graph builder exposes enough diagnostics to explain why states were kept or pruned.
160: 
161: ### EPIC 5: Schrodinger Bridge Solver, Sampling, and MAP
162: 
163: **Goal:** Infer globally coherent trajectories over the sparse graph using SB.
164: 
165: **Primary modules:** `sb.py`, `graph.py`, `config.py`
166: 
167: **Tasks**
168: 
169: - [x] Define the sparse graph input contract for layers, edges, and endpoint distributions.
170: - [x] Implement log-space forward and backward scaling updates for SB.
171: - [x] Implement sparse scatter log-sum-exp helpers behind a small backend abstraction.
172: - [x] Add numerical safeguards for underflow, empty support, and non-convergence cases.
173: - [x] Compute bridge-modified transition probabilities from the solver outputs.
174: - [x] Implement pure path sampling from the bridge transitions.
175: - [x] Implement pure MAP extraction using Viterbi-style dynamic programming.
176: - [x] Return optional bridge marginals and convergence traces.
177: - [x] Add deterministic reproducibility tests for solver inputs and RNG-controlled sampling.
178: - [x] Add solver convergence tests on tiny hand-built graphs.
179: 
180: **Definition of done**
181: 
182: - [x] SB converges on controlled sparse examples.
183: - [x] Sampling and MAP can be called independently on the solved bridge.
184: - [x] The solver API is pure and compatible with later backend swaps.
185: 
186: ### EPIC 6: Endpoint Planning and Method A Orchestration
187: 
188: **Goal:** Turn the lower-level graph and solver pieces into a usable generation plan centered on Method A.
189: 
190: **Primary modules:** `plans.py`, `config.py`, `graph.py`, `sb.py`
191: 
192: **Tasks**
193: 
194: - [x] Implement endpoint distribution generators for `pi0` and `piT`.
195: - [x] Define how start and end passages are sampled or selected from style constraints.
196: - [x] Encode section metadata needed by future section-wise planning even if the first MVP is single-section.
197: - [x] Implement Method A as a top-level pure orchestration flow.
198: - [x] Add run configuration objects that bundle style, priors, decoding, and planning choices.
199: - [x] Surface planning diagnostics such as chosen endpoint states, section tags, and target tension arcs.
200: - [x] Add smoke tests for an end-to-end Method A run over a short horizon.
201: 
202: **Definition of done**
203: 
204: - [x] A single function can run config -> endpoints -> graph -> SB -> path for Method A.
205: - [x] Endpoint choices are inspectable and reproducible from a seed.
206: - [x] Method A is the stable MVP path before Method B work begins.
207: 
208: ### EPIC 7: Decoder from BeatState Path to Symbolic Score
209: 
210: **Goal:** Realize the structural trajectory into playable multi-track symbolic music.
211: 
212: **Primary modules:** `decode.py`, `tonal.py`, `core_types.py`
213: 
214: **Tasks**
215: 
216: - [x] Define the symbolic `Score` container and track-level event assembly rules.
217: - [x] Build sub-beat grids from groove tokens and decode quantization settings.
218: - [x] Implement comping realization with voicing rules and voice-leading constraints.
219: - [x] Implement bass-line generation with register control and approach-tone logic.
220: - [x] Implement lead generation anchored to head tokens with contour and resolution constraints.
221: - [x] Implement drum generation tied to groove families and section boundaries.
222: - [x] Map structural tension and roles into velocity, density, articulation proxies, and expressive controls.
223: - [x] Handle rests, sustain, and overlap cleanup across tracks.
224: - [x] Add decoder tests for chord-tone anchoring, register limits, voice-leading sanity, and track density behavior.
225: 
226: **Definition of done**
227: 
228: - [x] A `BeatState` path can be decoded into a coherent multi-track `Score`.
229: - [x] Decoder behavior is modular by track generator and testable without MIDI export.
230: - [x] The score remains EDO-native until the rendering stage.
231: 
232: ### EPIC 8: MIDI Rendering and Export
233: 
234: **Goal:** Convert the symbolic score into inspectable MIDI output for 12-EDO and microtonal EDOs.
235: 
236: **Primary modules:** `midi_render.py`, `edo.py`, `config.py`
237: 
238: **Tasks**
239: 
240: - [ ] Implement 12-EDO direct mapping from pitch heights to MIDI note numbers.
241: - [ ] Implement 19-EDO and other N-EDO rendering via MPE-style pitch bends.
242: - [ ] Add a rendering path for MTS-style tuning support if practical, or clearly document it as deferred.
243: - [ ] Design track-to-channel allocation and channel reuse rules.
244: - [ ] Encode per-note expressive information into MIDI-friendly controls where available.
245: - [ ] Generate valid `.mid` files with deterministic ordering and metadata.
246: - [ ] Add rendering smoke tests and small fixture exports.
247: - [ ] Add inspection helpers to summarize rendered note counts, channels, and pitch-bend usage.
248: 
249: **Definition of done**
250: 
251: - [ ] The system can export playable MIDI from the decoded score.
252: - [ ] 12-EDO and 19-EDO runs have separate verified rendering paths.
253: - [ ] Rendering stays isolated from structural planning logic.
254: 
255: ### EPIC 9: CLI, Diagnostics, Evaluation, and Reproducibility
256: 
257: **Goal:** Make the pipeline usable, debuggable, and measurable.
258: 
259: **Primary modules:** `cli.py`, `diagnostics.py`, `tests/` or existing test files
260: 
261: **Tasks**
262: 
263: - [ ] Add a CLI entry point for `generate`, `inspect`, and `export`.
264: - [ ] Emit diagnostics for chord timeline, key timeline, groove timeline, boundary sequence, and role sequence.
265: - [ ] Compute a tension curve from tonal distances and prolongational role behavior.
266: - [ ] Capture SB convergence logs, effective entropy, layer sizes, and prune statistics.
267: - [ ] Add seed reporting and run manifests so outputs are reproducible.
268: - [ ] Add end-to-end fixtures that produce stable short passages for regression testing.
269: - [ ] Define basic evaluation criteria for structural coherence, cadence plausibility, and decode validity.
270: - [ ] Document failure modes and fallback behaviors for empty layers, solver instability, and decode dead ends.
271: 
272: **Definition of done**
273: 
274: - [ ] A generation run produces both output files and diagnostics.
275: - [ ] Regressions can be caught with short deterministic fixtures.
276: - [ ] Users can inspect why a generation succeeded or failed.
277: 
278: ### EPIC 10: Long-Form Scaling, Method B, and Hybrid Extensions
279: 
280: **Goal:** Extend the MVP into the full research direction described in the spec.
281: 
282: **Primary modules:** `plans.py`, `priors.py`, `sb.py`, `decode.py`
283: 
284: **Tasks**
285: 
286: - [ ] Implement Method B with start -> middle and middle -> return SB passes.
287: - [ ] Implement section-wise SB for intro, theme, solo, bridge, and return structures.
288: - [ ] Add soft stitching constraints between sections.
289: - [ ] Add performance improvements for long horizons, including cached neighbor sets and memoized distances.
290: - [ ] Implement the optional `NeuralPrior` integration path.
291: - [ ] Add evaluation runs on longer forms and compare Method A vs Method B behavior.
292: - [ ] Expand diagnostics to section-level summaries and long-run memory/performance metrics.
293: 
294: **Definition of done**
295: 
296: - [ ] Long-form planning no longer relies on one monolithic SB pass.
297: - [ ] Method B and hybrid priors are integrated without destabilizing Method A.
298: - [ ] The project can target 5-15 minute forms with bounded compute.
299: 
300: ## Phase Plan
301: 
302: ### Phase 1: Foundation and Type Consolidation
303: 
304: **Objective:** Build the shared data model and config backbone before any new pipeline module is added.
305: 
306: **EPICs covered:** EPIC 1
307: 
308: **Tasks**
309: 
310: - [ ] Create `core_types.py` and move canonical `BeatState`, `NoteEvent`, `Score`, `Layer`, and `Edge` there.
311: - [ ] Expand `config.py` with all missing immutable config dataclasses.
312: - [ ] Create `vocab.py` with first-pass 12-EDO vocabularies and an extension point for 19-EDO.
313: - [ ] Refactor `rhythm_features.py` and `gttm_features.py` to use shared types.
314: - [ ] Add validation, serialization, and hashing tests.
315: 
316: **Exit criteria**
317: 
318: - [ ] There is exactly one shared `BeatState` definition.
319: - [ ] All config objects required for later phases exist.
320: - [ ] Existing tests pass after refactoring.
321: 
322: ### Phase 2: Structural Energies and Priors
323: 
324: **Objective:** Make transition scoring musically meaningful and data-aware.
325: 
326: **EPICs covered:** EPIC 2, EPIC 3
327: 
328: **Tasks**
329: 
330: - [ ] Finish the BeatState-centric GTTM feature registry.
331: - [ ] Merge rhythm/meter/groove logic into the main energy story.
332: - [ ] Implement `NullPrior` and placeholder `NeuralPrior`.
333: - [ ] Define structural tokenization, context, and model-artifact contracts for the future neural prior.
334: - [ ] Add tests for feature-family behavior and prior scoring.
335: 
336: **Exit criteria**
337: 
338: - [ ] `Egttm` can score a `BeatState` transition with configurable weights.
339: - [ ] A corpus prior can be plugged in without changing scorer interfaces.
340: - [ ] Scoring is deterministic under fixed inputs.
341: 
342: ### Phase 3: Candidate Generation and Sparse Graph MVP
343: 
344: **Objective:** Build a legal, sparse, inspectable candidate graph.
345: 
346: **EPICs covered:** EPIC 4
347: 
348: **Tasks**
349: 
350: - [ ] Implement hard gating rules.
351: - [ ] Implement proposal functions for key, chord, role-compatible head, and groove choices.
352: - [ ] Implement edge scoring and graph expansion.
353: - [ ] Add deduplication, `K_max`, `D_max`, and endpoint-aware pruning.
354: - [ ] Add graph diagnostics and illegal-transition tests.
355: 
356: **Exit criteria**
357: 
358: - [ ] Small-horizon graphs build successfully.
359: - [ ] Layer growth is bounded by configured caps.
360: - [ ] All retained candidates are legal and explainable.
361: 
362: ### Phase 4: Schrodinger Bridge Solver and Path Extraction
363: 
364: **Objective:** Solve for globally coherent trajectories over the sparse graph.
365: 
366: **EPICs covered:** EPIC 5
367: 
368: **Tasks**
369: 
370: - [ ] Implement log-space sparse SB updates.
371: - [ ] Add bridge transition extraction.
372: - [ ] Add sampling and MAP path extraction.
373: - [ ] Add convergence diagnostics and tiny-graph tests.
374: 
375: **Exit criteria**
376: 
377: - [ ] SB converges on known toy examples.
378: - [ ] Both sampled and MAP paths can be extracted from solved bridges.
379: - [ ] Solver outputs are numerically stable on small sparse graphs.
380: 
381: ### Phase 5: Method A End-to-End Structural Planning
382: 
383: **Objective:** Deliver the first complete planning pipeline through `BeatState` path generation.
384: 
385: **EPICs covered:** EPIC 6
386: 
387: **Tasks**
388: 
389: - [ ] Implement endpoint distribution generation for start and end passages.
390: - [ ] Implement Method A orchestration from config to solved path.
391: - [ ] Add run manifests and seed control.
392: - [ ] Add a short-horizon end-to-end smoke test.
393: 
394: **Exit criteria**
395: 
396: - [ ] The project can generate a valid `BeatState` trajectory from Method A.
397: - [ ] Endpoint choices and seeds are logged and reproducible.
398: - [ ] Failures are diagnosable at the planning stage.
399: 
400: ### Phase 6: Decode Structural Paths into Music and Export MIDI
401: 
402: **Objective:** Convert the abstract path into audible symbolic output.
403: 
404: **EPICs covered:** EPIC 7, EPIC 8
405: 
406: **Tasks**
407: 
408: - [ ] Implement the symbolic decoder for drums, bass, comping, and lead.
409: - [ ] Build EDO-native `Score` assembly.
410: - [ ] Implement MIDI rendering for 12-EDO and 19-EDO.
411: - [ ] Add fixture exports and decode/render validation tests.
412: 
413: **Exit criteria**
414: 
415: - [ ] A generated `BeatState` path becomes a multi-track score and MIDI file.
416: - [ ] Decode logic is modular and separately testable.
417: - [ ] Rendering works for both direct and microtonal modes.
418: 
419: ### Phase 7: Diagnostics, CLI, and Regression Safety
420: 
421: **Objective:** Make the full pipeline usable in day-to-day development.
422: 
423: **EPICs covered:** EPIC 9
424: 
425: **Tasks**
426: 
427: - [ ] Add CLI commands for generation, export, and inspection.
428: - [ ] Emit timelines, tension curves, prune stats, and solver logs.
429: - [ ] Add deterministic regression fixtures for short passages.
430: - [ ] Document common failure modes and debug workflows.
431: 
432: **Exit criteria**
433: 
434: - [ ] A user can run generation from the command line and inspect what happened.
435: - [ ] Short regression fixtures protect core pipeline behavior.
436: - [ ] Diagnostics explain both successful and failed runs.
437: 
438: ### Phase 8: Long-Form Scaling and Research Extensions
439: 
440: **Objective:** Extend the MVP into the full long-form design space from the spec.
441: 
442: **EPICs covered:** EPIC 10
443: 
444: **Tasks**
445: 
446: - [ ] Implement Method B.
447: - [ ] Add section-wise SB with soft stitching.
448: - [ ] Add performance and caching improvements for long horizons.
449: - [ ] Integrate the externally implemented neural prior.
450: - [ ] Evaluate longer forms and compare generation strategies.
451: 
452: **Exit criteria**
453: 
454: - [ ] The project supports more than the MVP single-pass Method A workflow.
455: - [ ] Long-form runs are computationally bounded and diagnosable.
456: - [ ] Advanced modes do not regress the Method A baseline.
457: 
458: ## Recommended MVP Cut
459: 
460: If the goal is to deliver one working pipeline before expanding scope, the first hard MVP should include:
461: 
462: - Phase 1 through Phase 6
463: - Method A only
464: - `NullPrior` plus placeholder `NeuralPrior`
465: - NumPy backend only
466: - 12-EDO and 19-EDO MIDI rendering
467: - Basic diagnostics and at least one deterministic end-to-end fixture
468: 
469: Everything in Phase 8 should be treated as second-wave work unless the pipeline is already stable.
470: 
471: ## Suggested Success Criteria for the First Complete Pipeline
472: 
473: - [ ] A user can choose a seed and config, run Method A, and receive a MIDI file plus diagnostics.
474: - [ ] The generated output has a valid `BeatState` path, valid decoded score, and valid MIDI render.
475: - [ ] Layer sizes and outdegree remain within configured limits.
476: - [ ] SB converges or fails with actionable diagnostics.
477: - [ ] The decoder respects register, chord-tone anchoring, and groove constraints.
478: - [ ] The full short-form pipeline is covered by automated tests.

(End of file - total 478 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 4.3s)

_Thinking:_

Now let me read all the source files to give a detailed analysis of the codebase.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/__init__.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/__init__.py</path>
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
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
config.py
core_types.py
diagnostics.py
rng.py
vocab.py

(7 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/config.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/config.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from dataclasses import dataclass
4: from enum import Enum
5: from math import isfinite
6: from typing import Optional, Sequence, Tuple
7: 
8: 
9: RegisterRange = Tuple[int, int]
10: ValueRange = Tuple[float, float]
11: 
12: 
13: def _require_int(name: str, value: int, *, minimum: Optional[int] = None) -> None:
14:     """Validate that *value* is an integer and optionally above a floor."""
15:     if not isinstance(value, int) or isinstance(value, bool):
16:         raise TypeError(f"{name} must be an int.")
17:     if minimum is not None and value < minimum:
18:         raise ValueError(f"{name} must be >= {minimum}.")
19: 
20: 
21: def _require_real(name: str, value: float, *, minimum: Optional[float] = None) -> None:
22:     """Validate that *value* is a finite real number."""
23:     if not isinstance(value, (int, float)) or isinstance(value, bool):
24:         raise TypeError(f"{name} must be a real number.")
25:     if not isfinite(float(value)):
26:         raise ValueError(f"{name} must be finite.")
27:     if minimum is not None and float(value) < minimum:
28:         raise ValueError(f"{name} must be >= {minimum}.")
29: 
30: 
31: def _coerce_non_empty_str_tuple(name: str, values: Sequence[str]) -> Tuple[str, ...]:
32:     items = tuple(values)
33:     if not items:
34:         raise ValueError(f"{name} must not be empty.")
35:     if any(not isinstance(item, str) or not item.strip() for item in items):
36:         raise ValueError(f"{name} entries must be non-empty strings.")
37:     return items
38: 
39: 
40: def _coerce_positive_int_tuple(name: str, values: Sequence[int]) -> Tuple[int, ...]:
41:     items = tuple(values)
42:     if not items:
43:         raise ValueError(f"{name} must not be empty.")
44:     for item in items:
45:         _require_int(name, item, minimum=1)
46:     return items
47: 
48: 
49: def _coerce_register_range(name: str, values: Sequence[int]) -> RegisterRange:
50:     items = tuple(values)
51:     if len(items) != 2:
52:         raise ValueError(f"{name} must contain exactly two integer bounds.")
53:     low, high = items
54:     _require_int(f"{name}[0]", low)
55:     _require_int(f"{name}[1]", high)
56:     if low >= high:
57:         raise ValueError(f"{name} lower bound must be < upper bound.")
58:     return int(low), int(high)
59: 
60: 
61: def _coerce_unit_range(name: str, values: Sequence[float]) -> ValueRange:
62:     items = tuple(values)
63:     if len(items) != 2:
64:         raise ValueError(f"{name} must contain exactly two numeric bounds.")
65:     low, high = float(items[0]), float(items[1])
66:     _require_real(f"{name}[0]", low, minimum=0.0)
67:     _require_real(f"{name}[1]", high, minimum=0.0)
68:     if high > 1.0:
69:         raise ValueError(f"{name} upper bound must be <= 1.0.")
70:     if low > high:
71:         raise ValueError(f"{name} lower bound must be <= upper bound.")
72:     return low, high
73: 
74: 
75: class MicrotonalRendering(Enum):
76:     """How to render non-12-EDO pitches to MIDI."""
77: 
78:     MPE = "mpe"
79:     MTS = "mts"
80: 
81: 
82: class SBBackend(Enum):
83:     """Numerical backend used by the Schrödinger Bridge solver."""
84: 
85:     NUMPY = "numpy"
86:     JAX = "jax"
87: 
88: 
89: class PlanMethod(Enum):
90:     """High-level generation plan selection."""
91: 
92:     METHOD_A = "method_a"
93:     METHOD_B = "method_b"
94: 
95: 
96: class SectioningStrategy(Enum):
97:     """Whether planning runs as one pass or in explicit sections."""
98: 
99:     SINGLE_PASS = "single_pass"
100:     SECTION_WISE = "section_wise"
101: 
102: 
103: class PriorFactorization(Enum):
104:     """How a learned prior consumes structural tokens.
105: 
106:     `FACTORIZED` is the default contract for EPIC 3 because it keeps the interface stable
107:     across vocabulary growth and avoids an exploding whole-state token space.
108:     """
109: 
110:     WHOLE_STATE = "whole_state"
111:     FACTORIZED = "factorized"
112:     MIXED = "mixed"
113: 
114: 
115: class PlaceholderPriorMode(Enum):
116:     """How the placeholder neural prior behaves before a real model is integrated."""
117: 
118:     NEUTRAL = "neutral"
119:     STRUCTURED = "structured"
120: 
121: 
122: @dataclass(frozen=True)
123: class EDOConfig:
124:     """Configuration for an Equal Division of the Octave (EDO) system."""
125: 
126:     n: int
127:     base_tuning: float = 60.0
128:     microtonal_rendering_method: MicrotonalRendering = MicrotonalRendering.MPE
129:     pitch_bend_range: int = 48
130: 
131:     def __post_init__(self) -> None:
132:         _require_int("n", self.n, minimum=1)
133:         _require_real("base_tuning", self.base_tuning)
134:         _require_int("pitch_bend_range", self.pitch_bend_range, minimum=1)
135:         if not isinstance(self.microtonal_rendering_method, MicrotonalRendering):
136:             raise TypeError("microtonal_rendering_method must be a MicrotonalRendering value.")
137: 
138: 
139: @dataclass(frozen=True)
140: class StyleConfig:
141:     """Style-specific vocabulary and register constraints."""
142: 
143:     allowed_meters: Tuple[str, ...] = ("4/4", "5/4", "7/4")
144:     subdivision_patterns: Tuple[int, ...] = (3, 4)
145:     groove_families: Tuple[str, ...] = ("straight", "syncopated")
146:     chord_vocabulary_size: int = 48
147:     key_vocabulary_size: int = 12
148:     bass_register: RegisterRange = (28, 52)
149:     comping_register: RegisterRange = (45, 72)
150:     lead_register: RegisterRange = (60, 88)
151:     typical_density_range: ValueRange = (0.25, 0.85)
152: 
153:     def __post_init__(self) -> None:
154:         object.__setattr__(
155:             self, "allowed_meters", _coerce_non_empty_str_tuple("allowed_meters", self.allowed_meters)
156:         )
157:         object.__setattr__(
158:             self,
159:             "subdivision_patterns",
160:             _coerce_positive_int_tuple("subdivision_patterns", self.subdivision_patterns),
161:         )
162:         object.__setattr__(
163:             self, "groove_families", _coerce_non_empty_str_tuple("groove_families", self.groove_families)
164:         )
165:         _require_int("chord_vocabulary_size", self.chord_vocabulary_size, minimum=1)
166:         _require_int("key_vocabulary_size", self.key_vocabulary_size, minimum=1)
167:         object.__setattr__(
168:             self, "bass_register", _coerce_register_range("bass_register", self.bass_register)
169:         )
170:         object.__setattr__(
171:             self, "comping_register", _coerce_register_range("comping_register", self.comping_register)
172:         )
173:         object.__setattr__(
174:             self, "lead_register", _coerce_register_range("lead_register", self.lead_register)
175:         )
176:         object.__setattr__(
177:             self,
178:             "typical_density_range",
179:             _coerce_unit_range("typical_density_range", self.typical_density_range),
180:         )
181: 
182: 
183: @dataclass(frozen=True)
184: class PriorWeights:
185:     """Relative weighting for corpus priors and GTTM feature families."""
186: 
187:     lambda_data: float = 1.0
188:     lambda_gttm: float = 1.0
189:     meter: float = 1.0
190:     grouping: float = 1.0
191:     harmonic: float = 1.0
192:     prolongational_role: float = 1.0
193:     melodic_head: float = 1.0
194:     groove: float = 1.0
195: 
196:     def __post_init__(self) -> None:
197:         for name in (
198:             "lambda_data",
199:             "lambda_gttm",
200:             "meter",
201:             "grouping",
202:             "harmonic",
203:             "prolongational_role",
204:             "melodic_head",
205:             "groove",
206:         ):
207:             _require_real(name, getattr(self, name), minimum=0.0)
208:         if self.lambda_data == 0.0 and self.lambda_gttm == 0.0:
209:             raise ValueError("At least one of lambda_data or lambda_gttm must be > 0.")
210: 
211: 
212: @dataclass(frozen=True)
213: class NeuralPriorConfig:
214:     """Runtime configuration and artifact metadata for an external neural prior."""
215: 
216:     model_family: str = "external_neural_prior"
217:     model_version: str = "placeholder-v1"
218:     factorization_mode: PriorFactorization = PriorFactorization.FACTORIZED
219:     checkpoint_path: Optional[str] = None
220:     tokenizer_path: Optional[str] = None
221:     manifest_path: Optional[str] = None
222:     supports_batch_scoring: bool = True
223:     batch_size: int = 32
224:     placeholder_mode: PlaceholderPriorMode = PlaceholderPriorMode.STRUCTURED
225:     default_logp: float = 0.0
226: 
227:     def __post_init__(self) -> None:
228:         for name in ("model_family", "model_version"):
229:             value = getattr(self, name)
230:             if not isinstance(value, str) or not value.strip():
231:                 raise ValueError(f"{name} must be a non-empty string.")
232: 
233:         if not isinstance(self.factorization_mode, PriorFactorization):
234:             raise TypeError("factorization_mode must be a PriorFactorization value.")
235: 
236:         for name in ("checkpoint_path", "tokenizer_path", "manifest_path"):
237:             value = getattr(self, name)
238:             if value is not None and (not isinstance(value, str) or not value.strip()):
239:                 raise ValueError(f"{name} must be None or a non-empty string.")
240: 
241:         if not isinstance(self.supports_batch_scoring, bool):
242:             raise TypeError("supports_batch_scoring must be a bool.")
243:         _require_int("batch_size", self.batch_size, minimum=1)
244: 
245:         if not isinstance(self.placeholder_mode, PlaceholderPriorMode):
246:             raise TypeError("placeholder_mode must be a PlaceholderPriorMode value.")
247:         _require_real("default_logp", self.default_logp)
248: 
249: 
250: @dataclass(frozen=True)
251: class SBConfig:
252:     """Numerical controls and sparsity limits for SB inference."""
253: 
254:     horizon_t: int = 64
255:     max_iterations: int = 200
256:     tolerance: float = 1e-6
257:     temperature: float = 1.0
258:     k_max: int = 64
259:     d_max: int = 8
260:     log_underflow_floor: float = -745.0
261:     raise_on_non_convergence: bool = False
262:     backend_selection: SBBackend = SBBackend.NUMPY
263: 
264:     def __post_init__(self) -> None:
265:         _require_int("horizon_t", self.horizon_t, minimum=1)
266:         _require_int("max_iterations", self.max_iterations, minimum=1)
267:         _require_real("tolerance", self.tolerance, minimum=0.0)
268:         if self.tolerance == 0.0:
269:             raise ValueError("tolerance must be > 0.")
270:         _require_real("temperature", self.temperature, minimum=0.0)
271:         if self.temperature == 0.0:
272:             raise ValueError("temperature must be > 0.")
273:         _require_int("k_max", self.k_max, minimum=1)
274:         _require_int("d_max", self.d_max, minimum=1)
275:         _require_real("log_underflow_floor", self.log_underflow_floor)
276:         if self.log_underflow_floor > 0.0:
277:             raise ValueError(
278:                 "log_underflow_floor must be <= 0.0; it is applied to "
279:                 "relative logsumexp shifts (value - max)."
280:             )
281:         if not isinstance(self.raise_on_non_convergence, bool):
282:             raise TypeError("raise_on_non_convergence must be a bool.")
283:         if not isinstance(self.backend_selection, SBBackend):
284:             raise TypeError("backend_selection must be an SBBackend value.")
285: 
286: 
287: @dataclass(frozen=True)
288: class DecodeConfig:
289:     """Decoder controls for sub-beat realization and expressive mapping."""
290: 
291:     subbeats_per_beat: int = 4
292:     drum_density: float = 0.75
293:     bass_density: float = 0.60
294:     comping_density: float = 0.55
295:     lead_density: float = 0.45
296:     bass_register: RegisterRange = (28, 52)
297:     comping_register: RegisterRange = (45, 72)
298:     lead_register: RegisterRange = (60, 88)
299:     min_comping_voices: int = 3
300:     max_comping_voices: int = 5
301:     max_lead_leap_steps: int = 7
302:     tension_velocity_range: ValueRange = (0.55, 1.0)
303:     tension_expression_range: ValueRange = (0.0, 1.0)
304: 
305:     def __post_init__(self) -> None:
306:         _require_int("subbeats_per_beat", self.subbeats_per_beat, minimum=1)
307:         for name in ("drum_density", "bass_density", "comping_density", "lead_density"):
308:             value = getattr(self, name)
309:             _require_real(name, value, minimum=0.0)
310:             if value > 1.0:
311:                 raise ValueError(f"{name} must be <= 1.0.")
312:         object.__setattr__(
313:             self, "bass_register", _coerce_register_range("bass_register", self.bass_register)
314:         )
315:         object.__setattr__(
316:             self, "comping_register", _coerce_register_range("comping_register", self.comping_register)
317:         )
318:         object.__setattr__(
319:             self, "lead_register", _coerce_register_range("lead_register", self.lead_register)
320:         )
321:         _require_int("min_comping_voices", self.min_comping_voices, minimum=1)
322:         _require_int("max_comping_voices", self.max_comping_voices, minimum=1)
323:         if self.min_comping_voices > self.max_comping_voices:
324:             raise ValueError("min_comping_voices must be <= max_comping_voices.")
325:         _require_int("max_lead_leap_steps", self.max_lead_leap_steps, minimum=1)
326:         object.__setattr__(
327:             self,
328:             "tension_velocity_range",
329:             _coerce_unit_range("tension_velocity_range", self.tension_velocity_range),
330:         )
331:         object.__setattr__(
332:             self,
333:             "tension_expression_range",
334:             _coerce_unit_range("tension_expression_range", self.tension_expression_range),
335:         )
336: 
337: 
338: @dataclass(frozen=True)
339: class PlanConfig:
340:     """High-level generation-plan controls."""
341: 
342:     method: PlanMethod = PlanMethod.METHOD_A
343:     sectioning_strategy: SectioningStrategy = SectioningStrategy.SINGLE_PASS
344:     loop_midpoint: Optional[int] = None
345:     endpoint_top_k: int = 8
346:     endpoint_temperature: float = 1.0
347:     start_anchor_weight: float = 1.0
348:     end_anchor_weight: float = 1.0
349:     section_names: Tuple[str, ...] = ()
350: 
351:     def __post_init__(self) -> None:
352:         if not isinstance(self.method, PlanMethod):
353:             raise TypeError("method must be a PlanMethod value.")
354:         if not isinstance(self.sectioning_strategy, SectioningStrategy):
355:             raise TypeError("sectioning_strategy must be a SectioningStrategy value.")
356:         if self.loop_midpoint is not None:
357:             _require_int("loop_midpoint", self.loop_midpoint, minimum=1)
358:         _require_int("endpoint_top_k", self.endpoint_top_k, minimum=1)
359:         _require_real("endpoint_temperature", self.endpoint_temperature, minimum=0.0)
360:         if self.endpoint_temperature == 0.0:
361:             raise ValueError("endpoint_temperature must be > 0.")
362:         _require_real("start_anchor_weight", self.start_anchor_weight, minimum=0.0)
363:         _require_real("end_anchor_weight", self.end_anchor_weight, minimum=0.0)
364:         if self.start_anchor_weight == 0.0 and self.end_anchor_weight == 0.0:
365:             raise ValueError("At least one endpoint anchor weight must be > 0.")
366: 
367:         section_names = tuple(self.section_names)
368:         if any(not isinstance(name, str) or not name.strip() for name in section_names):
369:             raise ValueError("section_names entries must be non-empty strings.")
370:         object.__setattr__(self, "section_names", section_names)
371: 
372:         if self.method is PlanMethod.METHOD_B and self.loop_midpoint is None:
373:             raise ValueError("loop_midpoint is required when method is METHOD_B.")
374:         if self.method is PlanMethod.METHOD_A and self.loop_midpoint is not None:
375:             raise ValueError("loop_midpoint is only valid when method is METHOD_B.")
376: 
377:         if self.sectioning_strategy is SectioningStrategy.SECTION_WISE and not self.section_names:
378:             raise ValueError("section_names are required for SECTION_WISE planning.")

(End of file - total 378 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/core_types.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/core_types.py</path>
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
101:         }
102:         if vocabularies is not None:
103:             labels = self.token_labels(vocabularies)
104:             data.update(
105:                 {
106:                     "meter_label": labels["meter"],
107:                     "beat_label": labels["beat"],
108:                     "boundary_label": labels["boundary"],
109:                     "key_label": labels["key"],
110:                     "chord_label": labels["chord"],
111:                     "role_label": labels["role"],
112:                     "head_label": labels["head"],
113:                     "groove_label": labels["groove"],
114:                 }
115:             )
116:         return data
117: 
118:     def pretty(self, vocabularies: "Vocabularies | None" = None) -> str:
119:         """Return a compact human-readable representation for logs."""
120:         if vocabularies is None:
121:             return (
122:                 "BeatState("
123:                 f"meter_id={self.meter_id}, "
124:                 f"beat_in_bar={self.beat_in_bar}, "
125:                 f"boundary_lvl={self.boundary_lvl}, "
126:                 f"key_id={self.key_id}, "
127:                 f"chord_id={self.chord_id}, "
128:                 f"role_id={self.role_id}, "
129:                 f"head_id={self.head_id}, "
130:                 f"groove_id={self.groove_id})"
131:             )
132: 
133:         labels = self.token_labels(vocabularies)
134:         rendered = ", ".join(
135:             (
136:                 _format_token("meter", self.meter_id, labels["meter"]),
137:                 _format_token("beat", self.beat_in_bar, labels["beat"]),
138:                 _format_token("boundary", self.boundary_lvl, labels["boundary"]),
139:                 _format_token("key", self.key_id, labels["key"]),
140:                 _format_token("chord", self.chord_id, labels["chord"]),
141:                 _format_token("role", self.role_id, labels["role"]),
142:                 _format_token("head", self.head_id, labels["head"]),
143:                 _format_token("groove", self.groove_id, labels["groove"]),
144:             )
145:         )
146:         return f"BeatState({rendered})"
147: 
148: 
149: @dataclass(frozen=True)
150: class NoteEvent:
151:     """Canonical score-level symbolic note event.
152: 
153:     Matches the design spec fields:
154:       (ton, toff, h, v, e, track)
155:     """
156: 
157:     ton: int
158:     toff: int
159:     h: int
160:     v: float
161:     e: ExpressiveControls = ()
162:     track: str = "default"
163: 
164:     def __post_init__(self) -> None:
165:         _require_int("ton", self.ton, minimum=0)
166:         _require_int("toff", self.toff, minimum=0)
167:         if self.toff <= self.ton:
168:             raise ValueError("toff must be > ton.")
169:         _require_int("h", self.h)
170:         _require_real("v", self.v, minimum=0.0)
171:         if self.v > 1.0:
172:             raise ValueError("v must be <= 1.0.")
173: 
174:         expressive_controls = tuple(self.e)
175:         for idx, value in enumerate(expressive_controls):
176:             _require_real(f"e[{idx}]", value)
177:         object.__setattr__(self, "e", expressive_controls)
178: 
179:         if not isinstance(self.track, str) or not self.track.strip():
180:             raise ValueError("track must be a non-empty string.")
181: 
182:     def to_dict(self) -> dict[str, object]:
183:         """Serialize the note event to a JSON-friendly mapping."""
184:         return {
185:             "ton": self.ton,
186:             "toff": self.toff,
187:             "duration_ticks": self.toff - self.ton,
188:             "h": self.h,
189:             "v": self.v,
190:             "e": list(self.e),
191:             "track": self.track,
192:         }
193: 
194:     def pretty(self) -> str:
195:         """Return a compact, readable note-event summary."""
196:         return (
197:             "NoteEvent("
198:             f"track={self.track}, "
199:             f"ticks={self.ton}->{self.toff}, "
200:             f"h={self.h}, "
201:             f"v={self.v:.3f}, "
202:             f"e={list(self.e)})"
203:         )
204: 
205: 
206: @dataclass(frozen=True)
207: class Score:
208:     """Immutable symbolic score represented as note events."""
209: 
210:     note_events: Tuple[NoteEvent, ...] = ()
211:     ticks_per_beat: int = 480
212:     tempo_bpm: float = 120.0
213: 
214:     def __post_init__(self) -> None:
215:         note_events = tuple(self.note_events)
216:         if any(not isinstance(event, NoteEvent) for event in note_events):
217:             raise TypeError("note_events must contain only NoteEvent instances.")
218:         object.__setattr__(self, "note_events", note_events)
219: 
220:         _require_int("ticks_per_beat", self.ticks_per_beat, minimum=1)
221:         _require_real("tempo_bpm", self.tempo_bpm, minimum=0.0)
222:         if self.tempo_bpm == 0.0:
223:             raise ValueError("tempo_bpm must be > 0.")
224: 
225:     def __iter__(self) -> Iterator[NoteEvent]:
226:         return iter(self.note_events)
227: 
228:     def __len__(self) -> int:
229:         return len(self.note_events)
230: 
231:     def track_event_counts(self) -> dict[str, int]:
232:         """Return stable per-track event counts for diagnostics."""
233:         counts = Counter(event.track for event in self.note_events)
234:         return dict(sorted(counts.items()))
235: 
236:     def to_dict(self) -> dict[str, object]:
237:         """Serialize the score and all note events."""
238:         return {
239:             "event_count": len(self),
240:             "ticks_per_beat": self.ticks_per_beat,
241:             "tempo_bpm": self.tempo_bpm,
242:             "track_event_counts": self.track_event_counts(),
243:             "note_events": [event.to_dict() for event in self.note_events],
244:         }
245: 
246:     def pretty(self, *, max_events: int = 3) -> str:
247:         """Return a concise score summary with an event preview."""
248:         preview_events = ", ".join(event.pretty() for event in self.note_events[:max_events])
249:         if len(self.note_events) > max_events:
250:             preview_events = f"{preview_events}, ..."
251:         track_counts = ", ".join(
252:             f"{track}:{count}" for track, count in self.track_event_counts().items()
253:         )
254:         return (
255:             "Score("
256:             f"events={len(self)}, "
257:             f"tempo_bpm={self.tempo_bpm:.1f}, "
258:             f"ticks_per_beat={self.ticks_per_beat}, "
259:             f"tracks={{{track_counts}}}, "
260:             f"preview=[{preview_events}])"
261:         )
262: 
263: 
264: @dataclass(frozen=True)
265: class Layer:
266:     """Immutable collection of candidate BeatStates at a given beat index."""
267: 
268:     time_index: int
269:     states: Tuple[BeatState, ...]
270: 
271:     def __post_init__(self) -> None:
272:         _require_int("time_index", self.time_index, minimum=0)
273: 
274:         states = tuple(self.states)
275:         if any(not isinstance(state, BeatState) for state in states):
276:             raise TypeError("states must contain only BeatState instances.")
277:         if len(states) != len(set(states)):
278:             raise ValueError("Layer states must be unique.")
279:         object.__setattr__(self, "states", states)
280: 
281:     def __iter__(self) -> Iterator[BeatState]:
282:         return iter(self.states)
283: 
284:     def __len__(self) -> int:
285:         return len(self.states)
286: 
287:     def to_dict(self, vocabularies: "Vocabularies | None" = None) -> dict[str, object]:
288:         """Serialize the layer and its candidate states."""
289:         return {
290:             "time_index": self.time_index,
291:             "size": len(self),
292:             "states": [state.to_dict(vocabularies) for state in self.states],
293:         }
294: 
295:     def pretty(self, vocabularies: "Vocabularies | None" = None, *, max_states: int = 3) -> str:
296:         """Return a compact layer summary for logs."""
297:         preview = ", ".join(
298:             state.pretty(vocabularies) for state in self.states[:max_states]
299:         )
300:         if len(self.states) > max_states:
301:             preview = f"{preview}, ..."
302:         return f"Layer(t={self.time_index}, size={len(self)}, states=[{preview}])"
303: 
304: 
305: @dataclass(frozen=True)
306: class Edge:
307:     """Immutable transition edge between two BeatStates."""
308: 
309:     time_index: int
310:     source: BeatState
311:     target: BeatState
312:     log_weight: float
313: 
314:     def __post_init__(self) -> None:
315:         _require_int("time_index", self.time_index, minimum=0)
316:         if not isinstance(self.source, BeatState):
317:             raise TypeError("source must be a BeatState.")
318:         if not isinstance(self.target, BeatState):
319:             raise TypeError("target must be a BeatState.")
320:         _require_real("log_weight", self.log_weight)
321: 
322:     def to_dict(self, vocabularies: "Vocabularies | None" = None) -> dict[str, object]:
323:         """Serialize the edge and its endpoints."""
324:         return {
325:             "time_index": self.time_index,
326:             "log_weight": self.log_weight,
327:             "source": self.source.to_dict(vocabularies),
328:             "target": self.target.to_dict(vocabularies),
329:         }
330: 
331:     def pretty(self, vocabularies: "Vocabularies | None" = None) -> str:
332:         """Return a compact human-readable edge description."""
333:         return (
334:             "Edge("
335:             f"t={self.time_index}, "
336:             f"log_weight={self.log_weight:.3f}, "
337:             f"source={self.source.pretty(vocabularies)}, "
338:             f"target={self.target.pretty(vocabularies)})"
339:         )
340: 
341: 
342: @dataclass(frozen=True)
343: class EndpointDistribution:
344:     """Normalized probability distribution over a specific graph layer."""
345: 
346:     layer: Layer
347:     probabilities: Tuple[float, ...]
348: 
349:     def __post_init__(self) -> None:
350:         if not isinstance(self.layer, Layer):
351:             raise TypeError("layer must be a Layer.")
352:         if len(self.layer) == 0:
353:             raise ValueError("EndpointDistribution layer must not be empty.")
354: 
355:         probabilities = tuple(self.probabilities)
356:         if len(probabilities) != len(self.layer):
357:             raise ValueError("probabilities must align 1:1 with the layer states.")
358:         for idx, prob in enumerate(probabilities):
359:             _require_real(f"probabilities[{idx}]", prob, minimum=0.0)
360: 
361:         total = float(sum(probabilities))
362:         if not isclose(total, 1.0, rel_tol=1e-9, abs_tol=1e-6):
363:             raise ValueError("EndpointDistribution probabilities must sum to 1.0.")
364: 
365:         object.__setattr__(self, "probabilities", probabilities)
366: 
367:     def probability_of(self, state: BeatState) -> float:
368:         """Return the probability mass of *state*, or 0.0 if absent."""
369:         for candidate, probability in zip(self.layer.states, self.probabilities):
370:             if candidate == state:
371:                 return probability
372:         return 0.0
373: 
374:     def to_dict(self, vocabularies: "Vocabularies | None" = None) -> dict[str, object]:
375:         """Serialize the endpoint distribution and its support."""
376:         return {
377:             "time_index": self.layer.time_index,
378:             "support_size": len(self.layer),
379:             "support": [
380:                 {
381:                     "state": state.to_dict(vocabularies),
382:                     "probability": probability,
383:                 }
384:                 for state, probability in zip(self.layer.states, self.probabilities)
385:             ],
386:         }
387: 
388:     def pretty(self, vocabularies: "Vocabularies | None" = None, *, max_states: int = 3) -> str:
389:         """Return a compact endpoint-distribution summary."""
390:         support_preview = ", ".join(
391:             (
392:                 f"{state.pretty(vocabularies)}@{probability:.3f}"
393:                 for state, probability in zip(
394:                     self.layer.states[:max_states],
395:                     self.probabilities[:max_states],
396:                 )
397:             )
398:         )
399:         if len(self.layer) > max_states:
400:             support_preview = f"{support_preview}, ..."
401:         return (
402:             "EndpointDistribution("
403:             f"t={self.layer.time_index}, "
404:             f"size={len(self.layer)}, "
405:             f"support=[{support_preview}])"
406:         )

(End of file - total 406 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/vocab.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/vocab.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from dataclasses import dataclass, field
4: from types import MappingProxyType
5: from typing import Generic, Iterator, Mapping, Protocol, Sequence, Tuple, TypeVar
6: 
7: from aimusic.core.config import StyleConfig
8: 
9: 
10: PITCH_CLASS_NAMES_12: Tuple[str, ...] = (
11:     "C",
12:     "C#",
13:     "D",
14:     "Eb",
15:     "E",
16:     "F",
17:     "F#",
18:     "G",
19:     "Ab",
20:     "A",
21:     "Bb",
22:     "B",
23: )
24: 
25: DEFAULT_METER_SIGNATURES: Tuple[str, ...] = ("4/4", "3/4", "5/4", "7/4")
26: DEFAULT_GROOVE_FAMILIES: Tuple[str, ...] = ("straight", "syncopated", "swing")
27: CORE_CHORD_QUALITIES: Tuple[str, ...] = ("maj", "min", "7", "dim")
28: 
29: 
30: class _TokenLike(Protocol):
31:     id: int
32:     label: str
33: 
34: 
35: TokenT = TypeVar("TokenT", bound=_TokenLike)
36: 
37: 
38: def _require_non_negative_int(name: str, value: int) -> None:
39:     if not isinstance(value, int) or isinstance(value, bool):
40:         raise TypeError(f"{name} must be an int.")
41:     if value < 0:
42:         raise ValueError(f"{name} must be >= 0.")
43: 
44: 
45: def _require_non_empty_str(name: str, value: str) -> None:
46:     if not isinstance(value, str):
47:         raise TypeError(f"{name} must be a string.")
48:     if not value.strip():
49:         raise ValueError(f"{name} must not be empty.")
50: 
51: 
52: def _coerce_int_tuple(name: str, values: Sequence[int]) -> Tuple[int, ...]:
53:     items = tuple(values)
54:     for idx, value in enumerate(items):
55:         _require_non_negative_int(f"{name}[{idx}]", value)
56:     if len(items) != len(set(items)):
57:         raise ValueError(f"{name} must not contain duplicate values.")
58:     return items
59: 
60: 
61: def _parse_meter_signature(signature: str) -> Tuple[int, int]:
62:     _require_non_empty_str("meter signature", signature)
63:     try:
64:         numerator_str, denominator_str = signature.split("/", maxsplit=1)
65:         numerator = int(numerator_str)
66:         denominator = int(denominator_str)
67:     except (TypeError, ValueError) as exc:
68:         raise ValueError(f"Invalid meter signature: {signature!r}") from exc
69: 
70:     if numerator <= 0 or denominator <= 0:
71:         raise ValueError(f"Invalid meter signature: {signature!r}")
72:     return numerator, denominator
73: 
74: 
75: def _strong_beats_for_meter(beats_per_bar: int) -> Tuple[int, ...]:
76:     if beats_per_bar == 4:
77:         return (0, 2)
78:     if beats_per_bar == 5:
79:         return (0, 3)
80:     if beats_per_bar == 7:
81:         return (0, 4)
82:     return (0,)
83: 
84: 
85: def _pitch_class_labels(cardinality: int) -> Tuple[str, ...]:
86:     if cardinality == 12:
87:         return PITCH_CLASS_NAMES_12
88:     return tuple(f"pc_{idx}" for idx in range(cardinality))
89: 
90: 
91: @dataclass(frozen=True)
92: class MeterToken:
93:     id: int
94:     label: str
95:     beats_per_bar: int
96:     strong_beats: Tuple[int, ...] = ()
97: 
98:     def __post_init__(self) -> None:
99:         _require_non_negative_int("id", self.id)
100:         _require_non_empty_str("label", self.label)
101:         _require_non_negative_int("beats_per_bar", self.beats_per_bar)
102:         if self.beats_per_bar == 0:
103:             raise ValueError("beats_per_bar must be > 0.")
104:         strong_beats = _coerce_int_tuple("strong_beats", self.strong_beats)
105:         if any(beat >= self.beats_per_bar for beat in strong_beats):
106:             raise ValueError("strong_beats must be valid beat indices within the bar.")
107:         object.__setattr__(self, "strong_beats", strong_beats)
108: 
109: 
110: @dataclass(frozen=True)
111: class BeatPositionToken:
112:     id: int
113:     label: str
114:     index: int
115: 
116:     def __post_init__(self) -> None:
117:         _require_non_negative_int("id", self.id)
118:         _require_non_empty_str("label", self.label)
119:         _require_non_negative_int("index", self.index)
120: 
121: 
122: @dataclass(frozen=True)
123: class BoundaryToken:
124:     id: int
125:     label: str
126:     level: int
127: 
128:     def __post_init__(self) -> None:
129:         _require_non_negative_int("id", self.id)
130:         _require_non_empty_str("label", self.label)
131:         _require_non_negative_int("level", self.level)
132: 
133: 
134: @dataclass(frozen=True)
135: class KeyToken:
136:     id: int
137:     label: str
138:     root_pc: int
139: 
140:     def __post_init__(self) -> None:
141:         _require_non_negative_int("id", self.id)
142:         _require_non_empty_str("label", self.label)
143:         _require_non_negative_int("root_pc", self.root_pc)
144: 
145: 
146: @dataclass(frozen=True)
147: class ChordToken:
148:     id: int
149:     label: str
150:     root_pc: int
151:     quality: str
152: 
153:     def __post_init__(self) -> None:
154:         _require_non_negative_int("id", self.id)
155:         _require_non_empty_str("label", self.label)
156:         _require_non_negative_int("root_pc", self.root_pc)
157:         _require_non_empty_str("quality", self.quality)
158: 
159: 
160: @dataclass(frozen=True)
161: class RoleToken:
162:     id: int
163:     label: str
164:     description: str
165: 
166:     def __post_init__(self) -> None:
167:         _require_non_negative_int("id", self.id)
168:         _require_non_empty_str("label", self.label)
169:         _require_non_empty_str("description", self.description)
170: 
171: 
172: @dataclass(frozen=True)
173: class HeadToken:
174:     id: int
175:     label: str
176:     description: str
177: 
178:     def __post_init__(self) -> None:
179:         _require_non_negative_int("id", self.id)
180:         _require_non_empty_str("label", self.label)
181:         _require_non_empty_str("description", self.description)
182: 
183: 
184: @dataclass(frozen=True)
185: class GrooveToken:
186:     id: int
187:     label: str
188:     family: str
189:     subdivision: int
190: 
191:     def __post_init__(self) -> None:
192:         _require_non_negative_int("id", self.id)
193:         _require_non_empty_str("label", self.label)
194:         _require_non_empty_str("family", self.family)
195:         _require_non_negative_int("subdivision", self.subdivision)
196:         if self.subdivision == 0:
197:             raise ValueError("subdivision must be > 0.")
198: 
199: 
200: @dataclass(frozen=True)
201: class TokenVocabulary(Generic[TokenT]):
202:     """Immutable vocabulary of typed token objects."""
203: 
204:     name: str
205:     tokens: Tuple[TokenT, ...]
206:     _id_map: Mapping[int, TokenT] = field(init=False, repr=False, compare=False)
207:     _label_map: Mapping[str, TokenT] = field(init=False, repr=False, compare=False)
208: 
209:     def __post_init__(self) -> None:
210:         _require_non_empty_str("name", self.name)
211:         tokens = tuple(self.tokens)
212:         if not tokens:
213:             raise ValueError(f"{self.name} vocabulary must not be empty.")
214: 
215:         ids = [token.id for token in tokens]
216:         labels = [token.label for token in tokens]
217:         if len(ids) != len(set(ids)):
218:             raise ValueError(f"{self.name} vocabulary contains duplicate token ids.")
219:         if len(labels) != len(set(labels)):
220:             raise ValueError(f"{self.name} vocabulary contains duplicate labels.")
221: 
222:         object.__setattr__(self, "tokens", tokens)
223:         object.__setattr__(self, "_id_map", MappingProxyType({token.id: token for token in tokens}))
224:         object.__setattr__(self, "_label_map", MappingProxyType({token.label: token for token in tokens}))
225: 
226:     @property
227:     def id_map(self) -> Mapping[int, TokenT]:
228:         return self._id_map
229: 
230:     @property
231:     def label_map(self) -> Mapping[str, TokenT]:
232:         return self._label_map
233: 
234:     def token_for_id(self, token_id: int) -> TokenT:
235:         return self._id_map[token_id]
236: 
237:     def token_for_label(self, label: str) -> TokenT:
238:         return self._label_map[label]
239: 
240:     def has_id(self, token_id: int) -> bool:
241:         return token_id in self._id_map
242: 
243:     def __iter__(self) -> Iterator[TokenT]:
244:         return iter(self.tokens)
245: 
246:     def __len__(self) -> int:
247:         return len(self.tokens)
248: 
249: 
250: @dataclass(frozen=True)
251: class Vocabularies:
252:     """Shared token vocabularies for all current BeatState dimensions."""
253: 
254:     meters: TokenVocabulary[MeterToken]
255:     beat_positions: TokenVocabulary[BeatPositionToken]
256:     boundaries: TokenVocabulary[BoundaryToken]
257:     keys: TokenVocabulary[KeyToken]
258:     chords: TokenVocabulary[ChordToken]
259:     roles: TokenVocabulary[RoleToken]
260:     heads: TokenVocabulary[HeadToken]
261:     grooves: TokenVocabulary[GrooveToken]
262: 
263: 
264: def _build_meter_vocabulary(signatures: Sequence[str]) -> TokenVocabulary[MeterToken]:
265:     tokens = []
266:     for token_id, signature in enumerate(dict.fromkeys(signatures)):
267:         beats_per_bar, _ = _parse_meter_signature(signature)
268:         tokens.append(
269:             MeterToken(
270:                 id=token_id,
271:                 label=signature,
272:                 beats_per_bar=beats_per_bar,
273:                 strong_beats=_strong_beats_for_meter(beats_per_bar),
274:             )
275:         )
276:     return TokenVocabulary(name="meters", tokens=tuple(tokens))
277: 
278: 
279: def _build_beat_position_vocabulary(max_beats_per_bar: int) -> TokenVocabulary[BeatPositionToken]:
280:     if max_beats_per_bar <= 0:
281:         raise ValueError("max_beats_per_bar must be > 0.")
282:     tokens = tuple(
283:         BeatPositionToken(id=idx, label=f"beat_{idx + 1}", index=idx)
284:         for idx in range(max_beats_per_bar)
285:     )
286:     return TokenVocabulary(name="beat_positions", tokens=tokens)
287: 
288: 
289: def _build_boundary_vocabulary() -> TokenVocabulary[BoundaryToken]:
290:     tokens = (
291:         BoundaryToken(id=0, label="none", level=0),
292:         BoundaryToken(id=1, label="local", level=1),
293:         BoundaryToken(id=2, label="phrase", level=2),
294:         BoundaryToken(id=3, label="section", level=3),
295:     )
296:     return TokenVocabulary(name="boundaries", tokens=tokens)
297: 
298: 
299: def _build_key_vocabulary(cardinality: int) -> TokenVocabulary[KeyToken]:
300:     if cardinality <= 0:
301:         raise ValueError("key cardinality must be > 0.")
302:     labels = _pitch_class_labels(cardinality)
303:     tokens = tuple(KeyToken(id=idx, label=labels[idx], root_pc=idx) for idx in range(cardinality))
304:     return TokenVocabulary(name="keys", tokens=tokens)
305: 
306: 
307: def _build_chord_vocabulary(chord_vocabulary_size: int) -> TokenVocabulary[ChordToken]:
308:     if chord_vocabulary_size <= 0:
309:         raise ValueError("chord_vocabulary_size must be > 0.")
310:     quality_count = len(CORE_CHORD_QUALITIES)
311:     if chord_vocabulary_size % quality_count != 0:
312:         raise ValueError("chord_vocabulary_size must be a multiple of the core chord-quality count.")
313: 
314:     root_cardinality = chord_vocabulary_size // quality_count
315:     root_labels = _pitch_class_labels(root_cardinality)
316: 
317:     tokens = []
318:     token_id = 0
319:     for root_pc, root_label in enumerate(root_labels):
320:         for quality in CORE_CHORD_QUALITIES:
321:             tokens.append(
322:                 ChordToken(
323:                     id=token_id,
324:                     label=f"{root_label}{quality}",
325:                     root_pc=root_pc,
326:                     quality=quality,
327:                 )
328:             )
329:             token_id += 1
330: 
331:     return TokenVocabulary(name="chords", tokens=tuple(tokens))
332: 
333: 
334: def _build_role_vocabulary() -> TokenVocabulary[RoleToken]:
335:     tokens = (
336:         RoleToken(id=0, label="hold", description="Maintain the current harmonic function."),
337:         RoleToken(id=1, label="prep", description="Prepare an upcoming structural change."),
338:         RoleToken(id=2, label="change", description="Introduce a local structural departure."),
339:         RoleToken(id=3, label="cad", description="Drive toward a cadential arrival."),
340:     )
341:     return TokenVocabulary(name="roles", tokens=tokens)
342: 
343: 
344: def _build_head_vocabulary() -> TokenVocabulary[HeadToken]:
345:     tokens = (
346:         HeadToken(id=0, label="rest", description="No melodic head anchor on this beat."),
347:         HeadToken(id=1, label="root", description="Anchor the melodic head on the chord root."),
348:         HeadToken(id=2, label="third", description="Anchor the melodic head on the chord third."),
349:         HeadToken(id=3, label="fifth", description="Anchor the melodic head on the chord fifth."),
350:         HeadToken(id=4, label="seventh", description="Anchor the melodic head on the chord seventh."),
351:         HeadToken(id=5, label="extension", description="Anchor the head on a color tone or extension."),
352:         HeadToken(id=6, label="upper_approach", description="Approach the target head from above."),
353:         HeadToken(id=7, label="lower_approach", description="Approach the target head from below."),
354:     )
355:     return TokenVocabulary(name="heads", tokens=tokens)
356: 
357: 
358: def _build_groove_vocabulary(families: Sequence[str]) -> TokenVocabulary[GrooveToken]:
359:     tokens = []
360:     groove_shapes = {
361:         "straight": (8, 16),
362:         "syncopated": (8, 16),
363:         "swing": (8,),
364:     }
365: 
366:     token_id = 0
367:     for family in dict.fromkeys(families):
368:         _require_non_empty_str("groove family", family)
369:         subdivisions = groove_shapes.get(family, (8, 16))
370:         for subdivision in subdivisions:
371:             tokens.append(
372:                 GrooveToken(
373:                     id=token_id,
374:                     label=f"{family}_{subdivision}ths",
375:                     family=family,
376:                     subdivision=subdivision,
377:                 )
378:             )
379:             token_id += 1
380: 
381:     return TokenVocabulary(name="grooves", tokens=tuple(tokens))
382: 
383: 
384: def build_default_vocabularies(style_config: StyleConfig | None = None) -> Vocabularies:
385:     """Build the shared first-pass structural vocabularies.
386: 
387:     The default path is 12-EDO oriented, but chord/key cardinality is parameterized by the
388:     configured vocabulary sizes so 19-EDO-compatible label spaces can be introduced later.
389:     """
390: 
391:     meter_signatures = (
392:         DEFAULT_METER_SIGNATURES if style_config is None else style_config.allowed_meters
393:     )
394:     groove_families = (
395:         DEFAULT_GROOVE_FAMILIES if style_config is None else style_config.groove_families
396:     )
397:     key_cardinality = 12 if style_config is None else style_config.key_vocabulary_size
398:     chord_vocabulary_size = 48 if style_config is None else style_config.chord_vocabulary_size
399: 
400:     meters = _build_meter_vocabulary(meter_signatures)
401:     beat_positions = _build_beat_position_vocabulary(
402:         max(token.beats_per_bar for token in meters)
403:     )
404:     return Vocabularies(
405:         meters=meters,
406:         beat_positions=beat_positions,
407:         boundaries=_build_boundary_vocabulary(),
408:         keys=_build_key_vocabulary(key_cardinality),
409:         chords=_build_chord_vocabulary(chord_vocabulary_size),
410:         roles=_build_role_vocabulary(),
411:         heads=_build_head_vocabulary(),
412:         grooves=_build_groove_vocabulary(groove_families),
413:     )
414: 
415: 
416: DEFAULT_VOCABULARIES = build_default_vocabularies()

(End of file - total 416 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/rng.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/rng.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import random
4: from dataclasses import dataclass
5: from typing import Sequence, Tuple, TypeVar
6: 
7: 
8: T = TypeVar("T")
9: _MASK_64 = (1 << 64) - 1
10: 
11: 
12: def _require_int(name: str, value: int, *, minimum: int = 0) -> None:
13:     if not isinstance(value, int) or isinstance(value, bool):
14:         raise TypeError(f"{name} must be an int.")
15:     if value < minimum:
16:         raise ValueError(f"{name} must be >= {minimum}.")
17: 
18: 
19: def _mix64(value: int) -> int:
20:     """SplitMix64-style integer mixer for deterministic key derivation."""
21:     value &= _MASK_64
22:     value ^= value >> 30
23:     value = (value * 0xBF58476D1CE4E5B9) & _MASK_64
24:     value ^= value >> 27
25:     value = (value * 0x94D049BB133111EB) & _MASK_64
26:     value ^= value >> 31
27:     return value & _MASK_64
28: 
29: 
30: def _seed_for(seed: int, stream: int) -> int:
31:     """Derive a concrete Python RNG seed from the logical key."""
32:     return _mix64(seed ^ (stream * 0x9E3779B97F4A7C15))
33: 
34: 
35: @dataclass(frozen=True)
36: class RNGKey:
37:     """Immutable random key with explicit stream threading."""
38: 
39:     seed: int
40:     stream: int = 0
41: 
42:     def __post_init__(self) -> None:
43:         _require_int("seed", self.seed, minimum=0)
44:         _require_int("stream", self.stream, minimum=0)
45: 
46:     def next_key(self, steps: int = 1) -> "RNGKey":
47:         """Advance the key stream deterministically."""
48:         _require_int("steps", steps, minimum=1)
49:         return RNGKey(seed=self.seed, stream=self.stream + steps)
50: 
51:     def split(self, count: int = 2) -> Tuple["RNGKey", ...]:
52:         """Derive child keys without mutating the current key."""
53:         _require_int("count", count, minimum=1)
54:         base = self.stream + 1
55:         return tuple(RNGKey(seed=self.seed, stream=base + idx) for idx in range(count))
56: 
57:     def spawn(self, tag: int) -> "RNGKey":
58:         """Derive a deterministic child stream keyed by an explicit tag."""
59:         _require_int("tag", tag, minimum=0)
60:         derived_stream = _mix64(self.stream ^ (tag + 1)) & 0x7FFFFFFF
61:         return RNGKey(seed=self.seed, stream=derived_stream)
62: 
63:     def generator(self) -> random.Random:
64:         """Create an isolated Python RNG for the current key."""
65:         return random.Random(_seed_for(self.seed, self.stream))
66: 
67: 
68: def random_unit(key: RNGKey) -> tuple[float, RNGKey]:
69:     """Sample a float in [0, 1) and return the advanced key."""
70:     rng = key.generator()
71:     return rng.random(), key.next_key()
72: 
73: 
74: def randint(key: RNGKey, start: int, stop: int) -> tuple[int, RNGKey]:
75:     """Sample an integer in [start, stop) and return the advanced key."""
76:     _require_int("start", start)
77:     _require_int("stop", stop)
78:     if stop <= start:
79:         raise ValueError("stop must be > start.")
80:     rng = key.generator()
81:     return rng.randrange(start, stop), key.next_key()
82: 
83: 
84: def choice(key: RNGKey, values: Sequence[T]) -> tuple[T, RNGKey]:
85:     """Sample one element from a non-empty sequence and return the advanced key."""
86:     if not values:
87:         raise ValueError("values must not be empty.")
88:     index, next_key_value = randint(key, 0, len(values))
89:     return values[index], next_key_value
90: 
91: 
92: def shuffle(key: RNGKey, values: Sequence[T]) -> tuple[Tuple[T, ...], RNGKey]:
93:     """Return a shuffled tuple plus the advanced key."""
94:     rng = key.generator()
95:     shuffled = list(values)
96:     rng.shuffle(shuffled)
97:     return tuple(shuffled), key.next_key()

(End of file - total 97 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/__init__.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/__init__.py</path>
<type>file</type>
<content>
1: """Core shared contracts and configuration."""

(End of file - total 1 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 4.7s)

_Thinking:_

Good, now let me read the remaining modules.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
gttm_features.py
priors.py
rhythm_features.py

(5 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
candidates.py
graph.py
plans.py
sb.py

(6 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
edo.py
tonal.py

(4 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
cli.py
main.py

(4 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/render"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/render</path>
<type>directory</type>
<entries>
__init__.py
__pycache__/
midi_render.py

(3 entries)
</entries>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory/edo.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory/edo.py</path>
<type>file</type>
<content>
1: from typing import Tuple
2: from aimusic.core.config import EDOConfig, MicrotonalRendering
3: 
4: 
5: class EDO:
6:     """
7:     Represents an Equal Division of the Octave (EDO) system
8:     and provides utilities for pitch math.
9:     """
10: 
11:     def __init__(self, config: EDOConfig):
12:         self.config = config
13: 
14:     def pitch_class(self, h: int) -> int:
15:         """
16:         Calculates the pitch class for a given pitch height.
17: 
18:         Args:
19:             h: The pitch height in EDO steps.
20: 
21:         Returns:
22:             The pitch class as an integer in Z_n.
23:         """
24:         return h % self.config.n
25: 
26:     def to_midi(self, h: int) -> Tuple[int, int]:
27:         """
28:         Converts an EDO pitch height to a MIDI note and pitch bend.
29: 
30:         Args:
31:             h: The pitch height in EDO steps.
32: 
33:         Returns:
34:             A tuple containing the MIDI note number and the pitch bend value.
35:             The pitch bend is an integer from -8192 to 8191.
36:         """
37:         if self.config.n == 12:
38:             # For 12-EDO, mapping is direct
39:             return (int(self.config.base_tuning + h), 0)
40: 
41:         if self.config.microtonal_rendering_method == MicrotonalRendering.MTS:
42:             # MTS would be handled by the renderer, not per-note.
43:             # For now, we can return a direct mapping and assume the
44:             # renderer is configured.
45:             # This is a simplification.
46:             midi_note = self.config.base_tuning + (h * 12 / self.config.n)
47:             return (round(midi_note), 0)
48: 
49:         # MPE rendering
50:         midi_note_float = self.config.base_tuning + h * (12 / self.config.n)
51:         nearest_midi_note = round(midi_note_float)
52:         
53:         pitch_diff_cents = (midi_note_float - nearest_midi_note) * 100
54:         
55:         # Calculate pitch bend value
56:         bend_range_cents = self.config.pitch_bend_range * 100
57:         bend_fraction = pitch_diff_cents / bend_range_cents
58:         
59:         # Clamp bend_fraction to [-0.5, 0.5] to stay within the nearest note
60:         bend_fraction = max(-0.5, min(0.5, bend_fraction))
61: 
62:         # Pitch bend is from -8192 to 8191
63:         pitch_bend = int(bend_fraction * 8191 * 2)
64: 
65:         return (int(nearest_midi_note), pitch_bend)
66: 
67:     def __repr__(self) -> str:
68:         return f"EDO(n={self.config.n})"

(End of file - total 68 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory/tonal.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/theory/tonal.py</path>
<type>file</type>
<content>
1: """tonal.py — Tonal system definition, chord templates, tonal distances.
2: 
3: Implements concepts from Lerdahl's Tonal Pitch Space (TPS) in an
4: EDO-generic manner.  All pitch classes live in Z_N where N is the
5: number of equal divisions of the octave.
6: 
7: Design principles (per readme §2.1):
8:   - Frozen dataclasses for data objects.
9:   - Pure functions with no hidden global state.
10:   - EDO as a simple parameter N, not hard-coded to 12.
11: """
12: 
13: from __future__ import annotations
14: 
15: from functools import lru_cache
16: from typing import Dict, FrozenSet, Tuple
17: 
18: from aimusic.theory.edo import EDO
19: 
20: 
21: # ===================================================================
22: # 1. Interval helpers — EDO-generic, pure functions
23: # ===================================================================
24: 
25: def pc(x: int, edo: int = 12) -> int:
26:     """Pitch-class: x mod edo."""
27:     return x % edo
28: 
29: 
30: def get_fifth_steps(edo: int) -> int:
31:     """Number of EDO steps in a perfect fifth (≈ 7/12 of the octave)."""
32:     return round(7 * edo / 12)
33: 
34: 
35: def get_fourth_steps(edo: int) -> int:
36:     """Number of EDO steps in a perfect fourth (≈ 5/12 of the octave)."""
37:     return round(5 * edo / 12)
38: 
39: 
40: def get_major_third_steps(edo: int) -> int:
41:     """Number of EDO steps in a major third (≈ 4/12 of the octave)."""
42:     return round(4 * edo / 12)
43: 
44: 
45: def get_minor_third_steps(edo: int) -> int:
46:     """Number of EDO steps in a minor third (≈ 3/12 of the octave)."""
47:     return round(3 * edo / 12)
48: 
49: 
50: def get_major_second_steps(edo: int) -> int:
51:     """Number of EDO steps in a major second / whole tone (≈ 2/12)."""
52:     return round(2 * edo / 12)
53: 
54: 
55: def get_minor_second_steps(edo: int) -> int:
56:     """Number of EDO steps in a minor second / semitone (≈ 1/12)."""
57:     return round(1 * edo / 12)
58: 
59: 
60: def is_fifth_down(a: int, b: int, edo: int = 12) -> bool:
61:     """True when root motion a → b is a perfect fifth downward.
62: 
63:     This is the standard circle-of-fifths resolution direction
64:     (e.g. G → C in 12-EDO, or step-11 → step-0 in 19-EDO).
65:     """
66:     return pc(a - b, edo) == get_fifth_steps(edo)
67: 
68: 
69: def is_fifth_up(a: int, b: int, edo: int = 12) -> bool:
70:     """True when root motion a → b is a perfect fifth upward.
71: 
72:     This is the Plagal cadence direction (IV → I, e.g. F → C).
73:     """
74:     return pc(b - a, edo) == get_fifth_steps(edo)
75: 
76: 
77: def is_major_second_up(a: int, b: int, edo: int = 12) -> bool:
78:     """True when root motion a → b is a major second upward.
79: 
80:     This is the Deceptive cadence direction (V → vi, e.g. G → A).
81:     """
82:     return pc(b - a, edo) == get_major_second_steps(edo)
83: 
84: 
85: # ===================================================================
86: # 2. Chord templates — defined in 12-EDO semitones, scaled to any EDO
87: # ===================================================================
88: 
89: # Each value is a tuple of intervals measured in 12-EDO semitones
90: # from the root.  The function chord_pitch_classes() scales these
91: # to the target EDO via round(interval * edo / 12).
92: _CHORD_INTERVALS_12: Dict[str, Tuple[int, ...]] = {
93:     # --- Triads ---
94:     "maj":   (0, 4, 7),
95:     "min":   (0, 3, 7),
96:     "dim":   (0, 3, 6),
97:     "aug":   (0, 4, 8),
98:     # --- Seventh chords ---
99:     "7":     (0, 4, 7, 10),
100:     "maj7":  (0, 4, 7, 11),
101:     "m7":    (0, 3, 7, 10),
102:     "m7b5":  (0, 3, 6, 10),
103:     "dim7":  (0, 3, 6, 9),
104:     # --- Sixth chords ---
105:     "6":     (0, 4, 7, 9),
106:     "m6":    (0, 3, 7, 9),
107:     "69":    (0, 2, 4, 7, 9),
108:     "m69":   (0, 2, 3, 7, 9),
109:     # --- Extended chords ---
110:     "9":     (0, 2, 4, 7, 10),
111:     "maj9":  (0, 2, 4, 7, 11),
112:     "m9":    (0, 2, 3, 7, 10),
113:     "m11":   (0, 2, 3, 5, 7, 10),
114:     "13":    (0, 2, 4, 5, 7, 9, 10),
115:     # --- Altered dominants ---
116:     "7b9":   (0, 1, 4, 7, 10),
117:     "7#11":  (0, 4, 6, 7, 10),
118:     # --- Suspended ---
119:     "sus4":  (0, 5, 7),
120:     "sus2":  (0, 2, 7),
121:     "sus7":  (0, 5, 7, 10),
122: }
123: 
124: ALL_QUALITIES: Tuple[str, ...] = tuple(sorted(_CHORD_INTERVALS_12.keys()))
125: 
126: 
127: def _scale_interval(semitones_12: int, edo: int) -> int:
128:     """Convert a 12-EDO interval to its nearest EDO-step equivalent."""
129:     return round(semitones_12 * edo / 12)
130: 
131: 
132: def chord_pitch_classes(
133:     root_pc: int, quality: str, edo: int = 12
134: ) -> FrozenSet[int]:
135:     """Expand a chord symbol into its constituent pitch classes.
136: 
137:     Args:
138:         root_pc: Root pitch class in Z_edo.
139:         quality: Chord quality string (e.g. "maj7", "m7", "7").
140:         edo:     Number of equal divisions of the octave.
141: 
142:     Returns:
143:         Frozenset of pitch classes belonging to the chord.
144: 
145:     Raises:
146:         ValueError: If *quality* is not a recognized template.
147:     """
148:     intervals = _CHORD_INTERVALS_12.get(quality)
149:     if intervals is None:
150:         raise ValueError(f"Unknown chord quality: {quality!r}")
151:     return frozenset(
152:         pc(root_pc + _scale_interval(iv, edo), edo) for iv in intervals
153:     )
154: 
155: 
156: # ===================================================================
157: # 3. Functional classification
158: # ===================================================================
159: 
160: _MINOR_QUALITIES = frozenset({"min", "m7", "m9", "m11", "m6", "m69", "m7b5"})
161: _DOMINANT_QUALITIES = frozenset({"7", "9", "13", "7b9", "7#11", "sus7"})
162: _TONIC_QUALITIES = frozenset({
163:     "maj", "maj7", "6", "69", "maj9", "min", "m6", "m69",
164: })
165: _SUBDOMINANT_QUALITIES = frozenset({
166:     "maj", "maj7", "min", "m7", "sus4", "sus2", "6",
167: })
168: 
169: 
170: def is_minorish(q: str) -> bool:
171:     """True if the quality belongs to the minor family."""
172:     return q in _MINOR_QUALITIES
173: 
174: 
175: def is_dominant(q: str) -> bool:
176:     """True if the quality belongs to the dominant-seventh family."""
177:     return q in _DOMINANT_QUALITIES
178: 
179: 
180: def is_tonic_family(q: str) -> bool:
181:     """True if the quality can function as a tonic chord."""
182:     return q in _TONIC_QUALITIES
183: 
184: 
185: def is_subdominant(q: str) -> bool:
186:     """True if the quality commonly appears on subdominant degrees.
187: 
188:     Note: Actual subdominant *function* also depends on scale degree;
189:     this classifier only checks the quality string.
190:     """
191:     return q in _SUBDOMINANT_QUALITIES
192: 
193: 
194: # ===================================================================
195: # 4. Tonal distance — Lerdahl's Tonal Pitch Space
196: # ===================================================================
197: 
198: @lru_cache(maxsize=4096)
199: def tonal_distance(a_root: int, b_root: int, edo: int = 12) -> float:
200:     """Circle-of-fifths distance between two roots (Lerdahl's *j*).
201: 
202:     Returns the shortest path on the circle of fifths, measured in
203:     fifth-steps.  Symmetric: d(a, b) == d(b, a).
204: 
205:     In 12-EDO, tonal_distance(0, 7) == 1  (C–G, one fifth apart).
206:     In 12-EDO, tonal_distance(0, 6) == 6  (C–F♯, tritone = maximally far).
207:     """
208:     f = get_fifth_steps(edo)
209: 
210:     def _cof_position(root: int) -> int:
211:         """Find the position of *root* on the circle of fifths."""
212:         for i in range(edo):
213:             if (i * f) % edo == root % edo:
214:                 return i
215:         return 0  # fallback for degenerate EDOs
216: 
217:     pos_a = _cof_position(a_root)
218:     pos_b = _cof_position(b_root)
219:     diff = abs(pos_a - pos_b)
220:     return min(diff, edo - diff)
221: 
222: 
223: @lru_cache(maxsize=4096)
224: def basic_space_distance(
225:     a_root: int, a_quality: str,
226:     b_root: int, b_quality: str,
227:     edo: int = 12,
228: ) -> float:
229:     """Lerdahl's TPS distance  δ(x, y) = j + k.
230: 
231:     *j* — Circle-of-fifths distance between roots.
232:     *k* — Non-common pitch classes across the basic-space hierarchy.
233: 
234:     The basic space has three levels (simplified from Lerdahl's five,
235:     since we operate without a global key context):
236: 
237:         Level a  –  {root}
238:         Level b  –  {root, fifth}
239:         Level c  –  all chord tones
240: 
241:     *k* is the sum of symmetric-difference sizes across all levels.
242:     Deeper levels (a, b) weigh heavier by being included in every
243:     higher level's comparison, exactly as in Lerdahl's formulation:
244:     a root change is more disruptive than a colour-tone change.
245: 
246:     Falls back to :func:`tonal_distance` alone when either quality
247:     string is unrecognised.
248:     """
249:     j = tonal_distance(a_root, b_root, edo)
250: 
251:     if (a_quality not in _CHORD_INTERVALS_12
252:             or b_quality not in _CHORD_INTERVALS_12):
253:         return float(j)
254: 
255:     fifth = get_fifth_steps(edo)
256: 
257:     # Build hierarchical basic-space levels for each chord.
258:     a_levels = (
259:         frozenset({pc(a_root, edo)}),                            # level a
260:         frozenset({pc(a_root, edo), pc(a_root + fifth, edo)}),   # level b
261:         chord_pitch_classes(a_root, a_quality, edo),             # level c
262:     )
263:     b_levels = (
264:         frozenset({pc(b_root, edo)}),                            # level b
265:         frozenset({pc(b_root, edo), pc(b_root + fifth, edo)}),   # level b
266:         chord_pitch_classes(b_root, b_quality, edo),             # level c
267:     )
268: 
269:     # k = total non-common tones across levels
270:     k = sum(
271:         len(al.symmetric_difference(bl))
272:         for al, bl in zip(a_levels, b_levels)
273:     )
274: 
275:     return float(j + k)
276: 
277: 
278: @lru_cache(maxsize=4096)
279: def nearest_roots(root_pc: int, edo: int = 12, limit: int = 3) -> Tuple[int, ...]:
280:     """Return the nearest pitch-class roots under the tonal metric.
281: 
282:     The result excludes ``root_pc`` itself and is ordered from most-related
283:     to less-related, using pitch-class order as a deterministic tiebreaker.
284:     """
285:     if limit <= 0:
286:         return ()
287: 
288:     candidates = []
289:     for other in range(edo):
290:         if other == root_pc % edo:
291:             continue
292:         candidates.append((tonal_distance(root_pc, other, edo), other))
293: 
294:     candidates.sort(key=lambda item: (item[0], item[1]))
295:     return tuple(root for _, root in candidates[:limit])
296: 
297: 
298: # ===================================================================
299: # 5. TonalSystem — high-level OO wrapper
300: # ===================================================================
301: 
302: class TonalSystem:
303:     """Defines a tonal system for a given EDO.
304: 
305:     Provides access to chord templates, functional classification,
306:     and tonal distance metrics.  Wraps the pure-function API above
307:     with an object that remembers the EDO context.
308:     """
309: 
310:     def __init__(self, edo: EDO):
311:         self.edo = edo
312:         self._n: int = edo.config.n
313: 
314:     # -- Chord templates ------------------------------------------------
315: 
316:     def available_qualities(self) -> Tuple[str, ...]:
317:         """Return all recognized chord-quality strings, sorted."""
318:         return ALL_QUALITIES
319: 
320:     def chord_pcs(self, root_pc: int, quality: str) -> FrozenSet[int]:
321:         """Expand a chord into its pitch classes under this EDO."""
322:         return chord_pitch_classes(root_pc, quality, self._n)
323: 
324:     # -- Distance metrics -----------------------------------------------
325: 
326:     def distance(
327:         self,
328:         a_root: int, a_quality: str,
329:         b_root: int, b_quality: str,
330:     ) -> float:
331:         """Lerdahl's TPS distance δ = j + k for this EDO."""
332:         return basic_space_distance(
333:             a_root, a_quality, b_root, b_quality, self._n
334:         )
335: 
336:     def fifths_distance(self, a_root: int, b_root: int) -> float:
337:         """Circle-of-fifths distance (j-component only)."""
338:         return tonal_distance(a_root, b_root, self._n)
339: 
340:     # -- Functional classification (static, quality-only) ---------------
341: 
342:     @staticmethod
343:     def classify(quality: str) -> str:
344:         """Classify a chord quality into a functional family.
345: 
346:         Returns one of: ``'dominant'``, ``'tonic'``, ``'diminished'``,
347:         ``'minor'``, ``'subdominant'``, or ``'unknown'``.
348: 
349:         Priority order matches GTTM's tension hierarchy:
350:         dominant > tonic > diminished > minor > subdominant.
351:         """
352:         if is_dominant(quality):
353:             return "dominant"
354:         if is_tonic_family(quality):
355:             return "tonic"
356:         if quality in {"dim", "dim7", "m7b5"}:
357:             return "diminished"
358:         if is_minorish(quality):
359:             return "minor"
360:         if is_subdominant(quality):
361:             return "subdominant"
362:         return "unknown"
363: 
364:     def __repr__(self) -> str:
365:         return f"TonalSystem(edo={self.edo})"

(End of file - total 365 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 3.3s)

_Thinking:_

Let me continue reading the remaining files.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/gttm_features.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/gttm_features.py</path>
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
81: 
82: 
83: class BranchType(Enum):
84:     RIGHT_TENSING = "Right-Branching (Tensing/Departure)"
85:     LEFT_RELAXING = "Left-Branching (Relaxing/Arrival)"
86:     STRONG_PROLONGATION = "Strong Prolongation (Static)"
87: 
88: 
89: @dataclass
90: class ProlongationalNode:
91:     event: MusicalEvent
92:     branch_type: Optional[BranchType] = None
93:     children: List["ProlongationalNode"] = field(default_factory=list)
94: 
95: 
96: def assign_prolongational_branching(
97:     tsr_node: TimeSpanNode, target_event: MusicalEvent
98: ) -> ProlongationalNode:
99:     """Assign simplified prolongational branch types from a TSR tree."""
100:     p_node = ProlongationalNode(event=target_event)
101: 
102:     for child in tsr_node.children:
103:         if child.head is None:
104:             continue
105: 
106:         child_p_node = ProlongationalNode(event=child.head)
107:         if target_event.root_pc == 0 and child.head.root_pc == 7:
108:             child_p_node.branch_type = BranchType.RIGHT_TENSING
109:         elif target_event.root_pc == 7 and child.head.root_pc == 0:
110:             child_p_node.branch_type = BranchType.LEFT_RELAXING
111:         else:
112:             child_p_node.branch_type = BranchType.STRONG_PROLONGATION
113:         p_node.children.append(child_p_node)
114: 
115:     return p_node
116: 
117: 
118: # ==========================================
119: # 2. BeatState-centric GTTM feature library
120: # Primary EPIC 2 implementation.
121: # ==========================================
122: W_METER_STABILITY = 1.0
123: W_GROOVE_CONTINUITY = 0.6
124: W_BOUNDARY_ON_STRONG = 0.9
125: W_BOUNDARY_ON_WEAK_PENALTY = 0.7
126: W_STRONG_BEAT_BIAS = 0.15
127: W_ILLEGAL_BEAT_PENALTY = 2.0
128: 
129: MeterSpec = MeterToken
130: DEFAULT_METERS: Mapping[int, MeterSpec] = DEFAULT_VOCABULARIES.meters.id_map
131: 
132: ANCHOR_HEADS = frozenset({"root", "third", "fifth", "seventh"})
133: APPROACH_HEADS = frozenset({"upper_approach", "lower_approach"})
134: ROLE_PROGRESSIONS = {
135:     ("hold", "hold"): 0.4,
136:     ("hold", "prep"): 0.25,
137:     ("prep", "change"): 0.3,
138:     ("prep", "cad"): 1.1,
139:     ("change", "hold"): 0.25,
140:     ("change", "cad"): 0.55,
141:     ("cad", "hold"): 0.6,
142: }
143: SEVENTH_COMPATIBLE_QUALITIES = frozenset({"7", "maj7", "m7", "dim7", "m7b5"})
144: 
145: 
146: @dataclass(frozen=True)
147: class TransitionWindow:
148:     """Optional local context around a BeatState transition."""
149: 
150:     left_state: Optional[BeatState] = None
151:     right_state: Optional[BeatState] = None
152: 
153: 
154: @dataclass(frozen=True)
155: class GTTMFeatureSpec:
156:     """Metadata for one named BeatState feature."""
157: 
158:     name: str
159:     family: str
160:     func: Callable[..., float]
161:     base_weight: float = 1.0
162: 
163: 
164: def beats_per_bar(
165:     meter_id: int,
166:     meters: Optional[Mapping[int, MeterSpec]] = None,
167: ) -> int:
168:     meter_map = DEFAULT_METERS if meters is None else meters
169:     spec = meter_map.get(meter_id)
170:     if spec is None:
171:         return 4
172:     return max(1, int(spec.beats_per_bar))
173: 
174: 
175: def is_strong_beat(beat_in_bar: int, beats_per_bar_value: int) -> bool:
176:     if beat_in_bar == 0:
177:         return True
178:     if beats_per_bar_value % 2 == 0 and beat_in_bar == (beats_per_bar_value // 2):
179:         return True
180:     return False
181: 
182: 
183: def beat_position_penalty(
184:     state: BeatState,
185:     meters: Optional[Mapping[int, MeterSpec]] = None,
186: ) -> float:
187:     beats = beats_per_bar(state.meter_id, meters)
188:     if state.beat_in_bar < 0 or state.beat_in_bar >= beats:
189:         return -W_ILLEGAL_BEAT_PENALTY
190:     return 0.0
191: 
192: 
193: def strong_beat_alignment(
194:     state: BeatState,
195:     meters: Optional[Mapping[int, MeterSpec]] = None,
196: ) -> float:
197:     beats = beats_per_bar(state.meter_id, meters)
198:     return W_STRONG_BEAT_BIAS if is_strong_beat(state.beat_in_bar, beats) else 0.0
199: 
200: 
201: def boundary_alignment_score(
202:     state: BeatState,
203:     meters: Optional[Mapping[int, MeterSpec]] = None,
204: ) -> float:
205:     if state.boundary_lvl <= 0:
206:         return 0.0
207: 
208:     beats = beats_per_bar(state.meter_id, meters)
209:     if is_strong_beat(state.beat_in_bar, beats):
210:         return W_BOUNDARY_ON_STRONG * float(state.boundary_lvl)
211:     return -W_BOUNDARY_ON_WEAK_PENALTY * float(state.boundary_lvl)
212: 
213: 
214: def grouping_window_score(
215:     prev_state: Optional[BeatState],
216:     curr_state: BeatState,
217:     next_state: Optional[BeatState],
218:     meters: Optional[Mapping[int, MeterSpec]] = None,
219: ) -> float:
220:     if prev_state is None or next_state is None or curr_state.boundary_lvl <= 0:
221:         return 0.0
222: 
223:     onset_bonus = 0.25 if prev_state.boundary_lvl <= 0 else 0.0
224:     next_beats = beats_per_bar(next_state.meter_id, meters)
225:     next_strong = 0.35 if is_strong_beat(next_state.beat_in_bar, next_beats) else 0.0
226:     return (onset_bonus + next_strong) * float(curr_state.boundary_lvl)
227: 
228: 
229: def _resolve_vocabularies(vocabularies: Optional[Vocabularies]) -> Vocabularies:
230:     return DEFAULT_VOCABULARIES if vocabularies is None else vocabularies
231: 
232: 
233: def _resolve_meters(meters: Optional[Mapping[int, MeterSpec]]) -> Mapping[int, MeterSpec]:
234:     return DEFAULT_METERS if meters is None else meters
235: 
236: 
237: def _resolve_edo(vocabularies: Vocabularies, edo: Optional[int]) -> int:
238:     return len(vocabularies.keys) if edo is None else edo
239: 
240: 
241: def _role_token(state: BeatState, vocabularies: Vocabularies) -> Optional[RoleToken]:
242:     if vocabularies.roles.has_id(state.role_id):
243:         return vocabularies.roles.token_for_id(state.role_id)
244:     return None
245: 
246: 
247: def _head_token(state: BeatState, vocabularies: Vocabularies) -> Optional[HeadToken]:
248:     if vocabularies.heads.has_id(state.head_id):
249:         return vocabularies.heads.token_for_id(state.head_id)
250:     return None
251: 
252: 
253: def _groove_token(state: BeatState, vocabularies: Vocabularies) -> Optional[GrooveToken]:
254:     if vocabularies.grooves.has_id(state.groove_id):
255:         return vocabularies.grooves.token_for_id(state.groove_id)
256:     return None
257: 
258: 
259: def _key_token(state: BeatState, vocabularies: Vocabularies) -> Optional[KeyToken]:
260:     if vocabularies.keys.has_id(state.key_id):
261:         return vocabularies.keys.token_for_id(state.key_id)
262:     return None
263: 
264: 
265: def _chord_token(state: BeatState, vocabularies: Vocabularies) -> Optional[ChordToken]:
266:     if vocabularies.chords.has_id(state.chord_id):
267:         return vocabularies.chords.token_for_id(state.chord_id)
268:     return None
269: 
270: 
271: @lru_cache(maxsize=4096)
272: def _cached_basic_space_distance(
273:     a_root: int,
274:     a_quality: str,
275:     b_root: int,
276:     b_quality: str,
277:     edo: int,
278: ) -> float:
279:     return basic_space_distance(a_root, a_quality, b_root, b_quality, edo)
280: 
281: 
282: def harmonic_distance_cache_info():
283:     """Expose tonal-distance cache info for diagnostics/tests."""
284:     return _cached_basic_space_distance.cache_info()
285: 
286: 
287: def tonal_neighbor_cache_info():
288:     """Expose tonal-neighbor cache info for diagnostics/tests."""
289:     return nearest_roots.cache_info()
290: 
291: 
292: def meter_stability_feature(
293:     prev_state: BeatState,
294:     next_state: BeatState,
295:     t: int,
296:     window: Optional[TransitionWindow] = None,
297:     meters: Optional[Mapping[int, MeterSpec]] = None,
298:     vocabularies: Optional[Vocabularies] = None,
299:     edo: Optional[int] = None,
300: ) -> float:
301:     del t, window, meters, vocabularies, edo
302:     return 1.0 if prev_state.meter_id == next_state.meter_id else -1.0
303: 
304: 
305: def beat_position_validity_feature(
306:     prev_state: BeatState,
307:     next_state: BeatState,
308:     t: int,
309:     window: Optional[TransitionWindow] = None,
310:     meters: Optional[Mapping[int, MeterSpec]] = None,
311:     vocabularies: Optional[Vocabularies] = None,
312:     edo: Optional[int] = None,
313: ) -> float:
314:     del prev_state, t, window, vocabularies, edo
315:     return beat_position_penalty(next_state, meters)
316: 
317: 
318: def boundary_placement_feature(
319:     prev_state: BeatState,
320:     next_state: BeatState,
321:     t: int,
322:     window: Optional[TransitionWindow] = None,
323:     meters: Optional[Mapping[int, MeterSpec]] = None,
324:     vocabularies: Optional[Vocabularies] = None,
325:     edo: Optional[int] = None,
326: ) -> float:
327:     del prev_state, t, window, vocabularies, edo
328:     return boundary_alignment_score(next_state, meters)
329: 
330: 
331: def strong_beat_bias_feature(
332:     prev_state: BeatState,
333:     next_state: BeatState,
334:     t: int,
335:     window: Optional[TransitionWindow] = None,
336:     meters: Optional[Mapping[int, MeterSpec]] = None,
337:     vocabularies: Optional[Vocabularies] = None,
338:     edo: Optional[int] = None,
339: ) -> float:
340:     del prev_state, t, window, vocabularies, edo
341:     return strong_beat_alignment(next_state, meters)
342: 
343: 
344: def grouping_onset_feature(
345:     prev_state: BeatState,
346:     next_state: BeatState,
347:     t: int,
348:     window: Optional[TransitionWindow] = None,
349:     meters: Optional[Mapping[int, MeterSpec]] = None,
350:     vocabularies: Optional[Vocabularies] = None,
351:     edo: Optional[int] = None,
352: ) -> float:
353:     del t, window, meters, vocabularies, edo
354:     if next_state.boundary_lvl <= 0:
355:         return 0.0
356:     if prev_state.boundary_lvl <= 0:
357:         return 0.45 * float(next_state.boundary_lvl)
358:     return -0.2 * float(next_state.boundary_lvl)
359: 
360: 
361: def grouping_boundary_resolution_feature(
362:     prev_state: BeatState,
363:     next_state: BeatState,
364:     t: int,
365:     window: Optional[TransitionWindow] = None,
366:     meters: Optional[Mapping[int, MeterSpec]] = None,
367:     vocabularies: Optional[Vocabularies] = None,
368:     edo: Optional[int] = None,
369: ) -> float:
370:     del t, vocabularies, edo
371:     if window is None:
372:         return 0.0
373:     return grouping_window_score(prev_state, next_state, window.right_state, meters)
374: 
375: 
376: def local_grouping_feature(
377:     prev_state: BeatState,
378:     next_state: BeatState,
379:     t: int,
380:     window: Optional[TransitionWindow] = None,
381:     meters: Optional[Mapping[int, MeterSpec]] = None,
382:     vocabularies: Optional[Vocabularies] = None,
383:     edo: Optional[int] = None,
384: ) -> float:
385:     """Backward-compatible alias for the windowed grouping-resolution feature."""
386:     return grouping_boundary_resolution_feature(
387:         prev_state,
388:         next_state,
389:         t,
390:         window=window,
391:         meters=meters,
392:         vocabularies=vocabularies,
393:         edo=edo,
394:     )
395: 
396: 
397: def grouping_downbeat_alignment_feature(
398:     prev_state: BeatState,
399:     next_state: BeatState,
400:     t: int,
401:     window: Optional[TransitionWindow] = None,
402:     meters: Optional[Mapping[int, MeterSpec]] = None,
403:     vocabularies: Optional[Vocabularies] = None,
404:     edo: Optional[int] = None,
405: ) -> float:
406:     del prev_state, t, window, vocabularies, edo
407:     if next_state.boundary_lvl < 2:
408:         return 0.0
409:     beats = beats_per_bar(next_state.meter_id, meters)
410:     if next_state.beat_in_bar == 0:
411:         return 0.55 * float(next_state.boundary_lvl)
412:     if is_strong_beat(next_state.beat_in_bar, beats):
413:         return 0.2 * float(next_state.boundary_lvl)
414:     return -0.4 * float(next_state.boundary_lvl)
415: 
416: 
417: def harmonic_key_proximity_feature(
418:     prev_state: BeatState,
419:     next_state: BeatState,
420:     t: int,
421:     window: Optional[TransitionWindow] = None,
422:     meters: Optional[Mapping[int, MeterSpec]] = None,
423:     vocabularies: Optional[Vocabularies] = None,
424:     edo: Optional[int] = None,
425: ) -> float:
426:     del t, window, meters
427:     resolved_vocabs = _resolve_vocabularies(vocabularies)
428:     key_a = _key_token(prev_state, resolved_vocabs)
429:     key_b = _key_token(next_state, resolved_vocabs)
430:     if key_a is None or key_b is None:
431:         return -1.0
432:     resolved_edo = _resolve_edo(resolved_vocabs, edo)
433:     distance = tonal_distance(key_a.root_pc, key_b.root_pc, resolved_edo)
434:     return 1.0 / (1.0 + distance)
435: 
436: 
437: def harmonic_key_neighbor_feature(
438:     prev_state: BeatState,
439:     next_state: BeatState,
440:     t: int,
441:     window: Optional[TransitionWindow] = None,
442:     meters: Optional[Mapping[int, MeterSpec]] = None,
443:     vocabularies: Optional[Vocabularies] = None,
444:     edo: Optional[int] = None,
445: ) -> float:
446:     del t, window, meters
447:     resolved_vocabs = _resolve_vocabularies(vocabularies)
448:     key_a = _key_token(prev_state, resolved_vocabs)
449:     key_b = _key_token(next_state, resolved_vocabs)
450:     if key_a is None or key_b is None:
451:         return -0.5
452:     resolved_edo = _resolve_edo(resolved_vocabs, edo)
453:     if key_a.root_pc == key_b.root_pc:
454:         return 0.6
455:     neighbors = nearest_roots(key_a.root_pc, resolved_edo, limit=3)
456:     return 0.4 if key_b.root_pc in neighbors else -0.35
457: 
458: 
459: def harmonic_chord_proximity_feature(
460:     prev_state: BeatState,
461:     next_state: BeatState,
462:     t: int,
463:     window: Optional[TransitionWindow] = None,
464:     meters: Optional[Mapping[int, MeterSpec]] = None,
465:     vocabularies: Optional[Vocabularies] = None,
466:     edo: Optional[int] = None,
467: ) -> float:
468:     del t, window, meters
469:     resolved_vocabs = _resolve_vocabularies(vocabularies)
470:     chord_a = _chord_token(prev_state, resolved_vocabs)
471:     chord_b = _chord_token(next_state, resolved_vocabs)
472:     if chord_a is None or chord_b is None:
473:         return -1.0
474:     resolved_edo = _resolve_edo(resolved_vocabs, edo)
475:     distance = _cached_basic_space_distance(
476:         chord_a.root_pc,
477:         chord_a.quality,
478:         chord_b.root_pc,
479:         chord_b.quality,
480:         resolved_edo,
481:     )
482:     return 1.0 / (1.0 + distance)
483: 
484: 
485: def cadential_harmonic_motion_feature(
486:     prev_state: BeatState,
487:     next_state: BeatState,
488:     t: int,
489:     window: Optional[TransitionWindow] = None,
490:     meters: Optional[Mapping[int, MeterSpec]] = None,
491:     vocabularies: Optional[Vocabularies] = None,
492:     edo: Optional[int] = None,
493: ) -> float:
494:     del t, window, meters
495:     resolved_vocabs = _resolve_vocabularies(vocabularies)
496:     role = _role_token(next_state, resolved_vocabs)
497:     chord_a = _chord_token(prev_state, resolved_vocabs)
498:     chord_b = _chord_token(next_state, resolved_vocabs)
499:     if role is None or chord_a is None or chord_b is None:
500:         return 0.0
501: 
502:     resolved_edo = _resolve_edo(resolved_vocabs, edo)
503:     is_cadential_motion = (
504:         tonal_distance(chord_a.root_pc, chord_b.root_pc, resolved_edo) == 1
505:         and is_dominant(chord_a.quality)
506:         and is_tonic_family(chord_b.quality)
507:     )
508: 
509:     if role.label == "cad":
510:         return 1.6 if is_cadential_motion else -0.8
511:     if is_cadential_motion:
512:         return 0.35
513:     return 0.0
514: 
515: 
516: def role_meter_alignment_feature(
517:     prev_state: BeatState,
518:     next_state: BeatState,
519:     t: int,
520:     window: Optional[TransitionWindow] = None,
521:     meters: Optional[Mapping[int, MeterSpec]] = None,
522:     vocabularies: Optional[Vocabularies] = None,
523:     edo: Optional[int] = None,
524: ) -> float:
525:     del prev_state, t, window, edo
526:     resolved_vocabs = _resolve_vocabularies(vocabularies)
527:     role = _role_token(next_state, resolved_vocabs)
528:     if role is None:
529:         return -0.3
530: 
531:     beats = beats_per_bar(next_state.meter_id, meters)
532:     strong = is_strong_beat(next_state.beat_in_bar, beats)
533:     if role.label == "cad":
534:         return 1.0 if strong else -1.0
535:     if role.label == "prep":
536:         return 0.45 if not strong else -0.2
537:     if role.label == "change":
538:         return 0.5 if next_state.boundary_lvl > 0 else -0.2
539:     return 0.35 if next_state.boundary_lvl == 0 else -0.25
540: 
541: 
542: def role_transition_feature(
543:     prev_state: BeatState,
544:     next_state: BeatState,
545:     t: int,
546:     window: Optional[TransitionWindow] = None,
547:     meters: Optional[Mapping[int, MeterSpec]] = None,
548:     vocabularies: Optional[Vocabularies] = None,
549:     edo: Optional[int] = None,
550: ) -> float:
551:     del t, window, meters, edo
552:     resolved_vocabs = _resolve_vocabularies(vocabularies)
553:     prev_role = _role_token(prev_state, resolved_vocabs)
554:     next_role = _role_token(next_state, resolved_vocabs)
555:     if prev_role is None or next_role is None:
556:         return -0.2
557:     if prev_role.label == next_role.label:
558:         return 0.25
559:     return ROLE_PROGRESSIONS.get((prev_role.label, next_role.label), -0.3)
560: 
561: 
562: def head_anchor_feature(
563:     prev_state: BeatState,
564:     next_state: BeatState,
565:     t: int,
566:     window: Optional[TransitionWindow] = None,
567:     meters: Optional[Mapping[int, MeterSpec]] = None,
568:     vocabularies: Optional[Vocabularies] = None,
569:     edo: Optional[int] = None,
570: ) -> float:
571:     del prev_state, t, window, edo
572:     resolved_vocabs = _resolve_vocabularies(vocabularies)
573:     head = _head_token(next_state, resolved_vocabs)
574:     chord = _chord_token(next_state, resolved_vocabs)
575:     if head is None or chord is None:
576:         return -0.3
577: 
578:     beats = beats_per_bar(next_state.meter_id, meters)
579:     strong = is_strong_beat(next_state.beat_in_bar, beats)
580:     label = head.label
581:     if label in {"root", "third", "fifth"}:
582:         return 0.9 if strong else 0.35
583:     if label == "seventh":
584:         if chord.quality in SEVENTH_COMPATIBLE_QUALITIES:
585:             return 0.75 if strong else 0.3
586:         return -0.2
587:     if label == "extension":
588:         return -0.15 if strong else 0.2
589:     if label in APPROACH_HEADS:
590:         return -0.35 if strong else 0.3
591:     return 0.1 if next_state.boundary_lvl > 0 else -0.05
592: 
593: 
594: def head_resolution_feature(
595:     prev_state: BeatState,
596:     next_state: BeatState,
597:     t: int,
598:     window: Optional[TransitionWindow] = None,
599:     meters: Optional[Mapping[int, MeterSpec]] = None,
600:     vocabularies: Optional[Vocabularies] = None,
601:     edo: Optional[int] = None,
602: ) -> float:
603:     del t, window, meters, edo
604:     resolved_vocabs = _resolve_vocabularies(vocabularies)
605:     prev_head = _head_token(prev_state, resolved_vocabs)
606:     next_head = _head_token(next_state, resolved_vocabs)
607:     if prev_head is None or next_head is None:
608:         return -0.2
609: 
610:     if prev_head.label in APPROACH_HEADS and next_head.label in ANCHOR_HEADS:
611:         return 0.85
612:     if prev_head.label in APPROACH_HEADS and next_head.label in APPROACH_HEADS:
613:         return -0.55
614:     if next_head.label in APPROACH_HEADS and next_state.boundary_lvl > 0:
615:         return -0.25
616:     return 0.0
617: 
618: 
619: def groove_continuity_feature(
620:     prev_state: BeatState,
621:     next_state: BeatState,
622:     t: int,
623:     window: Optional[TransitionWindow] = None,
624:     meters: Optional[Mapping[int, MeterSpec]] = None,
625:     vocabularies: Optional[Vocabularies] = None,
626:     edo: Optional[int] = None,
627: ) -> float:
628:     del t, window, meters, edo
629:     resolved_vocabs = _resolve_vocabularies(vocabularies)
630:     groove_a = _groove_token(prev_state, resolved_vocabs)
631:     groove_b = _groove_token(next_state, resolved_vocabs)
632:     if groove_a is None or groove_b is None:
633:         return -0.5
634:     if prev_state.groove_id == next_state.groove_id:
635:         return 1.0
636:     if groove_a.family == groove_b.family:
637:         return 0.4
638:     return -0.5
639: 
640: 
641: def groove_boundary_change_feature(
642:     prev_state: BeatState,
643:     next_state: BeatState,
644:     t: int,
645:     window: Optional[TransitionWindow] = None,
646:     meters: Optional[Mapping[int, MeterSpec]] = None,
647:     vocabularies: Optional[Vocabularies] = None,
648:     edo: Optional[int] = None,
649: ) -> float:
650:     del t, window, meters, edo
651:     resolved_vocabs = _resolve_vocabularies(vocabularies)
652:     groove_a = _groove_token(prev_state, resolved_vocabs)
653:     groove_b = _groove_token(next_state, resolved_vocabs)
654:     if groove_a is None or groove_b is None:
655:         return -0.25
656:     if groove_a.family == groove_b.family:
657:         return 0.2 if next_state.boundary_lvl == 0 else 0.1
658:     if next_state.boundary_lvl > 0:
659:         return 0.55
660:     return -0.8
661: 
662: 
663: FEATURE_REGISTRY: Dict[str, GTTMFeatureSpec] = {
664:     "meter_stability": GTTMFeatureSpec("meter_stability", "meter", meter_stability_feature, 1.0),
665:     "beat_position_validity": GTTMFeatureSpec(
666:         "beat_position_validity", "meter", beat_position_validity_feature, 1.0
667:     ),
668:     "boundary_placement": GTTMFeatureSpec(
669:         "boundary_placement", "meter", boundary_placement_feature, 1.0
670:     ),
671:     "strong_beat_bias": GTTMFeatureSpec(
672:         "strong_beat_bias", "meter", strong_beat_bias_feature, 1.0
673:     ),
674:     "grouping_onset": GTTMFeatureSpec("grouping_onset", "grouping", grouping_onset_feature, 1.0),
675:     "grouping_boundary_resolution": GTTMFeatureSpec(
676:         "grouping_boundary_resolution", "grouping", grouping_boundary_resolution_feature, 1.0
677:     ),
678:     "grouping_downbeat_alignment": GTTMFeatureSpec(
679:         "grouping_downbeat_alignment", "grouping", grouping_downbeat_alignment_feature, 1.0
680:     ),
681:     "harmonic_key_proximity": GTTMFeatureSpec(
682:         "harmonic_key_proximity", "harmonic", harmonic_key_proximity_feature, 1.0
683:     ),
684:     "harmonic_key_neighbor": GTTMFeatureSpec(
685:         "harmonic_key_neighbor", "harmonic", harmonic_key_neighbor_feature, 0.8
686:     ),
687:     "harmonic_chord_proximity": GTTMFeatureSpec(
688:         "harmonic_chord_proximity", "harmonic", harmonic_chord_proximity_feature, 1.2
689:     ),
690:     "cadential_harmonic_motion": GTTMFeatureSpec(
691:         "cadential_harmonic_motion", "harmonic", cadential_harmonic_motion_feature, 1.0
692:     ),
693:     "role_meter_alignment": GTTMFeatureSpec(
694:         "role_meter_alignment", "prolongational_role", role_meter_alignment_feature, 1.0
695:     ),
696:     "role_transition": GTTMFeatureSpec(
697:         "role_transition", "prolongational_role", role_transition_feature, 0.9
698:     ),
699:     "head_anchor": GTTMFeatureSpec("head_anchor", "melodic_head", head_anchor_feature, 1.0),
700:     "head_resolution": GTTMFeatureSpec(
701:         "head_resolution", "melodic_head", head_resolution_feature, 1.0
702:     ),
703:     "groove_continuity": GTTMFeatureSpec(
704:         "groove_continuity", "groove", groove_continuity_feature, 1.0
705:     ),
706:     "groove_boundary_change": GTTMFeatureSpec(
707:         "groove_boundary_change", "groove", groove_boundary_change_feature, 1.0
708:     ),
709: }
710: 
711: BEATSTATE_FEATURES: Dict[str, Callable[..., float]] = {
712:     name: spec.func for name, spec in FEATURE_REGISTRY.items()
713: }
714: 
715: 
716: def _family_weight(weights: PriorWeights, family: str) -> float:
717:     return float(getattr(weights, family))
718: 
719: 
720: def transition_feature_vector(
721:     prev_state: BeatState,
722:     next_state: BeatState,
723:     t: int,
724:     window: Optional[TransitionWindow] = None,
725:     meters: Optional[Mapping[int, MeterSpec]] = None,
726:     vocabularies: Optional[Vocabularies] = None,
727:     edo: Optional[int] = None,
728: ) -> Dict[str, float]:
729:     """Compute the raw BeatState feature vector for one transition."""
730:     meter_map = _resolve_meters(meters)
731:     resolved_vocabs = _resolve_vocabularies(vocabularies)
732:     resolved_edo = _resolve_edo(resolved_vocabs, edo)
733:     return {
734:         name: spec.func(
735:             prev_state,
736:             next_state,
737:             t,
738:             window,
739:             meter_map,
740:             resolved_vocabs,
741:             resolved_edo,
742:         )
743:         for name, spec in FEATURE_REGISTRY.items()
744:     }
745: 
746: 
747: def transition_family_scores(
748:     prev_state: BeatState,
749:     next_state: BeatState,
750:     t: int,
751:     window: Optional[TransitionWindow] = None,
752:     meters: Optional[Mapping[int, MeterSpec]] = None,
753:     vocabularies: Optional[Vocabularies] = None,
754:     edo: Optional[int] = None,
755: ) -> Dict[str, float]:
756:     """Aggregate raw feature values by the six recommended feature families."""
757:     family_scores: Dict[str, float] = {
758:         "meter": 0.0,
759:         "grouping": 0.0,
760:         "harmonic": 0.0,
761:         "prolongational_role": 0.0,
762:         "melodic_head": 0.0,
763:         "groove": 0.0,
764:     }
765:     raw_features = transition_feature_vector(
766:         prev_state,
767:         next_state,
768:         t,
769:         window=window,
770:         meters=meters,
771:         vocabularies=vocabularies,
772:         edo=edo,
773:     )
774:     for name, value in raw_features.items():
775:         family_scores[FEATURE_REGISTRY[name].family] += value
776:     return family_scores
777: 
778: 
779: def weighted_feature_breakdown(
780:     prev_state: BeatState,
781:     next_state: BeatState,
782:     t: int,
783:     window: Optional[TransitionWindow] = None,
784:     meters: Optional[Mapping[int, MeterSpec]] = None,
785:     vocabularies: Optional[Vocabularies] = None,
786:     edo: Optional[int] = None,
787:     weights: Optional[PriorWeights] = None,
788: ) -> Dict[str, float]:
789:     """Return the weighted contribution of every named feature."""
790:     resolved_weights = PriorWeights() if weights is None else weights
791:     raw_features = transition_feature_vector(
792:         prev_state,
793:         next_state,
794:         t,
795:         window=window,
796:         meters=meters,
797:         vocabularies=vocabularies,
798:         edo=edo,
799:     )
800:     breakdown: Dict[str, float] = {}
801:     for name, value in raw_features.items():
802:         spec = FEATURE_REGISTRY[name]
803:         breakdown[name] = spec.base_weight * _family_weight(resolved_weights, spec.family) * value
804:     return breakdown
805: 
806: 
807: def calculate_gttm_score(
808:     prev_state: BeatState,
809:     next_state: BeatState,
810:     t: int,
811:     window: Optional[TransitionWindow] = None,
812:     meters: Optional[Mapping[int, MeterSpec]] = None,
813:     vocabularies: Optional[Vocabularies] = None,
814:     edo: Optional[int] = None,
815:     weights: Optional[PriorWeights] = None,
816: ) -> float:
817:     """Return the weighted structural preference score for a transition."""
818:     return float(
819:         sum(
820:             weighted_feature_breakdown(
821:                 prev_state,
822:                 next_state,
823:                 t,
824:                 window=window,
825:                 meters=meters,
826:                 vocabularies=vocabularies,
827:                 edo=edo,
828:                 weights=weights,
829:             ).values()
830:         )
831:     )
832: 
833: 
834: def calculate_gttm_energy(
835:     prev_state: BeatState,
836:     next_state: BeatState,
837:     t: int,
838:     window: Optional[TransitionWindow] = None,
839:     meters: Optional[Mapping[int, MeterSpec]] = None,
840:     vocabularies: Optional[Vocabularies] = None,
841:     edo: Optional[int] = None,
842:     weights: Optional[PriorWeights] = None,
843: ) -> float:
844:     """Return a graph-friendly energy, where lower is structurally better."""
845:     return -calculate_gttm_score(
846:         prev_state,
847:         next_state,
848:         t,
849:         window=window,
850:         meters=meters,
851:         vocabularies=vocabularies,
852:         edo=edo,
853:         weights=weights,
854:     )
855: 
856: 
857: def transition_energy(
858:     prev_state: BeatState,
859:     next_state: BeatState,
860:     t: int,
861:     window: Optional[TransitionWindow] = None,
862:     meters: Optional[Mapping[int, MeterSpec]] = None,
863:     vocabularies: Optional[Vocabularies] = None,
864:     edo: Optional[int] = None,
865:     weights: Optional[PriorWeights] = None,
866: ) -> float:
867:     """Backward-compatible alias for the weighted structural score."""
868:     return calculate_gttm_score(
869:         prev_state,
870:         next_state,
871:         t,
872:         window=window,
873:         meters=meters,
874:         vocabularies=vocabularies,
875:         edo=edo,
876:         weights=weights,
877:     )

(End of file - total 877 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/priors.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/priors.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: import json
4: from dataclasses import dataclass, field
5: from math import isfinite
6: from pathlib import Path
7: from typing import Optional, Protocol, Sequence, Tuple, runtime_checkable
8: 
9: from aimusic.core.config import (
10:     NeuralPriorConfig,
11:     PlaceholderPriorMode,
12:     PriorFactorization,
13:     PriorWeights,
14: )
15: from aimusic.core.core_types import BeatState
16: from aimusic.scoring.gttm_features import TransitionWindow, calculate_gttm_energy
17: 
18: 
19: STRUCTURAL_STREAM_NAMES: Tuple[str, ...] = (
20:     "meter",
21:     "beat_position",
22:     "boundary",
23:     "key",
24:     "chord",
25:     "role",
26:     "head",
27:     "groove",
28: )
29: 
30: 
31: MetadataPairs = Tuple[Tuple[str, str], ...]
32: 
33: 
34: def _require_int(name: str, value: int, *, minimum: int | None = None) -> None:
35:     if not isinstance(value, int) or isinstance(value, bool):
36:         raise TypeError(f"{name} must be an int.")
37:     if minimum is not None and value < minimum:
38:         raise ValueError(f"{name} must be >= {minimum}.")
39: 
40: 
41: def _require_real(name: str, value: float) -> None:
42:     if not isinstance(value, (int, float)) or isinstance(value, bool):
43:         raise TypeError(f"{name} must be a real number.")
44:     if not isfinite(float(value)):
45:         raise ValueError(f"{name} must be finite.")
46: 
47: 
48: def _require_non_empty_str(name: str, value: str) -> None:
49:     if not isinstance(value, str):
50:         raise TypeError(f"{name} must be a string.")
51:     if not value.strip():
52:         raise ValueError(f"{name} must not be empty.")
53: 
54: 
55: def _require_optional_path_str(name: str, value: Optional[str]) -> None:
56:     if value is None:
57:         return
58:     if not isinstance(value, str) or not value.strip():
59:         raise ValueError(f"{name} must be None or a non-empty string.")
60: 
61: 
62: def _coerce_state_tuple(name: str, states: Sequence[BeatState]) -> Tuple[BeatState, ...]:
63:     items = tuple(states)
64:     if any(not isinstance(state, BeatState) for state in items):
65:         raise TypeError(f"{name} must contain only BeatState instances.")
66:     return items
67: 
68: 
69: def _coerce_metadata(name: str, metadata: Sequence[Tuple[str, str]]) -> MetadataPairs:
70:     items = tuple(metadata)
71:     normalized: list[Tuple[str, str]] = []
72:     for idx, item in enumerate(items):
73:         if not isinstance(item, tuple) or len(item) != 2:
74:             raise ValueError(f"{name}[{idx}] must be a 2-item (key, value) tuple.")
75:         key, value = item
76:         _require_non_empty_str(f"{name}[{idx}][0]", key)
77:         _require_non_empty_str(f"{name}[{idx}][1]", value)
78:         normalized.append((key, value))
79:     return tuple(normalized)
80: 
81: 
82: def _coerce_token_streams(streams: Sequence[str]) -> Tuple[str, ...]:
83:     items = tuple(streams)
84:     if not items:
85:         raise ValueError("token_streams must not be empty.")
86:     for idx, stream in enumerate(items):
87:         _require_non_empty_str(f"token_streams[{idx}]", stream)
88:         if stream not in STRUCTURAL_STREAM_NAMES:
89:             raise ValueError(f"Unsupported token stream: {stream!r}")
90:     if len(items) != len(set(items)):
91:         raise ValueError("token_streams must not contain duplicates.")
92:     return items
93: 
94: 
95: @dataclass(frozen=True)
96: class StructuralEventTokens:
97:     """Factorized token ids for one BeatState event."""
98: 
99:     meter_id: int
100:     beat_position: int
101:     boundary_level: int
102:     key_id: int
103:     chord_id: int
104:     role_id: int
105:     head_id: int
106:     groove_id: int
107: 
108:     def __post_init__(self) -> None:
109:         for name in (
110:             "meter_id",
111:             "beat_position",
112:             "boundary_level",
113:             "key_id",
114:             "chord_id",
115:             "role_id",
116:             "head_id",
117:             "groove_id",
118:         ):
119:             _require_int(name, getattr(self, name), minimum=0)
120: 
121:     @classmethod
122:     def from_state(cls, state: BeatState) -> "StructuralEventTokens":
123:         return cls(
124:             meter_id=state.meter_id,
125:             beat_position=state.beat_in_bar,
126:             boundary_level=state.boundary_lvl,
127:             key_id=state.key_id,
128:             chord_id=state.chord_id,
129:             role_id=state.role_id,
130:             head_id=state.head_id,
131:             groove_id=state.groove_id,
132:         )
133: 
134:     def as_tuple(self) -> Tuple[int, ...]:
135:         return (
136:             self.meter_id,
137:             self.beat_position,
138:             self.boundary_level,
139:             self.key_id,
140:             self.chord_id,
141:             self.role_id,
142:             self.head_id,
143:             self.groove_id,
144:         )
145: 
146:     def to_dict(self) -> dict[str, int]:
147:         return {
148:             "meter_id": self.meter_id,
149:             "beat_position": self.beat_position,
150:             "boundary_level": self.boundary_level,
151:             "key_id": self.key_id,
152:             "chord_id": self.chord_id,
153:             "role_id": self.role_id,
154:             "head_id": self.head_id,
155:             "groove_id": self.groove_id,
156:         }
157: 
158: 
159: @dataclass(frozen=True)
160: class StructuralTokenSequence:
161:     """Factorized token streams derived from BeatState sequences.
162: 
163:     EPIC 3 standardizes on explicit per-dimension streams instead of one whole-state token
164:     so an external neural prior can consume stable vocabularies without combinatorial
165:     whole-state explosion.
166:     """
167: 
168:     meter_ids: Tuple[int, ...] = ()
169:     beat_positions: Tuple[int, ...] = ()
170:     boundary_levels: Tuple[int, ...] = ()
171:     key_ids: Tuple[int, ...] = ()
172:     chord_ids: Tuple[int, ...] = ()
173:     role_ids: Tuple[int, ...] = ()
174:     head_ids: Tuple[int, ...] = ()
175:     groove_ids: Tuple[int, ...] = ()
176: 
177:     def __post_init__(self) -> None:
178:         fields = (
179:             "meter_ids",
180:             "beat_positions",
181:             "boundary_levels",
182:             "key_ids",
183:             "chord_ids",
184:             "role_ids",
185:             "head_ids",
186:             "groove_ids",
187:         )
188:         lengths = set()
189:         for name in fields:
190:             values = tuple(getattr(self, name))
191:             for idx, value in enumerate(values):
192:                 _require_int(f"{name}[{idx}]", value, minimum=0)
193:             object.__setattr__(self, name, values)
194:             lengths.add(len(values))
195: 
196:         if len(lengths) > 1:
197:             raise ValueError("All token streams must have the same length.")
198: 
199:     @classmethod
200:     def from_states(cls, states: Sequence[BeatState]) -> "StructuralTokenSequence":
201:         items = _coerce_state_tuple("states", states)
202:         return cls(
203:             meter_ids=tuple(state.meter_id for state in items),
204:             beat_positions=tuple(state.beat_in_bar for state in items),
205:             boundary_levels=tuple(state.boundary_lvl for state in items),
206:             key_ids=tuple(state.key_id for state in items),
207:             chord_ids=tuple(state.chord_id for state in items),
208:             role_ids=tuple(state.role_id for state in items),
209:             head_ids=tuple(state.head_id for state in items),
210:             groove_ids=tuple(state.groove_id for state in items),
211:         )
212: 
213:     def __len__(self) -> int:
214:         return len(self.meter_ids)
215: 
216:     def event_at(self, index: int) -> StructuralEventTokens:
217:         _require_int("index", index, minimum=0)
218:         if index >= len(self):
219:             raise IndexError("index out of range for token sequence.")
220:         return StructuralEventTokens(
221:             meter_id=self.meter_ids[index],
222:             beat_position=self.beat_positions[index],
223:             boundary_level=self.boundary_levels[index],
224:             key_id=self.key_ids[index],
225:             chord_id=self.chord_ids[index],
226:             role_id=self.role_ids[index],
227:             head_id=self.head_ids[index],
228:             groove_id=self.groove_ids[index],
229:         )
230: 
231:     def to_dict(self) -> dict[str, list[int]]:
232:         return {
233:             "meter_ids": list(self.meter_ids),
234:             "beat_positions": list(self.beat_positions),
235:             "boundary_levels": list(self.boundary_levels),
236:             "key_ids": list(self.key_ids),
237:             "chord_ids": list(self.chord_ids),
238:             "role_ids": list(self.role_ids),
239:             "head_ids": list(self.head_ids),
240:             "groove_ids": list(self.groove_ids),
241:         }
242: 
243: 
244: @dataclass(frozen=True)
245: class PriorContext:
246:     """Optional transition-scoring context for external priors."""
247: 
248:     history: Tuple[BeatState, ...] = ()
249:     future_hints: Tuple[BeatState, ...] = ()
250:     section_name: Optional[str] = None
251:     metadata: MetadataPairs = ()
252:     history_tokens: Optional[StructuralTokenSequence] = None
253:     future_hint_tokens: Optional[StructuralTokenSequence] = None
254: 
255:     def __post_init__(self) -> None:
256:         history = _coerce_state_tuple("history", self.history)
257:         future_hints = _coerce_state_tuple("future_hints", self.future_hints)
258:         object.__setattr__(self, "history", history)
259:         object.__setattr__(self, "future_hints", future_hints)
260: 
261:         if self.section_name is not None:
262:             _require_non_empty_str("section_name", self.section_name)
263: 
264:         metadata = _coerce_metadata("metadata", self.metadata)
265:         object.__setattr__(self, "metadata", metadata)
266: 
267:         history_tokens = (
268:             StructuralTokenSequence.from_states(history)
269:             if self.history_tokens is None
270:             else self.history_tokens
271:         )
272:         future_hint_tokens = (
273:             StructuralTokenSequence.from_states(future_hints)
274:             if self.future_hint_tokens is None
275:             else self.future_hint_tokens
276:         )
277: 
278:         if not isinstance(history_tokens, StructuralTokenSequence):
279:             raise TypeError("history_tokens must be a StructuralTokenSequence.")
280:         if not isinstance(future_hint_tokens, StructuralTokenSequence):
281:             raise TypeError("future_hint_tokens must be a StructuralTokenSequence.")
282:         if len(history_tokens) != len(history):
283:             raise ValueError("history_tokens length must match history length.")
284:         if len(future_hint_tokens) != len(future_hints):
285:             raise ValueError("future_hint_tokens length must match future_hints length.")
286: 
287:         object.__setattr__(self, "history_tokens", history_tokens)
288:         object.__setattr__(self, "future_hint_tokens", future_hint_tokens)
289: 
290:     def to_dict(self) -> dict[str, object]:
291:         return {
292:             "history_length": len(self.history),
293:             "future_hint_length": len(self.future_hints),
294:             "section_name": self.section_name,
295:             "metadata": list(self.metadata),
296:             "history_tokens": self.history_tokens.to_dict(),
297:             "future_hint_tokens": self.future_hint_tokens.to_dict(),
298:         }
299: 
300: 
301: @dataclass(frozen=True)
302: class PriorQuery:
303:     """One transition query against a data prior."""
304: 
305:     prev_state: BeatState
306:     next_state: BeatState
307:     time_index: int
308:     context: Optional[PriorContext] = None
309: 
310:     def __post_init__(self) -> None:
311:         if not isinstance(self.prev_state, BeatState):
312:             raise TypeError("prev_state must be a BeatState.")
313:         if not isinstance(self.next_state, BeatState):
314:             raise TypeError("next_state must be a BeatState.")
315:         _require_int("time_index", self.time_index, minimum=0)
316:         if self.context is not None and not isinstance(self.context, PriorContext):
317:             raise TypeError("context must be a PriorContext or None.")
318: 
319:     def tokenize(
320:         self,
321:         factorization_mode: PriorFactorization = PriorFactorization.FACTORIZED,
322:     ) -> "TokenizedPriorQuery":
323:         return TokenizedPriorQuery.from_query(self, factorization_mode=factorization_mode)
324: 
325: 
326: @dataclass(frozen=True)
327: class TokenizedPriorQuery:
328:     """Stable model-facing payload for a neural prior wrapper."""
329: 
330:     prev_event: StructuralEventTokens
331:     next_event: StructuralEventTokens
332:     time_index: int
333:     history_tokens: StructuralTokenSequence = field(default_factory=StructuralTokenSequence)
334:     future_hint_tokens: StructuralTokenSequence = field(default_factory=StructuralTokenSequence)
335:     section_name: Optional[str] = None
336:     metadata: MetadataPairs = ()
337:     factorization_mode: PriorFactorization = PriorFactorization.FACTORIZED
338: 
339:     def __post_init__(self) -> None:
340:         if not isinstance(self.prev_event, StructuralEventTokens):
341:             raise TypeError("prev_event must be a StructuralEventTokens.")
342:         if not isinstance(self.next_event, StructuralEventTokens):
343:             raise TypeError("next_event must be a StructuralEventTokens.")
344:         _require_int("time_index", self.time_index, minimum=0)
345:         if not isinstance(self.history_tokens, StructuralTokenSequence):
346:             raise TypeError("history_tokens must be a StructuralTokenSequence.")
347:         if not isinstance(self.future_hint_tokens, StructuralTokenSequence):
348:             raise TypeError("future_hint_tokens must be a StructuralTokenSequence.")
349:         if self.section_name is not None:
350:             _require_non_empty_str("section_name", self.section_name)
351:         metadata = _coerce_metadata("metadata", self.metadata)
352:         object.__setattr__(self, "metadata", metadata)
353:         if not isinstance(self.factorization_mode, PriorFactorization):
354:             raise TypeError("factorization_mode must be a PriorFactorization value.")
355: 
356:     @classmethod
357:     def from_query(
358:         cls,
359:         query: PriorQuery,
360:         factorization_mode: PriorFactorization = PriorFactorization.FACTORIZED,
361:     ) -> "TokenizedPriorQuery":
362:         if not isinstance(factorization_mode, PriorFactorization):
363:             raise TypeError("factorization_mode must be a PriorFactorization value.")
364: 
365:         context = query.context or PriorContext()
366:         return cls(
367:             prev_event=StructuralEventTokens.from_state(query.prev_state),
368:             next_event=StructuralEventTokens.from_state(query.next_state),
369:             time_index=query.time_index,
370:             history_tokens=context.history_tokens,
371:             future_hint_tokens=context.future_hint_tokens,
372:             section_name=context.section_name,
373:             metadata=context.metadata,
374:             factorization_mode=factorization_mode,
375:         )
376: 
377:     def to_dict(self) -> dict[str, object]:
378:         return {
379:             "factorization_mode": self.factorization_mode.value,
380:             "prev_event": self.prev_event.to_dict(),
381:             "next_event": self.next_event.to_dict(),
382:             "time_index": self.time_index,
383:             "history_tokens": self.history_tokens.to_dict(),
384:             "future_hint_tokens": self.future_hint_tokens.to_dict(),
385:             "section_name": self.section_name,
386:             "metadata": list(self.metadata),
387:         }
388: 
389: 
390: @runtime_checkable
391: class Prior(Protocol):
392:     """General transition-prior contract consumed by future graph code."""
393: 
394:     def logp_next(
395:         self,
396:         prev_state: BeatState,
397:         next_state: BeatState,
398:         t: int,
399:         context: Optional[PriorContext] = None,
400:     ) -> float:
401:         ...
402: 
403: 
404: @runtime_checkable
405: class BatchedPrior(Prior, Protocol):
406:     """Optional batch-scoring contract for priors."""
407: 
408:     def logp_next_batch(self, queries: Sequence[PriorQuery]) -> Tuple[float, ...]:
409:         ...
410: 
411: 
412: @runtime_checkable
413: class NeuralPriorModel(Protocol):
414:     """External neural-model contract used by the wrapper."""
415: 
416:     def score_transition(self, query: TokenizedPriorQuery) -> float:
417:         ...
418: 
419: 
420: @runtime_checkable
421: class BatchedNeuralPriorModel(NeuralPriorModel, Protocol):
422:     """Optional batched extension for external neural models."""
423: 
424:     def score_transition_batch(
425:         self,
426:         queries: Sequence[TokenizedPriorQuery],
427:     ) -> Tuple[float, ...]:
428:         ...
429: 
430: 
431: @dataclass(frozen=True)
432: class NeuralPriorManifest:
433:     """Serializable artifact manifest for an external neural prior bundle."""
434: 
435:     manifest_version: int = 1
436:     model_family: str = "external_neural_prior"
437:     model_version: str = "placeholder-v1"
438:     factorization_mode: PriorFactorization = PriorFactorization.FACTORIZED
439:     token_streams: Tuple[str, ...] = STRUCTURAL_STREAM_NAMES
440:     checkpoint_path: Optional[str] = None
441:     tokenizer_path: Optional[str] = None
442:     supports_batch_scoring: bool = True
443:     expected_edo: Optional[int] = None
444:     metadata: MetadataPairs = ()
445: 
446:     def __post_init__(self) -> None:
447:         _require_int("manifest_version", self.manifest_version, minimum=1)
448:         _require_non_empty_str("model_family", self.model_family)
449:         _require_non_empty_str("model_version", self.model_version)
450:         if not isinstance(self.factorization_mode, PriorFactorization):
451:             raise TypeError("factorization_mode must be a PriorFactorization value.")
452:         object.__setattr__(self, "token_streams", _coerce_token_streams(self.token_streams))
453:         _require_optional_path_str("checkpoint_path", self.checkpoint_path)
454:         _require_optional_path_str("tokenizer_path", self.tokenizer_path)
455:         if not isinstance(self.supports_batch_scoring, bool):
456:             raise TypeError("supports_batch_scoring must be a bool.")
457:         if self.expected_edo is not None:
458:             _require_int("expected_edo", self.expected_edo, minimum=1)
459:         object.__setattr__(self, "metadata", _coerce_metadata("metadata", self.metadata))
460: 
461:     def to_dict(self) -> dict[str, object]:
462:         return {
463:             "manifest_version": self.manifest_version,
464:             "model_family": self.model_family,
465:             "model_version": self.model_version,
466:             "factorization_mode": self.factorization_mode.value,
467:             "token_streams": list(self.token_streams),
468:             "checkpoint_path": self.checkpoint_path,
469:             "tokenizer_path": self.tokenizer_path,
470:             "supports_batch_scoring": self.supports_batch_scoring,
471:             "expected_edo": self.expected_edo,
472:             "metadata": [list(item) for item in self.metadata],
473:         }
474: 
475:     @classmethod
476:     def from_dict(cls, data: dict[str, object]) -> "NeuralPriorManifest":
477:         return cls(
478:             manifest_version=int(data.get("manifest_version", 1)),
479:             model_family=str(data.get("model_family", "external_neural_prior")),
480:             model_version=str(data.get("model_version", "placeholder-v1")),
481:             factorization_mode=PriorFactorization(
482:                 data.get("factorization_mode", PriorFactorization.FACTORIZED.value)
483:             ),
484:             token_streams=tuple(data.get("token_streams", STRUCTURAL_STREAM_NAMES)),
485:             checkpoint_path=data.get("checkpoint_path"),  # type: ignore[arg-type]
486:             tokenizer_path=data.get("tokenizer_path"),  # type: ignore[arg-type]
487:             supports_batch_scoring=bool(data.get("supports_batch_scoring", True)),
488:             expected_edo=data.get("expected_edo"),  # type: ignore[arg-type]
489:             metadata=tuple(tuple(item) for item in data.get("metadata", ())),  # type: ignore[arg-type]
490:         )
491: 
492: 
493: def build_neural_prior_manifest(config: NeuralPriorConfig) -> NeuralPriorManifest:
494:     """Build a manifest shell from runtime prior configuration."""
495:     if not isinstance(config, NeuralPriorConfig):
496:         raise TypeError("config must be a NeuralPriorConfig.")
497:     return NeuralPriorManifest(
498:         model_family=config.model_family,
499:         model_version=config.model_version,
500:         factorization_mode=config.factorization_mode,
501:         checkpoint_path=config.checkpoint_path,
502:         tokenizer_path=config.tokenizer_path,
503:         supports_batch_scoring=config.supports_batch_scoring,
504:     )
505: 
506: 
507: def save_neural_prior_manifest(manifest: NeuralPriorManifest, path: str) -> None:
508:     """Persist a neural-prior manifest as JSON."""
509:     if not isinstance(manifest, NeuralPriorManifest):
510:         raise TypeError("manifest must be a NeuralPriorManifest.")
511:     _require_non_empty_str("path", path)
512: 
513:     manifest_path = Path(path)
514:     manifest_path.parent.mkdir(parents=True, exist_ok=True)
515:     manifest_path.write_text(
516:         json.dumps(manifest.to_dict(), indent=2, sort_keys=True),
517:         encoding="utf-8",
518:     )
519: 
520: 
521: def load_neural_prior_manifest(path: str) -> NeuralPriorManifest:
522:     """Load a neural-prior manifest from JSON."""
523:     _require_non_empty_str("path", path)
524:     data = json.loads(Path(path).read_text(encoding="utf-8"))
525:     if not isinstance(data, dict):
526:         raise ValueError("Manifest JSON must decode to an object.")
527:     return NeuralPriorManifest.from_dict(data)
528: 
529: 
530: @dataclass(frozen=True)
531: class NullPrior:
532:     """Algorithmic-only prior that contributes a constant neutral log-probability."""
533: 
534:     neutral_logp: float = 0.0
535: 
536:     def __post_init__(self) -> None:
537:         _require_real("neutral_logp", self.neutral_logp)
538: 
539:     def logp_next(
540:         self,
541:         prev_state: BeatState,
542:         next_state: BeatState,
543:         t: int,
544:         context: Optional[PriorContext] = None,
545:     ) -> float:
546:         del prev_state, next_state, t, context
547:         return float(self.neutral_logp)
548: 
549:     def logp_next_batch(self, queries: Sequence[PriorQuery]) -> Tuple[float, ...]:
550:         return tuple(self.neutral_logp for _ in tuple(queries))
551: 
552: 
553: @dataclass(frozen=True)
554: class NeuralPrior:
555:     """Wrapper around an external neural prior or a deterministic placeholder."""
556: 
557:     config: NeuralPriorConfig = field(default_factory=NeuralPriorConfig)
558:     manifest: Optional[NeuralPriorManifest] = None
559:     model: Optional[NeuralPriorModel] = field(default=None, repr=False, compare=False)
560: 
561:     def __post_init__(self) -> None:
562:         if not isinstance(self.config, NeuralPriorConfig):
563:             raise TypeError("config must be a NeuralPriorConfig.")
564: 
565:         manifest = build_neural_prior_manifest(self.config) if self.manifest is None else self.manifest
566:         if not isinstance(manifest, NeuralPriorManifest):
567:             raise TypeError("manifest must be a NeuralPriorManifest.")
568:         if manifest.factorization_mode is not self.config.factorization_mode:
569:             raise ValueError("config and manifest factorization_mode must match.")
570:         object.__setattr__(self, "manifest", manifest)
571: 
572:         if self.model is not None and not isinstance(self.model, NeuralPriorModel):
573:             raise TypeError("model must satisfy the NeuralPriorModel protocol.")
574: 
575:     def _score_placeholder(self, query: TokenizedPriorQuery) -> float:
576:         score = float(self.config.default_logp)
577:         if self.config.placeholder_mode is PlaceholderPriorMode.NEUTRAL:
578:             return score
579: 
580:         active_streams = set(self.manifest.token_streams)
581:         prev_event = query.prev_event
582:         next_event = query.next_event
583: 
584:         if "meter" in active_streams:
585:             score += 0.04 if prev_event.meter_id == next_event.meter_id else -0.04
586:         if "beat_position" in active_streams:
587:             score += 0.002 * float(next_event.beat_position % 4)
588:         if "boundary" in active_streams:
589:             score += 0.015 * float(next_event.boundary_level)
590:         if "key" in active_streams:
591:             score += 0.06 if prev_event.key_id == next_event.key_id else -0.03
592:         if "chord" in active_streams:
593:             score += 0.08 if prev_event.chord_id == next_event.chord_id else -0.02
594:         if "role" in active_streams:
595:             score += 0.03 if prev_event.role_id == next_event.role_id else 0.01
596:         if "head" in active_streams:
597:             score += 0.02 if next_event.head_id != 0 else -0.01
598:         if "groove" in active_streams:
599:             score += 0.02 if prev_event.groove_id == next_event.groove_id else -0.01
600: 
601:         if len(query.history_tokens) > 0:
602:             history_tail = query.history_tokens.event_at(len(query.history_tokens) - 1)
603:             if "chord" in active_streams and history_tail.chord_id == next_event.chord_id:
604:                 score += 0.015
605:             if "key" in active_streams and history_tail.key_id == next_event.key_id:
606:                 score += 0.01
607: 
608:         if query.section_name is not None:
609:             score += (sum(ord(char) for char in query.section_name) % 5) * 0.001
610: 
611:         if query.factorization_mode is PriorFactorization.MIXED:
612:             score += 0.005
613:         elif query.factorization_mode is PriorFactorization.WHOLE_STATE:
614:             score -= 0.005
615: 
616:         return float(score)
617: 
618:     def _score_tokenized_query(self, query: TokenizedPriorQuery) -> float:
619:         if self.model is not None:
620:             return float(self.model.score_transition(query))
621:         return self._score_placeholder(query)
622: 
623:     def logp_next(
624:         self,
625:         prev_state: BeatState,
626:         next_state: BeatState,
627:         t: int,
628:         context: Optional[PriorContext] = None,
629:     ) -> float:
630:         query = PriorQuery(prev_state=prev_state, next_state=next_state, time_index=t, context=context)
631:         return self._score_tokenized_query(query.tokenize(self.manifest.factorization_mode))
632: 
633:     def logp_next_batch(self, queries: Sequence[PriorQuery]) -> Tuple[float, ...]:
634:         query_items = tuple(queries)
635:         if any(not isinstance(query, PriorQuery) for query in query_items):
636:             raise TypeError("queries must contain only PriorQuery instances.")
637: 
638:         tokenized_queries = tuple(
639:             query.tokenize(self.manifest.factorization_mode) for query in query_items
640:         )
641:         if (
642:             self.model is not None
643:             and self.config.supports_batch_scoring
644:             and self.manifest.supports_batch_scoring
645:             and isinstance(self.model, BatchedNeuralPriorModel)
646:         ):
647:             scores = tuple(float(score) for score in self.model.score_transition_batch(tokenized_queries))
648:             if len(scores) != len(tokenized_queries):
649:                 raise ValueError("score_transition_batch must return one score per query.")
650:             return scores
651:         return tuple(self._score_tokenized_query(query) for query in tokenized_queries)
652: 
653: 
654: def prior_logps(prior: Prior, queries: Sequence[PriorQuery]) -> Tuple[float, ...]:
655:     """Score a batch of prior queries with or without a native batch API."""
656:     query_items = tuple(queries)
657:     if isinstance(prior, BatchedPrior):
658:         return tuple(float(score) for score in prior.logp_next_batch(query_items))
659:     return tuple(
660:         float(prior.logp_next(query.prev_state, query.next_state, query.time_index, query.context))
661:         for query in query_items
662:     )
663: 
664: 
665: def calculate_transition_log_weight(
666:     prev_state: BeatState,
667:     next_state: BeatState,
668:     t: int,
669:     *,
670:     prior: Prior,
671:     context: Optional[PriorContext] = None,
672:     window: Optional[TransitionWindow] = None,
673:     weights: Optional[PriorWeights] = None,
674:     meters=None,
675:     vocabularies=None,
676:     edo: Optional[int] = None,
677: ) -> float:
678:     """Combine prior data likelihood and GTTM energy into one graph-ready edge weight."""
679:     resolved_weights = PriorWeights() if weights is None else weights
680:     data_logp = float(prior.logp_next(prev_state, next_state, t, context))
681:     gttm_energy = calculate_gttm_energy(
682:         prev_state,
683:         next_state,
684:         t,
685:         window=window,
686:         meters=meters,
687:         vocabularies=vocabularies,
688:         edo=edo,
689:         weights=resolved_weights,
690:     )
691:     return (resolved_weights.lambda_data * data_logp) - (resolved_weights.lambda_gttm * gttm_energy)
692: 
693: 
694: def calculate_transition_log_weights(
695:     queries: Sequence[PriorQuery],
696:     *,
697:     prior: Prior,
698:     windows: Optional[Sequence[Optional[TransitionWindow]]] = None,
699:     weights: Optional[PriorWeights] = None,
700:     meters=None,
701:     vocabularies=None,
702:     edo: Optional[int] = None,
703: ) -> Tuple[float, ...]:
704:     """Batch version of transition log-weight scoring."""
705:     query_items = tuple(queries)
706:     resolved_weights = PriorWeights() if weights is None else weights
707:     data_scores = prior_logps(prior, query_items)
708: 
709:     if windows is None:
710:         window_items = (None,) * len(query_items)
711:     else:
712:         window_items = tuple(windows)
713:         if len(window_items) != len(query_items):
714:             raise ValueError("windows must align 1:1 with queries.")
715: 
716:     results = []
717:     for idx, query in enumerate(query_items):
718:         gttm_energy = calculate_gttm_energy(
719:             query.prev_state,
720:             query.next_state,
721:             query.time_index,
722:             window=window_items[idx],
723:             meters=meters,
724:             vocabularies=vocabularies,
725:             edo=edo,
726:             weights=resolved_weights,
727:         )
728:         results.append(
729:             (resolved_weights.lambda_data * data_scores[idx])
730:             - (resolved_weights.lambda_gttm * gttm_energy)
731:         )
732:     return tuple(float(value) for value in results)
733: 
734: 
735: calculate_log_weight = calculate_transition_log_weight

(End of file - total 735 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/rhythm_features.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/scoring/rhythm_features.py</path>
<type>file</type>
<content>
1: from __future__ import annotations
2: 
3: from typing import Mapping, Optional, Sequence
4: 
5: from aimusic.core.core_types import BeatState
6: from aimusic.scoring.gttm_features import (  # noqa: F401
7:     DEFAULT_METERS,
8:     MeterSpec,
9:     W_BOUNDARY_ON_STRONG,  # noqa: F401
10:     W_BOUNDARY_ON_WEAK_PENALTY,  # noqa: F401
11:     W_GROOVE_CONTINUITY,
12:     W_ILLEGAL_BEAT_PENALTY,  # noqa: F401
13:     W_METER_STABILITY,
14:     W_STRONG_BEAT_BIAS,  # noqa: F401
15:     beat_position_penalty,
16:     beats_per_bar,  # noqa: F401
17:     boundary_alignment_score,
18:     groove_continuity_feature,
19:     grouping_window_score,
20:     is_strong_beat,  # noqa: F401
21:     meter_stability_feature,
22:     strong_beat_alignment,
23: )
24: from aimusic.core.vocab import DEFAULT_VOCABULARIES
25: 
26: 
27: def _legacy_groove_continuity(a: BeatState, b: BeatState) -> float:
28:     grooves = DEFAULT_VOCABULARIES.grooves
29:     if grooves.has_id(a.groove_id) and grooves.has_id(b.groove_id):
30:         return groove_continuity_feature(
31:             a,
32:             b,
33:             0,
34:             vocabularies=DEFAULT_VOCABULARIES,
35:         )
36:     return 1.0 if a.groove_id == b.groove_id else -0.5
37: 
38: 
39: def illegal_beat_penalty(
40:     st: BeatState,
41:     meters: Optional[Mapping[int, MeterSpec]] = None,
42: ) -> float:
43:     """Compatibility wrapper around the canonical BeatState meter check."""
44:     return beat_position_penalty(st, meters)
45: 
46: 
47: def strong_beat_bias(
48:     st: BeatState,
49:     meters: Optional[Mapping[int, MeterSpec]] = None,
50: ) -> float:
51:     """Compatibility wrapper around the canonical strong-beat bias helper."""
52:     return strong_beat_alignment(st, meters)
53: 
54: 
55: def boundary_score(
56:     st: BeatState,
57:     meters: Optional[Mapping[int, MeterSpec]] = None,
58: ) -> float:
59:     """Compatibility wrapper around the canonical boundary-placement helper."""
60:     return boundary_alignment_score(st, meters)
61: 
62: 
63: def transition_score(
64:     a: BeatState,
65:     b: BeatState,
66:     meters: Optional[Mapping[int, MeterSpec]] = None,
67: ) -> float:
68:     """Legacy rhythm score composed from the canonical EPIC 2 feature helpers."""
69:     return float(
70:         (W_METER_STABILITY * meter_stability_feature(a, b, 0))
71:         + (W_GROOVE_CONTINUITY * _legacy_groove_continuity(a, b))
72:         + boundary_score(b, meters)
73:         + strong_beat_bias(b, meters)
74:         + illegal_beat_penalty(b, meters)
75:         + (0.25 * illegal_beat_penalty(a, meters))
76:     )
77: 
78: 
79: def local_window_score(
80:     prev: Optional[BeatState],
81:     curr: BeatState,
82:     next_: Optional[BeatState],
83:     meters: Optional[Mapping[int, MeterSpec]] = None,
84: ) -> float:
85:     """Legacy local grouping score backed by the canonical grouping helper."""
86:     return grouping_window_score(prev, curr, next_, meters)
87: 
88: 
89: def sequence_score(
90:     seq: Sequence[BeatState],
91:     meters: Optional[Mapping[int, MeterSpec]] = None,
92: ) -> float:
93:     if len(seq) < 2:
94:         return 0.0
95: 
96:     total = sum(transition_score(seq[i], seq[i + 1], meters) for i in range(len(seq) - 1))
97:     total += sum(
98:         local_window_score(seq[i - 1], seq[i], seq[i + 1], meters)
99:         for i in range(1, len(seq) - 1)
100:     )
101:     return float(total)

(End of file - total 101 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 5.4s)

_Thinking:_

Let me continue reading the planning modules and the remaining files.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/candidates.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/candidates.py</path>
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
81: 
82: 
83: def _allowed_meter_ids(style_config: StyleConfig, vocabularies: Vocabularies) -> Tuple[int, ...]:
84:     allowed = []
85:     for signature in style_config.allowed_meters:
86:         if signature in vocabularies.meters.label_map:
87:             allowed.append(vocabularies.meters.token_for_label(signature).id)
88:     if not allowed:
89:         allowed.append(vocabularies.meters.token_for_id(0).id)
90:     return tuple(dict.fromkeys(allowed))
91: 
92: 
93: def _next_beat_index(
94:     prev_state: BeatState,
95:     next_meter_id: int,
96:     vocabularies: Vocabularies,
97: ) -> int:
98:     if prev_state.meter_id == next_meter_id:
99:         beats = beats_per_bar(next_meter_id, vocabularies.meters.id_map)
100:         return (prev_state.beat_in_bar + 1) % beats
101:     return 0
102: 
103: 
104: def _head_id(label: str, vocabularies: Vocabularies) -> int:
105:     return vocabularies.heads.token_for_label(label).id
106: 
107: 
108: def _role_id(label: str, vocabularies: Vocabularies) -> int:
109:     return vocabularies.roles.token_for_label(label).id
110: 
111: 
112: def _qualities_for_role(role_label: str) -> Tuple[str, ...]:
113:     if role_label == "cad":
114:         return ("maj", "min")
115:     if role_label == "prep":
116:         return ("7", "min", "dim")
117:     if role_label == "change":
118:         return ("maj", "min", "7", "dim")
119:     return ("maj", "min", "7")
120: 
121: 
122: def _chord_ids_for_root(
123:     root_pc: int,
124:     qualities: Sequence[str],
125:     vocabularies: Vocabularies,
126: ) -> Tuple[int, ...]:
127:     ids = []
128:     for chord in vocabularies.chords:
129:         if chord.root_pc == root_pc and chord.quality in qualities:
130:             ids.append(chord.id)
131:     return tuple(ids)
132: 
133: 
134: def _top_k_prior_chord_ids(
135:     prev_state: BeatState,
136:     next_meter_id: int,
137:     next_beat_in_bar: int,
138:     next_boundary_lvl: int,
139:     key_id: int,
140:     role_id: int,
141:     groove_id: int,
142:     *,
143:     prior: Prior,
144:     context: Optional[PriorContext],
145:     vocabularies: Vocabularies,
146:     top_k: int = 3,
147: ) -> Tuple[int, ...]:
148:     if isinstance(prior, NullPrior):
149:         return ()
150: 
151:     anchor_head_id = _head_id("root", vocabularies)
152:     queries = tuple(
153:         PriorQuery(
154:             prev_state=prev_state,
155:             next_state=BeatState(
156:                 meter_id=next_meter_id,
157:                 beat_in_bar=next_beat_in_bar,
158:                 boundary_lvl=next_boundary_lvl,
159:                 key_id=key_id,
160:                 chord_id=chord.id,
161:                 role_id=role_id,
162:                 head_id=anchor_head_id,
163:                 groove_id=groove_id,
164:             ),
165:             time_index=0,
166:             context=context,
167:         )
168:         for chord in vocabularies.chords
169:     )
170:     scored = sorted(
171:         zip(prior_logps(prior, queries), queries),
172:         key=lambda item: (-item[0], item[1].next_state.chord_id),
173:     )
174:     return tuple(
175:         item[1].next_state.chord_id
176:         for item in scored[:top_k]
177:     )
178: 
179: 
180: @dataclass(frozen=True)
181: class CandidateRejection:
182:     """Traceable explanation for why a proposed BeatState was filtered out."""
183:     time_index: int
184:     source_state: BeatState
185:     candidate_state: BeatState
186:     reason: str
187: 
188: 
189: @dataclass(frozen=True)
190: class CandidateGenerationResult:
191:     """Deterministic candidate-generation output plus rejection diagnostics."""
192:     time_index: int
193:     source_state: BeatState
194:     states: Tuple[BeatState, ...]
195:     rejections: Tuple[CandidateRejection, ...] = ()
196: 
197:     @property
198:     def proposed_count(self) -> int:
199:         return len(self.states) + len(self.rejections)
200: 
201: 
202: def apply_meter_constraints(
203:     prev_state: BeatState,
204:     next_candidate: BeatState,
205:     style_config: StyleConfig,
206:     vocabularies: Vocabularies,
207: ) -> tuple[bool, Optional[str]]:
208:     allowed_meter_ids = set(_allowed_meter_ids(style_config, vocabularies))
209: 
210:     if next_candidate.meter_id not in allowed_meter_ids:
211:         return False, "meter_not_allowed"
212: 
213:     if prev_state.meter_id != next_candidate.meter_id:
214:         if prev_state.boundary_lvl < 2:
215:             return False, "meter_change_requires_phrase_boundary"
216:         if prev_state.beat_in_bar != 0:
217:             return False, "meter_change_requires_downbeat_source"
218:         if next_candidate.beat_in_bar != 0:
219:             return False, "meter_change_requires_downbeat_target"
220: 
221:     return True, None
222: 
223: 
224: def apply_position_constraints(
225:     prev_state: BeatState,
226:     next_candidate: BeatState,
227:     style_config: Optional[StyleConfig] = None,
228:     vocabularies: Optional[Vocabularies] = None,
229: ) -> tuple[bool, Optional[str]]:
230:     resolved_style = _resolved_style(style_config)
231:     resolved_vocabs = _resolved_vocabs(vocabularies)
232:     meter_ok, meter_reason = apply_meter_constraints(
233:         prev_state, next_candidate, resolved_style, resolved_vocabs
234:     )
235:     if not meter_ok:
236:         return False, meter_reason
237: 
238:     beats = beats_per_bar(next_candidate.meter_id, resolved_vocabs.meters.id_map)
239:     if next_candidate.beat_in_bar < 0 or next_candidate.beat_in_bar >= beats:
240:         return False, "invalid_beat_index"
241: 
242:     expected_beat = _next_beat_index(
243:         prev_state,
244:         next_candidate.meter_id,
245:         resolved_vocabs,
246:     )
247:     if next_candidate.beat_in_bar != expected_beat:
248:         return False, "non_contiguous_beat_progression"
249: 
250:     strong = is_strong_beat(next_candidate.beat_in_bar, beats)
251:     if next_candidate.boundary_lvl > 0 and not strong:
252:         return False, "boundary_requires_strong_beat"
253:     if next_candidate.boundary_lvl >= 2 and next_candidate.beat_in_bar != 0:
254:         return False, "phrase_boundary_requires_downbeat"
255:     if next_candidate.boundary_lvl >= 3 and next_candidate.beat_in_bar != 0:
256:         return False, "section_boundary_requires_downbeat"
257: 
258:     return True, None
259: 
260: 
261: def apply_role_constraints(
262:     prev_state: BeatState,
263:     next_candidate: BeatState,
264:     vocabularies: Vocabularies,
265: ) -> tuple[bool, Optional[str]]:
266:     prev_role = _role_label(prev_state, vocabularies)
267:     next_role = _role_label(next_candidate, vocabularies)
268: 
269:     if next_role not in LEGAL_ROLE_SUCCESSORS[prev_role]:
270:         return False, "illegal_role_progression"
271: 
272:     beats = beats_per_bar(next_candidate.meter_id, vocabularies.meters.id_map)
273:     strong = is_strong_beat(next_candidate.beat_in_bar, beats)
274:     if next_role == "cad":
275:         if next_candidate.boundary_lvl <= 0:
276:             return False, "cadence_requires_boundary"
277:         if not strong:
278:             return False, "cadence_requires_strong_beat"
279: 
280:     if next_role == "hold" and next_candidate.boundary_lvl >= 2:
281:         return False, "hold_cannot_define_phrase_boundary"
282: 
283:     if next_role == "change":
284:         changed_harmony = (
285:             next_candidate.chord_id != prev_state.chord_id
286:             or next_candidate.key_id != prev_state.key_id
287:         )
288:         if next_candidate.boundary_lvl <= 0 and not changed_harmony:
289:             return False, "change_requires_boundary_or_harmonic_motion"
290: 
291:     return True, None
292: 
293: 
294: def apply_boundary_and_groove_constraints(
295:     prev_state: BeatState,
296:     next_candidate: BeatState,
297:     vocabularies: Vocabularies,
298: ) -> tuple[bool, Optional[str]]:
299:     prev_groove = _groove_token_by_id(prev_state.groove_id, vocabularies)
300:     next_groove = _groove_token_by_id(next_candidate.groove_id, vocabularies)
301:     if prev_groove.family != next_groove.family and next_candidate.boundary_lvl <= 0:
302:         return False, "groove_family_change_requires_boundary"
303: 
304:     if next_candidate.key_id != prev_state.key_id:
305:         next_role = _role_label(next_candidate, vocabularies)
306:         if next_candidate.boundary_lvl < 2 and next_role not in {"change", "cad"}:
307:             return False, "key_change_requires_phrase_boundary_or_structural_role"
308: 
309:     head_label = _head_label(next_candidate, vocabularies)
310:     beats = beats_per_bar(next_candidate.meter_id, vocabularies.meters.id_map)
311:     strong = is_strong_beat(next_candidate.beat_in_bar, beats)
312:     if head_label in APPROACH_HEAD_LABELS and (strong or next_candidate.boundary_lvl > 0):
313:         return False, "approach_head_requires_weak_non_boundary_position"
314: 
315:     chord = _chord_token_by_id(next_candidate.chord_id, vocabularies)
316:     if head_label == "seventh" and chord.quality != "7":
317:         return False, "seventh_head_requires_dominant_quality"
318: 
319:     return True, None
320: 
321: 
322: def is_legal_transition(
323:     prev_state: BeatState,
324:     next_candidate: BeatState,
325:     style_config: StyleConfig,
326:     vocabularies: Vocabularies,
327: ) -> tuple[bool, Optional[str]]:
328:     checks = (
329:         apply_meter_constraints(prev_state, next_candidate, style_config, vocabularies),
330:         apply_position_constraints(prev_state, next_candidate, style_config, vocabularies),
331:         apply_role_constraints(prev_state, next_candidate, vocabularies),
332:         apply_boundary_and_groove_constraints(prev_state, next_candidate, vocabularies),
333:     )
334:     for ok, reason in checks:
335:         if not ok:
336:             return False, reason
337:     return True, None
338: 
339: 
340: def propose_meter_ids(
341:     prev_state: BeatState,
342:     style_config: StyleConfig,
343:     vocabularies: Vocabularies,
344: ) -> Tuple[int, ...]:
345:     proposals = [prev_state.meter_id]
346:     if prev_state.boundary_lvl >= 2 and prev_state.beat_in_bar == 0:
347:         proposals.extend(_allowed_meter_ids(style_config, vocabularies))
348:     return tuple(dict.fromkeys(proposals))
349: 
350: 
351: def propose_boundary_levels(
352:     prev_state: BeatState,
353:     next_meter_id: int,
354:     next_beat_in_bar: int,
355:     vocabularies: Vocabularies,
356: ) -> Tuple[int, ...]:
357:     beats = beats_per_bar(next_meter_id, vocabularies.meters.id_map)
358:     proposals = [vocabularies.boundaries.token_for_label("none").id]
359:     if is_strong_beat(next_beat_in_bar, beats):
360:         proposals.append(vocabularies.boundaries.token_for_label("local").id)
361:     if next_beat_in_bar == 0:
362:         proposals.append(vocabularies.boundaries.token_for_label("phrase").id)
363:         proposals.append(vocabularies.boundaries.token_for_label("section").id)
364:     return tuple(dict.fromkeys(proposals))
365: 
366: 
367: def propose_role_ids(
368:     prev_state: BeatState,
369:     next_meter_id: int,
370:     next_beat_in_bar: int,
371:     next_boundary_lvl: int,
372:     vocabularies: Vocabularies,
373: ) -> Tuple[int, ...]:
374:     prev_role = _role_label(prev_state, vocabularies)
375:     allowed_labels = set(LEGAL_ROLE_SUCCESSORS[prev_role])
376:     beats = beats_per_bar(next_meter_id, vocabularies.meters.id_map)
377:     strong = is_strong_beat(next_beat_in_bar, beats)
378: 
379:     if not strong:
380:         allowed_labels.discard("cad")
381:     if next_boundary_lvl >= 2:
382:         allowed_labels.discard("hold")
383:     if next_boundary_lvl == 0:
384:         allowed_labels.discard("cad")
385: 
386:     return tuple(
387:         vocabularies.roles.token_for_label(label).id
388:         for label in sorted(allowed_labels)
389:     )
390: 
391: 
392: def propose_key_ids(
393:     prev_state: BeatState,
394:     next_boundary_lvl: int,
395:     next_role_id: int,
396:     vocabularies: Vocabularies,
397: ) -> Tuple[int, ...]:
398:     edo = _edo_size(vocabularies)
399:     role_label = vocabularies.roles.token_for_id(next_role_id).label
400:     proposals = [prev_state.key_id]
401:     if next_boundary_lvl >= 2 or role_label in {"change", "cad"}:
402:         for root_pc in nearest_roots(_key_root(prev_state, vocabularies), edo, limit=2):
403:             if vocabularies.keys.has_id(root_pc):
404:                 proposals.append(root_pc)
405:     return tuple(dict.fromkeys(proposals))
406: 
407: 
408: def propose_chord_ids(
409:     prev_state: BeatState,
410:     key_id: int,
411:     next_meter_id: int,
412:     next_beat_in_bar: int,
413:     next_boundary_lvl: int,
414:     next_role_id: int,
415:     groove_id: int,
416:     prior: Prior,
417:     context: Optional[PriorContext],
418:     vocabularies: Vocabularies,
419:     top_k_prior: int = 3,
420: ) -> Tuple[int, ...]:
421:     edo = _edo_size(vocabularies)
422:     role_label = vocabularies.roles.token_for_id(next_role_id).label
423:     prev_chord = _chord_token_by_id(prev_state.chord_id, vocabularies)
424:     key_root = vocabularies.keys.token_for_id(key_id).root_pc
425:     dominant_root = (key_root + get_fifth_steps(edo)) % edo
426: 
427:     proposals = [prev_state.chord_id]
428:     proposals.extend(_chord_ids_for_root(prev_chord.root_pc, _qualities_for_role(role_label), vocabularies))
429:     for root_pc in nearest_roots(prev_chord.root_pc, edo, limit=2):
430:         proposals.extend(_chord_ids_for_root(root_pc, _qualities_for_role(role_label), vocabularies))
431: 
432:     if role_label == "cad":
433:         proposals.extend(_chord_ids_for_root(key_root, ("maj", "min"), vocabularies))
434:     else:
435:         proposals.extend(_chord_ids_for_root(key_root, ("maj", "min"), vocabularies))
436:         proposals.extend(_chord_ids_for_root(dominant_root, ("7",), vocabularies))
437: 
438:     proposals.extend(
439:         _top_k_prior_chord_ids(
440:             prev_state, next_meter_id, next_beat_in_bar, next_boundary_lvl, key_id,
441:             next_role_id, groove_id, prior=prior, context=context, vocabularies=vocabularies, top_k=top_k_prior
442:         )
443:     )
444:     return tuple(dict.fromkeys(proposals))
445: 
446: 
447: def propose_head_ids(
448:     chord_id: int,
449:     next_meter_id: int,
450:     next_beat_in_bar: int,
451:     next_boundary_lvl: int,
452:     next_role_id: int,
453:     vocabularies: Vocabularies,
454: ) -> Tuple[int, ...]:
455:     chord = _chord_token_by_id(chord_id, vocabularies)
456:     role_label = vocabularies.roles.token_for_id(next_role_id).label
457:     beats = beats_per_bar(next_meter_id, vocabularies.meters.id_map)
458:     strong = is_strong_beat(next_beat_in_bar, beats)
459: 
460:     anchor_labels = ["root", "third", "fifth"]
461:     if chord.quality == "7":
462:         anchor_labels.append("seventh")
463: 
464:     if role_label == "cad":
465:         labels = ["root", "third"]
466:     elif strong or next_boundary_lvl > 0:
467:         labels = anchor_labels
468:         if chord.quality == "7":
469:             labels.append("seventh")
470:     else:
471:         labels = ["root", "extension", "upper_approach", "lower_approach", "rest"]
472: 
473:     return tuple(vocabularies.heads.token_for_label(label).id for label in dict.fromkeys(labels))
474: 
475: 
476: def propose_groove_ids(
477:     prev_state: BeatState,
478:     next_boundary_lvl: int,
479:     next_role_id: int,
480:     vocabularies: Vocabularies,
481: ) -> Tuple[int, ...]:
482:     prev_groove = _groove_token_by_id(prev_state.groove_id, vocabularies)
483:     next_role = vocabularies.roles.token_for_id(next_role_id).label
484: 
485:     proposals = [prev_state.groove_id]
486:     for groove in vocabularies.grooves:
487:         if groove.family == prev_groove.family:
488:             proposals.append(groove.id)
489: 
490:     if next_boundary_lvl > 0 or next_role in {"change", "cad"}:
491:         seen_families = {prev_groove.family}
492:         for groove in vocabularies.grooves:
493:             if groove.family not in seen_families:
494:                 proposals.append(groove.id)
495:                 seen_families.add(groove.family)
496: 
497:     return tuple(dict.fromkeys(proposals))
498: 
499: def _candidate_generator(
500:     prev_state: BeatState,
501:     style: StyleConfig,
502:     vocabs: Vocabularies,
503:     prior: Prior,
504:     context: Optional[PriorContext],
505:     rng: np.random.Generator,
506: ) -> Iterator[BeatState]:
507:     """Yields candidate states iteratively to avoid combinatorial memory explosions."""
508:     
509:     def _shuffled(items: Sequence[int]) -> list[int]:
510:         items_list = list(items)
511:         rng.shuffle(items_list)
512:         return items_list
513: 
514:     for meter_id in _shuffled(propose_meter_ids(prev_state, style, vocabs)):
515:         beat_in_bar = _next_beat_index(prev_state, meter_id, vocabs)
516:         for bound_lvl in _shuffled(propose_boundary_levels(prev_state, meter_id, beat_in_bar, vocabs)):
517:             for role_id in _shuffled(propose_role_ids(prev_state, meter_id, beat_in_bar, bound_lvl, vocabs)):
518:                 for groove_id in _shuffled(propose_groove_ids(prev_state, bound_lvl, role_id, vocabs)):
519:                     for key_id in _shuffled(propose_key_ids(prev_state, bound_lvl, role_id, vocabs)):
520:                         for chord_id in _shuffled(propose_chord_ids(
521:                             prev_state, key_id, meter_id, beat_in_bar, bound_lvl, role_id, groove_id, prior, context, vocabs
522:                         )):
523:                             for head_id in _shuffled(propose_head_ids(chord_id, meter_id, beat_in_bar, bound_lvl, role_id, vocabs)):
524:                                 yield BeatState(
525:                                     meter_id=meter_id,
526:                                     beat_in_bar=beat_in_bar,
527:                                     boundary_lvl=bound_lvl,
528:                                     key_id=key_id,
529:                                     chord_id=chord_id,
530:                                     role_id=role_id,
531:                                     head_id=head_id,
532:                                     groove_id=groove_id,
533:                                 )
534: 
535: 
536: def get_valid_next_states(
537:     prev_state: BeatState,
538:     t: int,
539:     rng: np.random.Generator,
540:     d_max: int,
541:     style_config: Optional[StyleConfig] = None,
542:     vocabularies: Optional[Vocabularies] = None,
543:     prior: Optional[Prior] = None,
544:     context: Optional[PriorContext] = None,
545: ) -> CandidateGenerationResult:
546:     """Generate up to D_max legal BeatState successors for one source state."""
547:     
548:     # 1. Resolve objects exactly once per function call
549:     resolved_vocabs = _resolved_vocabs(vocabularies)
550:     resolved_style = _resolved_style(style_config)
551:     resolved_prior = _resolved_prior(prior)
552: 
553:     accepted: set[BeatState] = set()
554:     rejections: list[CandidateRejection] = []
555: 
556:     # 2. Utilize the generator to lazily produce candidates
557:     candidate_gen = _candidate_generator(
558:         prev_state, resolved_style, resolved_vocabs, resolved_prior, context, rng
559:     )
560: 
561:     # 3. Consume generator, breaking immediately upon reaching D_max capacity
562:     for candidate in candidate_gen:
563:         if len(accepted) >= d_max:
564:             break
565: 
566:         legal, reason = is_legal_transition(
567:             prev_state, candidate, resolved_style, resolved_vocabs
568:         )
569: 
570:         if legal:
571:             accepted.add(candidate)
572:         else:
573:             rejections.append(
574:                 CandidateRejection(
575:                     time_index=t,
576:                     source_state=prev_state,
577:                     candidate_state=candidate,
578:                     reason=reason or "illegal_transition",
579:                 )
580:             )
581: 
582:     return CandidateGenerationResult(
583:         time_index=t,
584:         source_state=prev_state,
585:         states=tuple(sorted(accepted, key=_state_sort_key)),
586:         rejections=tuple(rejections),
587:     )

(End of file - total 587 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/graph.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/graph.py</path>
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
17: from aimusic.scoring.priors import NullPrior, Prior, PriorContext, calculate_transition_log_weight
18: from aimusic.theory.tonal import basic_space_distance, tonal_distance
19: from aimusic.core.vocab import DEFAULT_VOCABULARIES, Vocabularies
20: import numpy as np
21: 
22: def _state_sort_key(state: BeatState) -> tuple[int, int, int, int, int, int, int, int]:
23:     return (
24:         state.meter_id,
25:         state.beat_in_bar,
26:         state.boundary_lvl,
27:         state.key_id,
28:         state.chord_id,
29:         state.role_id,
30:         state.head_id,
31:         state.groove_id,
32:     )
33: 
34: 
35: def _edge_sort_key(edge: Edge) -> tuple[float, tuple[int, int, int, int, int, int, int, int]]:
36:     return (-edge.log_weight, _state_sort_key(edge.target))
37: 
38: 
39: def _resolved_vocabs(vocabularies: Optional[Vocabularies]) -> Vocabularies:
40:     return DEFAULT_VOCABULARIES if vocabularies is None else vocabularies
41: 
42: 
43: def _resolved_prior(prior: Optional[Prior]) -> Prior:
44:     return NullPrior() if prior is None else prior
45: 
46: 
47: def _edo_size(vocabularies: Vocabularies) -> int:
48:     return len(vocabularies.keys)
49: 
50: 
51: def _estimate_endpoint_distance(
52:     state: BeatState,
53:     end_layer: Layer,
54:     vocabularies: Vocabularies,
55:     edo: Optional[int] = None,
56: ) -> float:
57:     """Cheap distance-to-go heuristic used for K_max pruning."""
58:     if len(end_layer) == 0:
59:         return 0.0
60: 
61:     resolved_edo = _edo_size(vocabularies) if edo is None else edo
62:     source_key = vocabularies.keys.token_for_id(state.key_id)
63:     source_chord = vocabularies.chords.token_for_id(state.chord_id)
64: 
65:     distances = []
66:     for target in end_layer:
67:         target_key = vocabularies.keys.token_for_id(target.key_id)
68:         target_chord = vocabularies.chords.token_for_id(target.chord_id)
69:         harmonic = basic_space_distance(
70:             source_chord.root_pc,
71:             source_chord.quality,
72:             target_chord.root_pc,
73:             target_chord.quality,
74:             resolved_edo,
75:         )
76:         tonal = tonal_distance(source_key.root_pc, target_key.root_pc, resolved_edo)
77:         structural = (
78:             abs(state.boundary_lvl - target.boundary_lvl)
79:             + abs(state.beat_in_bar - target.beat_in_bar) * 0.25
80:             + (0.5 if state.meter_id != target.meter_id else 0.0)
81:             + (0.25 if state.role_id != target.role_id else 0.0)
82:             + (0.15 if state.groove_id != target.groove_id else 0.0)
83:         )
84:         distances.append(float(harmonic + tonal + structural))
85:     return min(distances)
86: 
87: 
88: def _pruning_score(
89:     state: BeatState,
90:     best_incoming_log_mass: float,
91:     steps_remaining: int,
92:     end_layer: Layer,
93:     vocabularies: Vocabularies,
94:     style_config: StyleConfig,
95:     edo: Optional[int] = None,
96: ) -> float:
97:     if steps_remaining == 1 and not any(
98:         is_legal_transition(
99:             state,
100:             endpoint,
101:             style_config=style_config,
102:             vocabularies=vocabularies,
103:         )[0]
104:         for endpoint in end_layer.states
105:     ):
106:         return float("-inf")
107:     endpoint_distance = _estimate_endpoint_distance(
108:         state,
109:         end_layer,
110:         vocabularies,
111:         edo=edo,
112:     )
113:     horizon_scale = max(1, steps_remaining)
114:     return float(best_incoming_log_mass - (endpoint_distance / horizon_scale))
115: 
116: 
117: def _edge_priority_score(
118:     edge: Edge,
119:     steps_remaining: int,
120:     end_layer: Layer,
121:     vocabularies: Vocabularies,
122:     style_config: StyleConfig,
123:     edo: Optional[int] = None,
124: ) -> float:
125:     if steps_remaining == 1 and not any(
126:         is_legal_transition(
127:             edge.target,
128:             endpoint,
129:             style_config=style_config,
130:             vocabularies=vocabularies,
131:         )[0]
132:         for endpoint in end_layer.states
133:     ):
134:         return float("-inf")
135:     return float(
136:         edge.log_weight
137:         - (
138:             _estimate_endpoint_distance(
139:                 edge.target,
140:                 end_layer,
141:                 vocabularies,
142:                 edo=edo,
143:             )
144:             / max(1, steps_remaining)
145:         )
146:     )
147: 
148: 
149: @dataclass(frozen=True)
150: class PrunedState:
151:     """Record of why a state was removed during graph construction."""
152: 
153:     time_index: int
154:     state: BeatState
155:     reason: str
156:     heuristic_score: float
157: 
158:     def __post_init__(self) -> None:
159:         if not isinstance(self.state, BeatState):
160:             raise TypeError("state must be a BeatState.")
161:         if not isinstance(self.reason, str) or not self.reason.strip():
162:             raise ValueError("reason must be a non-empty string.")
163: 
164: 
165: @dataclass(frozen=True)
166: class LayerBuildDiagnostics:
167:     """Per-layer diagnostics for sparse graph expansion."""
168: 
169:     time_index: int
170:     source_state_count: int
171:     raw_candidate_count: int
172:     unique_candidate_count: int
173:     kept_candidate_count: int
174:     raw_edge_count: int
175:     kept_edge_count: int
176:     outdegree_pruned_count: int = 0
177:     rejected_proposals: Tuple[CandidateRejection, ...] = ()
178:     pruned_states: Tuple[PrunedState, ...] = ()
179: 
180:     @property
181:     def pruned_candidate_count(self) -> int:
182:         return len(self.pruned_states)
183: 
184: 
185: @dataclass(frozen=True)
186: class GraphDiagnostics:
187:     """Aggregate diagnostics for the full sparse graph."""
188: 
189:     layer_sizes: Tuple[int, ...]
190:     layer_diagnostics: Tuple[LayerBuildDiagnostics, ...]
191: 
192:     @property
193:     def total_rejections(self) -> int:
194:         return sum(len(item.rejected_proposals) for item in self.layer_diagnostics)
195: 
196: 
197: @dataclass(frozen=True)
198: class SparseGraph:
199:     """Sparse layered graph plus diagnostics for later SB inference."""
200: 
201:     layers: Tuple[Layer, ...]
202:     edges_by_time: Tuple[Tuple[Edge, ...], ...]
203:     diagnostics: GraphDiagnostics
204: 
205: 
206: def _build_prior_context(
207:     source_state: BeatState,
208:     end_layer: Layer,
209:     time_index: int,
210: ) -> PriorContext:
211:     future_hints = end_layer.states[: min(3, len(end_layer.states))]
212:     return PriorContext(
213:         history=(source_state,),
214:         future_hints=future_hints,
215:         metadata=(("graph_time", str(time_index)),),
216:     )
217: 
218: 
219: def _candidate_result_for_target_layer(
220:     prev_state: BeatState,
221:     target_layer: Layer,
222:     time_index: int,
223:     *,
224:     style_config: StyleConfig,
225:     vocabularies: Vocabularies,
226: ) -> CandidateGenerationResult:
227:     accepted = []
228:     rejections = []
229:     for candidate in target_layer.states:
230:         legal, reason = is_legal_transition(
231:             prev_state,
232:             candidate,
233:             style_config=style_config,
234:             vocabularies=vocabularies,
235:         )
236:         if legal:
237:             accepted.append(candidate)
238:         else:
239:             rejections.append(
240:                 CandidateRejection(
241:                     time_index=time_index,
242:                     source_state=prev_state,
243:                     candidate_state=candidate,
244:                     reason=reason or "illegal_endpoint_transition",
245:                 )
246:             )
247:     return CandidateGenerationResult(
248:         time_index=time_index,
249:         source_state=prev_state,
250:         states=tuple(accepted),
251:         rejections=tuple(rejections),
252:     )
253: 
254: 
255: def build_sparse_graph(
256:     start_layer: Layer,
257:     end_layer: Layer,
258:     total_beats: int,
259:     *,
260:     sb_config: Optional[SBConfig] = None,
261:     style_config: Optional[StyleConfig] = None,
262:     vocabularies: Optional[Vocabularies] = None,
263:     prior: Optional[Prior] = None,
264:     weights: Optional[PriorWeights] = None,
265:     edo: Optional[int] = None,
266:     rng: np.random.Generator,
267:     d_max: int
268: ) -> SparseGraph:
269:     """Build a bounded sparse graph of BeatState transitions."""
270:     if not isinstance(start_layer, Layer):
271:         raise TypeError("start_layer must be a Layer.")
272:     if not isinstance(end_layer, Layer):
273:         raise TypeError("end_layer must be a Layer.")
274:     if not isinstance(total_beats, int) or total_beats < 1:
275:         raise ValueError("total_beats must be >= 1.")
276: 
277:     resolved_sb = SBConfig() if sb_config is None else sb_config
278:     resolved_style = StyleConfig() if style_config is None else style_config
279:     resolved_vocabs = _resolved_vocabs(vocabularies)
280:     resolved_prior = _resolved_prior(prior)
281:     resolved_edo = _edo_size(resolved_vocabs) if edo is None else edo
282: 
283:     expected_end_time = start_layer.time_index + total_beats
284:     if end_layer.time_index != expected_end_time:
285:         raise ValueError("end_layer.time_index must equal start_layer.time_index + total_beats.")
286:     if len(start_layer) > resolved_sb.k_max:
287:         raise ValueError("start_layer size must be <= sb_config.k_max.")
288:     if len(end_layer) > resolved_sb.k_max:
289:         raise ValueError("end_layer size must be <= sb_config.k_max.")
290: 
291:     layers = [start_layer]
292:     edge_layers: list[Tuple[Edge, ...]] = []
293:     diagnostics: list[LayerBuildDiagnostics] = []
294: 
295:     for step in range(total_beats):
296:         current_layer = layers[-1]
297:         current_time = current_layer.time_index
298:         next_time = current_time + 1
299:         final_step = next_time == end_layer.time_index
300:         steps_remaining = end_layer.time_index - next_time
301: 
302:         raw_candidate_count = 0
303:         raw_edge_count = 0
304:         outdegree_pruned_count = 0
305:         rejected: list[CandidateRejection] = []
306:         kept_edges: list[Edge] = []
307:         best_incoming: dict[BeatState, float] = {}
308: 
309:         for source_state in current_layer.states:
310:             if final_step:
311:                 candidate_result = _candidate_result_for_target_layer(
312:                     source_state,
313:                     end_layer,
314:                     current_time,
315:                     style_config=resolved_style,
316:                     vocabularies=resolved_vocabs,
317:                 )
318:             else:
319:                 candidate_result = get_valid_next_states(
320:                     source_state,
321:                     current_time,
322:                     style_config=resolved_style,
323:                     vocabularies=resolved_vocabs,
324:                     prior=resolved_prior,
325:                     context=_build_prior_context(source_state, end_layer, current_time),
326:                     rng=rng, 
327:                     d_max=d_max
328:                 )
329: 
330:             raw_candidate_count += candidate_result.proposed_count
331:             rejected.extend(candidate_result.rejections)
332: 
333:             source_edges = []
334:             source_context = _build_prior_context(source_state, end_layer, current_time)
335:             for candidate_state in candidate_result.states:
336:                 raw_edge_count += 1
337:                 source_edges.append(
338:                     Edge(
339:                         time_index=current_time,
340:                         source=source_state,
341:                         target=candidate_state,
342:                         log_weight=calculate_transition_log_weight(
343:                             source_state,
344:                             candidate_state,
345:                             current_time,
346:                             prior=resolved_prior,
347:                             context=source_context,
348:                             weights=weights,
349:                             vocabularies=resolved_vocabs,
350:                             edo=resolved_edo,
351:                         ),
352:                     )
353:                 )
354: 
355:             source_edges.sort(
356:                 key=lambda edge: (
357:                     -_edge_priority_score(
358:                         edge,
359:                         steps_remaining,
360:                         end_layer,
361:                         resolved_vocabs,
362:                         resolved_style,
363:                         edo=resolved_edo,
364:                     ),
365:                     _state_sort_key(edge.target),
366:                 )
367:             )
368:             if len(source_edges) > resolved_sb.d_max:
369:                 outdegree_pruned_count += len(source_edges) - resolved_sb.d_max
370:             trimmed_edges = source_edges[: resolved_sb.d_max]
371:             kept_edges.extend(trimmed_edges)
372:             for edge in trimmed_edges:
373:                 if edge.target not in best_incoming or edge.log_weight > best_incoming[edge.target]:
374:                     best_incoming[edge.target] = edge.log_weight
375: 
376:         unique_candidates = tuple(sorted(best_incoming.keys(), key=_state_sort_key))
377:         pruned_states: list[PrunedState] = []
378: 
379:         if final_step:
380:             kept_states = unique_candidates
381:             unreachable_endpoints = [
382:                 state for state in end_layer.states if state not in set(unique_candidates)
383:             ]
384:             for state in unreachable_endpoints:
385:                 pruned_states.append(
386:                     PrunedState(
387:                         time_index=next_time,
388:                         state=state,
389:                         reason="unreachable_endpoint",
390:                         heuristic_score=float("-inf"),
391:                     )
392:                 )
393:         else:
394:             if len(unique_candidates) > resolved_sb.k_max:
395:                 ranked_candidates = sorted(
396:                     unique_candidates,
397:                     key=lambda state: (
398:                         -_pruning_score(
399:                             state,
400:                             best_incoming[state],
401:                             steps_remaining,
402:                             end_layer,
403:                             resolved_vocabs,
404:                             resolved_style,
405:                             edo=resolved_edo,
406:                         ),
407:                         _state_sort_key(state),
408:                     ),
409:                 )
410:                 kept_states = tuple(ranked_candidates[: resolved_sb.k_max])
411:                 kept_state_set = set(kept_states)
412:                 for state in ranked_candidates[resolved_sb.k_max :]:
413:                     pruned_states.append(
414:                         PrunedState(
415:                             time_index=next_time,
416:                             state=state,
417:                             reason="k_max_prune",
418:                             heuristic_score=_pruning_score(
419:                                 state,
420:                                 best_incoming[state],
421:                                 steps_remaining,
422:                                 end_layer,
423:                                 resolved_vocabs,
424:                                 resolved_style,
425:                                 edo=resolved_edo,
426:                             ),
427:                         )
428:                     )
429:                 kept_edges = [edge for edge in kept_edges if edge.target in kept_state_set]
430:             else:
431:                 kept_states = unique_candidates
432: 
433:         next_layer = Layer(time_index=next_time, states=tuple(sorted(kept_states, key=_state_sort_key)))
434:         layers.append(next_layer)
435:         edge_layers.append(tuple(sorted(kept_edges, key=_edge_sort_key)))
436:         diagnostics.append(
437:             LayerBuildDiagnostics(
438:                 time_index=next_time,
439:                 source_state_count=len(current_layer),
440:                 raw_candidate_count=raw_candidate_count,
441:                 unique_candidate_count=len(unique_candidates),
442:                 kept_candidate_count=len(next_layer),
443:                 raw_edge_count=raw_edge_count,
444:                 kept_edge_count=len(edge_layers[-1]),
445:                 outdegree_pruned_count=outdegree_pruned_count,
446:                 rejected_proposals=tuple(rejected),
447:                 pruned_states=tuple(pruned_states),
448:             )
449:         )
450:         _logger.debug(f"Layer {next_time}: {len(current_layer)} sources, {raw_candidate_count} candidates, {len(next_layer)} kept, {len(edge_layers[-1])} edges")
451: 
452:     return SparseGraph(
453:         layers=tuple(layers),
454:         edges_by_time=tuple(edge_layers),
455:         diagnostics=GraphDiagnostics(
456:             layer_sizes=tuple(len(layer) for layer in layers),
457:             layer_diagnostics=tuple(diagnostics),
458:         ),
459:     )

(End of file - total 459 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/plans.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/plans.py</path>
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
13:     NeuralPriorConfig,
14:     PlanConfig,
15:     PlanMethod,
16:     PriorWeights,
17:     SBConfig,
18:     SectioningStrategy,
19:     StyleConfig,
20: )
21: from aimusic.core.core_types import BeatState, EndpointDistribution, Layer
22: from aimusic.core.rng import RNGKey, random_unit
23: from aimusic.core.vocab import DEFAULT_VOCABULARIES, Vocabularies, build_default_vocabularies
24: from aimusic.planning.graph import SparseGraph, build_sparse_graph
25: from aimusic.planning.sb import (
26:     SBProblem,
27:     SBSolution,
28:     SampledBridgePath,
29:     SolvedBridge,
30:     build_sb_problem,
31:     map_bridge_path,
32:     sample_bridge_path,
33:     solve_sb,
34: )
35: from aimusic.scoring.priors import NullPrior, Prior
36: from aimusic.theory.tonal import get_fifth_steps
37: 
38: 
39: def _require_int(name: str, value: int, *, minimum: int = 0) -> None:
40:     if not isinstance(value, int) or isinstance(value, bool):
41:         raise TypeError(f"{name} must be an int.")
42:     if value < minimum:
43:         raise ValueError(f"{name} must be >= {minimum}.")
44: 
45: 
46: def _require_real(name: str, value: float, *, minimum: float = 0.0) -> None:
47:     if not isinstance(value, (int, float)) or isinstance(value, bool):
48:         raise TypeError(f"{name} must be a real number.")
49:     if float(value) < minimum:
50:         raise ValueError(f"{name} must be >= {minimum}.")
51: 
52: 
53: def _state_sort_key(state: BeatState) -> tuple[int, int, int, int, int, int, int, int]:
54:     return (
55:         state.meter_id,
56:         state.beat_in_bar,
57:         state.boundary_lvl,
58:         state.key_id,
59:         state.chord_id,
60:         state.role_id,
61:         state.head_id,
62:         state.groove_id,
63:     )
64: 
65: 
66: @dataclass(frozen=True)
67: class PlanningSection:
68:     """Single section descriptor for structural planning diagnostics."""
69: 
70:     name: str
71:     start_time: int
72:     end_time: int
73:     boundary_level: int
74:     target_tension_arc: Tuple[float, ...] = (0.2, 0.85, 0.25)
75: 
76:     def __post_init__(self) -> None:
77:         if not isinstance(self.name, str) or not self.name.strip():
78:             raise ValueError("name must be a non-empty string.")
79:         _require_int("start_time", self.start_time, minimum=0)
80:         _require_int("end_time", self.end_time, minimum=1)
81:         if self.end_time <= self.start_time:
82:             raise ValueError("end_time must be > start_time.")
83:         _require_int("boundary_level", self.boundary_level, minimum=0)
84:         arc = tuple(float(item) for item in self.target_tension_arc)
85:         if len(arc) < 2:
86:             raise ValueError("target_tension_arc must contain at least two values.")
87:         for idx, value in enumerate(arc):
88:             _require_real(f"target_tension_arc[{idx}]", value)
89:         object.__setattr__(self, "target_tension_arc", arc)
90: 
91: 
92: @dataclass(frozen=True)
93: class MethodARunConfig:
94:     """Pure run configuration bundle for EPIC 6 Method A orchestration."""
95: 
96:     total_beats: int
97:     seed: int = 0
98:     use_sampling: bool = False
99:     style_config: StyleConfig = field(default_factory=StyleConfig)
100:     prior_weights: PriorWeights = field(default_factory=PriorWeights)
101:     sb_config: Optional[SBConfig] = None
102:     decode_config: DecodeConfig = field(default_factory=DecodeConfig)
103:     plan_config: PlanConfig = field(default_factory=PlanConfig)
104:     neural_prior_config: NeuralPriorConfig = field(default_factory=NeuralPriorConfig)
105:     edo: int = 12
106: 
107:     def __post_init__(self) -> None:
108:         _require_int("total_beats", self.total_beats, minimum=1)
109:         _require_int("seed", self.seed, minimum=0)
110:         if not isinstance(self.use_sampling, bool):
111:             raise TypeError("use_sampling must be a bool.")
112:         if self.plan_config.method is not PlanMethod.METHOD_A:
113:             raise ValueError("MethodARunConfig requires plan_config.method == METHOD_A.")
114:         _require_int("edo", self.edo, minimum=1)
115:         if self.sb_config is not None and self.sb_config.horizon_t != self.total_beats:
116:             raise ValueError("sb_config.horizon_t must equal total_beats for Method A runs.")
117:         if (
118:             self.plan_config.sectioning_strategy is SectioningStrategy.SECTION_WISE
119:             and len(self.plan_config.section_names) > self.total_beats
120:         ):
121:             raise ValueError(
122:                 "SECTION_WISE planning requires total_beats >= len(section_names)."
123:             )
124: 
125: 
126: @dataclass(frozen=True)
127: class EndpointChoice:
128:     """Explicit chosen endpoint state plus provenance within a candidate distribution."""
129: 
130:     state: BeatState
131:     source_distribution: EndpointDistribution
132:     selected_index: int
133:     selected_probability: float
134:     selection_mode: str
135: 
136:     def __post_init__(self) -> None:
137:         if self.state not in self.source_distribution.layer.states:
138:             raise ValueError("state must belong to source_distribution.layer.")
139:         _require_int("selected_index", self.selected_index, minimum=0)
140:         if self.selected_index >= len(self.source_distribution.layer.states):
141:             raise ValueError("selected_index must be within source_distribution support.")
142:         _require_real("selected_probability", self.selected_probability)
143:         if not isinstance(self.selection_mode, str) or not self.selection_mode.strip():
144:             raise ValueError("selection_mode must be a non-empty string.")
145: 
146: 
147: @dataclass(frozen=True)
148: class MethodAEndpoints:
149:     """Endpoint distributions and section metadata for a Method A run."""
150: 
151:     pi0: EndpointDistribution
152:     piT: EndpointDistribution
153:     start_choice: EndpointChoice
154:     end_choice: EndpointChoice
155:     sections: Tuple[PlanningSection, ...]
156: 
157: 
158: @dataclass(frozen=True)
159: class MethodAPlanDiagnostics:
160:     """Inspectable diagnostics emitted by Method A orchestration."""
161: 
162:     section_tags: Tuple[str, ...]
163:     target_tension_arcs: Tuple[Tuple[float, ...], ...]
164:     chosen_start_state: BeatState
165:     chosen_end_state: BeatState
166:     endpoint_selection_mode: str
167:     chosen_start_probability: float
168:     chosen_end_probability: float
169:     path_mode: str
170:     graph_layer_sizes: Tuple[int, ...]
171:     bridge_iterations: int
172:     bridge_converged: bool
173: 
174: 
175: @dataclass(frozen=True)
176: class MethodAPlanResult:
177:     """Full output of a Method A planning pass."""
178: 
179:     run_config: MethodARunConfig
180:     vocabularies: Vocabularies
181:     endpoints: MethodAEndpoints
182:     graph: SparseGraph
183:     sb_problem: SBProblem
184:     sb_solution: SBSolution
185:     bridge: SolvedBridge
186:     path: Tuple[BeatState, ...]
187:     path_score: Optional[float]
188:     sampled_path: Optional[SampledBridgePath]
189:     diagnostics: MethodAPlanDiagnostics
190: 
191: 
192: def _resolved_vocabs(
193:     vocabularies: Optional[Vocabularies],
194:     style_config: StyleConfig,
195: ) -> Vocabularies:
196:     if vocabularies is not None:
197:         return vocabularies
198:     if style_config == StyleConfig():
199:         return DEFAULT_VOCABULARIES
200:     return build_default_vocabularies(style_config)
201: 
202: 
203: def _resolved_sb_config(run_config: MethodARunConfig) -> SBConfig:
204:     if run_config.sb_config is not None:
205:         return run_config.sb_config
206:     return SBConfig(horizon_t=run_config.total_beats)
207: 
208: 
209: def _numpy_generator_from_key(key: RNGKey) -> np.random.Generator:
210:     seed = key.generator().randrange(0, 2**63)
211:     return np.random.default_rng(seed)
212: 
213: 
214: def _softmax(scores: Sequence[float], temperature: float) -> Tuple[float, ...]:
215:     logits = np.asarray(tuple(float(score) for score in scores), dtype=float)
216:     if logits.ndim != 1 or logits.size == 0:
217:         raise ValueError("scores must be a non-empty 1D sequence.")
218:     scaled = logits / temperature
219:     scaled -= np.max(scaled)
220:     weights = np.exp(scaled)
221:     normalized = weights / np.sum(weights)
222:     return tuple(float(value) for value in normalized)
223: 
224: 
225: def _align_endpoint_distribution(
226:     endpoint: EndpointDistribution,
227:     layer: Layer,
228: ) -> EndpointDistribution:
229:     masses = [endpoint.probability_of(state) for state in layer.states]
230:     total = float(sum(masses))
231:     if total <= 0.0:
232:         raise ValueError("Endpoint support vanished after graph construction.")
233:     return EndpointDistribution(
234:         layer=layer,
235:         probabilities=tuple(mass / total for mass in masses),
236:     )
237: 
238: 
239: def _singleton_endpoint_distribution(state: BeatState, *, time_index: int) -> EndpointDistribution:
240:     return EndpointDistribution(
241:         layer=Layer(time_index=time_index, states=(state,)),
242:         probabilities=(1.0,),
243:     )
244: 
245: 
246: def _sample_index_from_distribution(
247:     endpoint: EndpointDistribution,
248:     key: RNGKey,
249: ) -> tuple[int, RNGKey]:
250:     threshold, next_key = random_unit(key)
251:     running = 0.0
252:     for idx, probability in enumerate(endpoint.probabilities):
253:         running += probability
254:         if threshold <= running:
255:             return idx, next_key
256:     return len(endpoint.probabilities) - 1, next_key
257: 
258: 
259: def _choose_endpoint_state(
260:     endpoint: EndpointDistribution,
261:     *,
262:     key: RNGKey,
263:     sample: bool,
264: ) -> tuple[EndpointChoice, RNGKey]:
265:     if sample:
266:         selected_index, next_key = _sample_index_from_distribution(endpoint, key)
267:         selection_mode = "sample"
268:     else:
269:         selected_index = max(
270:             range(len(endpoint.probabilities)),
271:             key=lambda idx: (endpoint.probabilities[idx], -idx),
272:         )
273:         next_key = key
274:         selection_mode = "argmax"
275:     return (
276:         EndpointChoice(
277:             state=endpoint.layer.states[selected_index],
278:             source_distribution=endpoint,
279:             selected_index=selected_index,
280:             selected_probability=endpoint.probabilities[selected_index],
281:             selection_mode=selection_mode,
282:         ),
283:         next_key,
284:     )
285: 
286: 
287: def build_section_plan(run_config: MethodARunConfig) -> Tuple[PlanningSection, ...]:
288:     plan_config = run_config.plan_config
289:     if plan_config.sectioning_strategy is SectioningStrategy.SINGLE_PASS:
290:         name = (
291:             plan_config.section_names[0]
292:             if plan_config.section_names
293:             else "method_a_single_pass"
294:         )
295:         return (
296:             PlanningSection(
297:                 name=name,
298:                 start_time=0,
299:                 end_time=run_config.total_beats,
300:                 boundary_level=3,
301:             ),
302:         )
303: 
304:     section_names = plan_config.section_names
305:     section_count = len(section_names)
306:     if section_count > run_config.total_beats:
307:         raise ValueError(
308:             "SECTION_WISE planning requires total_beats >= len(section_names)."
309:         )
310:     chunk = run_config.total_beats // section_count
311:     remainder = run_config.total_beats % section_count
312:     sections = []
313:     cursor = 0
314:     for idx, name in enumerate(section_names):
315:         length = chunk + (1 if idx < remainder else 0)
316:         next_cursor = cursor + max(1, length)
317:         sections.append(
318:             PlanningSection(
319:                 name=name,
320:                 start_time=cursor,
321:                 end_time=next_cursor,
322:                 boundary_level=3 if idx == section_count - 1 else 2,
323:                 target_tension_arc=(0.2 + (0.1 * idx), 0.8, 0.25),
324:             )
325:         )
326:         cursor = next_cursor
327:     last = sections[-1]
328:     if last.end_time != run_config.total_beats:
329:         sections[-1] = PlanningSection(
330:             name=last.name,
331:             start_time=last.start_time,
332:             end_time=run_config.total_beats,
333:             boundary_level=last.boundary_level,
334:             target_tension_arc=last.target_tension_arc,
335:         )
336:     return tuple(sections)
337: 
338: 
339: def _meter_ids(style_config: StyleConfig, vocabularies: Vocabularies) -> Tuple[int, ...]:
340:     ids = []
341:     for signature in style_config.allowed_meters:
342:         if signature in vocabularies.meters.label_map:
343:             ids.append(vocabularies.meters.token_for_label(signature).id)
344:     if not ids:
345:         ids.append(vocabularies.meters.token_for_id(0).id)
346:     return tuple(dict.fromkeys(ids))
347: 
348: 
349: def _key_anchor_ids(run_config: MethodARunConfig, vocabularies: Vocabularies) -> Tuple[int, ...]:
350:     fifth = get_fifth_steps(run_config.edo) % len(vocabularies.keys)
351:     anchors = (0, fifth, len(vocabularies.keys) // 2)
352:     return tuple(dict.fromkeys(anchor % len(vocabularies.keys) for anchor in anchors))
353: 
354: 
355: def _chord_id_for(key_id: int, quality: str, vocabularies: Vocabularies) -> int:
356:     for chord in vocabularies.chords:
357:         if chord.root_pc == key_id and chord.quality == quality:
358:             return chord.id
359:     return vocabularies.chords.token_for_id(0).id
360: 
361: 
362: def _groove_anchor_ids(style_config: StyleConfig, vocabularies: Vocabularies) -> Tuple[int, ...]:
363:     ids = []
364:     for groove in vocabularies.grooves:
365:         if groove.family in style_config.groove_families:
366:             ids.append(groove.id)
367:     return tuple(dict.fromkeys(ids[: max(1, min(4, len(ids)))]))
368: 
369: 
370: def _endpoint_boundary_level(*, is_start: bool, beat_in_bar: int) -> int:
371:     if beat_in_bar != 0:
372:         return 0 if is_start else 1
373:     return 3 if is_start else 2
374: 
375: 
376: def _candidate_score(
377:     state: BeatState,
378:     *,
379:     is_start: bool,
380:     boundary_level: int,
381:     primary_key_id: int,
382: ) -> float:
383:     score = 0.0
384:     score += 2.0 if state.beat_in_bar == 0 else 0.4
385:     score += 1.5 if state.boundary_lvl == boundary_level else 0.0
386:     score += 1.2 if state.key_id == primary_key_id else 0.5
387:     if is_start:
388:         score += 1.1 if state.role_id == 0 else 0.0
389:         score += 0.8 if state.head_id == 1 else 0.2
390:     else:
391:         score += 1.1 if state.role_id == 3 else 0.4
392:         score += 0.8 if state.head_id == 1 else 0.3
393:     return score
394: 
395: 
396: def _build_endpoint_distribution(
397:     *,
398:     time_index: int,
399:     beat_in_bar_by_meter: dict[int, int],
400:     is_start: bool,
401:     run_config: MethodARunConfig,
402:     vocabularies: Vocabularies,
403: ) -> EndpointDistribution:
404:     plan_config = run_config.plan_config
405:     groove_ids = _groove_anchor_ids(run_config.style_config, vocabularies)
406:     key_ids = _key_anchor_ids(run_config, vocabularies)
407:     role_ids = (0, 1) if is_start else (3, 2)
408:     head_ids = (1, 2)
409:     chord_qualities = ("maj", "min")
410: 
411:     scored_candidates: list[tuple[float, BeatState]] = []
412:     for meter_id in _meter_ids(run_config.style_config, vocabularies):
413:         beat_in_bar = beat_in_bar_by_meter[meter_id]
414:         boundary_level = _endpoint_boundary_level(is_start=is_start, beat_in_bar=beat_in_bar)
415:         for key_id in key_ids:
416:             for quality in chord_qualities:
417:                 chord_id = _chord_id_for(key_id, quality, vocabularies)
418:                 for role_id in role_ids:
419:                     for head_id in head_ids:
420:                         for groove_id in groove_ids:
421:                             state = BeatState(
422:                                 meter_id=meter_id,
423:                                 beat_in_bar=beat_in_bar,
424:                                 boundary_lvl=boundary_level,
425:                                 key_id=key_id,
426:                                 chord_id=chord_id,
427:                                 role_id=role_id,
428:                                 head_id=head_id,
429:                                 groove_id=groove_id,
430:                             )
431:                             score = _candidate_score(
432:                                 state,
433:                                 is_start=is_start,
434:                                 boundary_level=boundary_level,
435:                                 primary_key_id=key_ids[0],
436:                             )
437:                             score += (
438:                                 run_config.plan_config.start_anchor_weight
439:                                 if is_start
440:                                 else run_config.plan_config.end_anchor_weight
441:                             )
442:                             scored_candidates.append((score, state))
443: 
444:     scored_candidates.sort(key=lambda item: (-item[0], _state_sort_key(item[1])))
445:     unique_states: list[BeatState] = []
446:     unique_scores: list[float] = []
447:     seen = set()
448:     for score, state in scored_candidates:
449:         if state in seen:
450:             continue
451:         seen.add(state)
452:         unique_states.append(state)
453:         unique_scores.append(score)
454:         if len(unique_states) >= plan_config.endpoint_top_k:
455:             break
456: 
457:     layer = Layer(time_index=time_index, states=tuple(unique_states))
458:     return EndpointDistribution(
459:         layer=layer,
460:         probabilities=_softmax(unique_scores, plan_config.endpoint_temperature),
461:     )
462: 
463: 
464: def generate_start_endpoint_distribution(
465:     run_config: MethodARunConfig,
466:     *,
467:     vocabularies: Optional[Vocabularies] = None,
468: ) -> EndpointDistribution:
469:     resolved_vocabs = _resolved_vocabs(vocabularies, run_config.style_config)
470:     beat_positions = {meter_id: 0 for meter_id in _meter_ids(run_config.style_config, resolved_vocabs)}
471:     return _build_endpoint_distribution(
472:         time_index=0,
473:         beat_in_bar_by_meter=beat_positions,
474:         is_start=True,
475:         run_config=run_config,
476:         vocabularies=resolved_vocabs,
477:     )
478: 
479: 
480: def generate_end_endpoint_distribution(
481:     run_config: MethodARunConfig,
482:     *,
483:     vocabularies: Optional[Vocabularies] = None,
484: ) -> EndpointDistribution:
485:     resolved_vocabs = _resolved_vocabs(vocabularies, run_config.style_config)
486:     beat_positions = {}
487:     for meter_id in _meter_ids(run_config.style_config, resolved_vocabs):
488:         beats_per_bar = resolved_vocabs.meters.token_for_id(meter_id).beats_per_bar
489:         beat_positions[meter_id] = run_config.total_beats % beats_per_bar
490:     return _build_endpoint_distribution(
491:         time_index=run_config.total_beats,
492:         beat_in_bar_by_meter=beat_positions,
493:         is_start=False,
494:         run_config=run_config,
495:         vocabularies=resolved_vocabs,
496:     )
497: 
498: 
499: def generate_method_a_endpoints(
500:     run_config: MethodARunConfig,
501:     *,
502:     vocabularies: Optional[Vocabularies] = None,
503:     selection_key: Optional[RNGKey] = None,
504:     sample_endpoints: bool = False,
505: ) -> MethodAEndpoints:
506:     resolved_vocabs = _resolved_vocabs(vocabularies, run_config.style_config)
507:     pi0 = generate_start_endpoint_distribution(run_config, vocabularies=resolved_vocabs)
508:     piT = generate_end_endpoint_distribution(run_config, vocabularies=resolved_vocabs)
509:     root_key = RNGKey(seed=run_config.seed) if selection_key is None else selection_key
510:     start_choice, next_key = _choose_endpoint_state(
511:         pi0,
512:         key=root_key,
513:         sample=sample_endpoints,
514:     )
515:     end_choice, _ = _choose_endpoint_state(
516:         piT,
517:         key=next_key,
518:         sample=sample_endpoints,
519:     )
520:     return MethodAEndpoints(
521:         pi0=pi0,
522:         piT=piT,
523:         start_choice=start_choice,
524:         end_choice=end_choice,
525:         sections=build_section_plan(run_config),
526:     )
527: 
528: 
529: def run_method_a(
530:     run_config: MethodARunConfig,
531:     *,
532:     prior: Optional[Prior] = None,
533:     vocabularies: Optional[Vocabularies] = None,
534: ) -> MethodAPlanResult:
535:     """Run Method A from endpoint planning through SB path extraction."""
536:     _logger.info(f"Method A: {run_config.total_beats} beats, seed={run_config.seed}")
537:     resolved_vocabs = _resolved_vocabs(vocabularies, run_config.style_config)
538:     resolved_sb = _resolved_sb_config(run_config)
539:     root_key = RNGKey(seed=run_config.seed)
540:     endpoint_key, graph_key, bridge_key = root_key.split(3)
541:     endpoints = generate_method_a_endpoints(
542:         run_config,
543:         vocabularies=resolved_vocabs,
544:         selection_key=endpoint_key,
545:         sample_endpoints=run_config.use_sampling,
546:     )
547:     _logger.info(f"Endpoints: start={endpoints.start_choice.state} end={endpoints.end_choice.state}")
548:     start_endpoint = _singleton_endpoint_distribution(
549:         endpoints.start_choice.state,
550:         time_index=0,
551:     )
552:     end_endpoint = _singleton_endpoint_distribution(
553:         endpoints.end_choice.state,
554:         time_index=run_config.total_beats,
555:     )
556:     graph = build_sparse_graph(
557:         start_layer=start_endpoint.layer,
558:         end_layer=end_endpoint.layer,
559:         total_beats=run_config.total_beats,
560:         sb_config=resolved_sb,
561:         style_config=run_config.style_config,
562:         vocabularies=resolved_vocabs,
563:         prior=NullPrior() if prior is None else prior,
564:         weights=run_config.prior_weights,
565:         edo=run_config.edo,
566:         rng=_numpy_generator_from_key(graph_key),
567:         d_max=resolved_sb.d_max,
568:     )
569:     _logger.info(f"Graph built: {len(graph.layers)} layers, {sum(len(l.states) for l in graph.layers)} states")
570:     aligned_endpoints = MethodAEndpoints(
571:         pi0=_align_endpoint_distribution(endpoints.pi0, graph.layers[0]),
572:         piT=_align_endpoint_distribution(endpoints.piT, graph.layers[-1]),
573:         start_choice=endpoints.start_choice,
574:         end_choice=endpoints.end_choice,
575:         sections=endpoints.sections,
576:     )
577:     problem = build_sb_problem(graph, start_endpoint, end_endpoint, sb_config=resolved_sb)
578:     solution = solve_sb(problem)
579:     bridge = solution.to_bridge()
580:     _logger.info(f"SB solved: converged={solution.trace.converged}, iterations={solution.trace.iterations}")
581: 
582:     if run_config.use_sampling:
583:         sampled_path, _ = sample_bridge_path(bridge, bridge_key, include_edges=True, include_debug=True)
584:         path = sampled_path.path
585:         path_score = None
586:         _logger.info(f"Sampled path: {len(path) - 1} beats")
587:     else:
588:         path, path_score = map_bridge_path(bridge)
589:         sampled_path = None
590:         _logger.info(f"MAP path: {len(path) - 1} beats")
591: 
592:     diagnostics = MethodAPlanDiagnostics(
593:         section_tags=tuple(section.name for section in endpoints.sections),
594:         target_tension_arcs=tuple(section.target_tension_arc for section in endpoints.sections),
595:         chosen_start_state=endpoints.start_choice.state,
596:         chosen_end_state=endpoints.end_choice.state,
597:         endpoint_selection_mode=endpoints.start_choice.selection_mode,
598:         chosen_start_probability=endpoints.start_choice.selected_probability,
599:         chosen_end_probability=endpoints.end_choice.selected_probability,
600:         path_mode="sample" if run_config.use_sampling else "map",
601:         graph_layer_sizes=graph.diagnostics.layer_sizes,
602:         bridge_iterations=solution.trace.iterations,
603:         bridge_converged=solution.trace.converged,
604:     )
605:     return MethodAPlanResult(
606:         run_config=run_config,
607:         vocabularies=resolved_vocabs,
608:         endpoints=aligned_endpoints,
609:         graph=graph,
610:         sb_problem=problem,
611:         sb_solution=solution,
612:         bridge=bridge,
613:         path=path,
614:         path_score=path_score,
615:         sampled_path=sampled_path,
616:         diagnostics=diagnostics,
617:     )

(End of file - total 617 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/sb.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/planning/sb.py</path>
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
81:         edge_layers = tuple(
82:             tuple(float(value) for value in layer) for layer in self.edge_marginals_by_time
83:         )
84:         for layer in node_layers:
85:             _require_probs("node_marginals_by_layer", layer)
86:         for layer in edge_layers:
87:             _require_probs("edge_marginals_by_time", layer)
88:         object.__setattr__(self, "node_marginals_by_layer", node_layers)
89:         object.__setattr__(self, "edge_marginals_by_time", edge_layers)
90: 
91: 
92: @dataclass(frozen=True)
93: class SolvedBridge:
94:     """Solved Schrödinger bridge represented by conditioned transition probabilities.
95: 
96:     `edge_probabilities_by_time[t][i]` aligns with `graph.edges_by_time[t][i]` and encodes
97:     the normalized conditional probability of taking that edge from its source state under
98:     the solved bridge.
99:     """
100: 
101:     graph: SparseGraph
102:     edge_probabilities_by_time: tuple[tuple[float, ...], ...]
103:     initial_distribution: EndpointDistribution | None = None
104:     marginals: BridgeMarginals | None = None
105: 
106:     def __post_init__(self) -> None:
107:         if not isinstance(self.graph, SparseGraph):
108:             raise TypeError("graph must be a SparseGraph.")
109:         edge_probs = tuple(tuple(float(p) for p in group) for group in self.edge_probabilities_by_time)
110:         if len(edge_probs) != len(self.graph.edges_by_time):
111:             raise ValueError("edge_probabilities_by_time must align with graph.edges_by_time.")
112:         for t, (edges, probs) in enumerate(zip(self.graph.edges_by_time, edge_probs)):
113:             if len(edges) != len(probs):
114:                 raise ValueError(
115:                     f"edge_probabilities_by_time[{t}] must align 1:1 with graph.edges_by_time[{t}]."
116:                 )
117:             if not edges:
118:                 raise ValueError("Bridge transition layers must not be empty.")
119:             _validate_conditioned_edge_probabilities(
120:                 self.graph,
121:                 t,
122:                 probs,
123:                 source_masses=(
124:                     None
125:                     if self.marginals is None
126:                     else self.marginals.node_marginals_by_layer[t]
127:                 ),
128:             )
129:         object.__setattr__(self, "edge_probabilities_by_time", edge_probs)
130: 
131:         if self.initial_distribution is not None and self.initial_distribution.layer != self.graph.layers[0]:
132:             raise ValueError("initial_distribution.layer must match graph.layers[0].")
133:         if self.marginals is not None:
134:             if len(self.marginals.node_marginals_by_layer) != len(self.graph.layers):
135:                 raise ValueError("marginals.node_marginals_by_layer must align with graph.layers.")
136:             if len(self.marginals.edge_marginals_by_time) != len(self.graph.edges_by_time):
137:                 raise ValueError(
138:                     "marginals.edge_marginals_by_time must align with graph.edges_by_time."
139:                 )
140:             for layer, probs in zip(self.graph.layers, self.marginals.node_marginals_by_layer):
141:                 if len(layer.states) != len(probs):
142:                     raise ValueError("Node marginals must align with layer support sizes.")
143:             for edges, probs in zip(self.graph.edges_by_time, self.marginals.edge_marginals_by_time):
144:                 if len(edges) != len(probs):
145:                     raise ValueError("Edge marginals must align with sparse edge counts.")
146: 
147: 
148: @dataclass(frozen=True)
149: class SampledBridgePath:
150:     """A single sampled trajectory through the bridge."""
151: 
152:     path: tuple[BeatState, ...]
153:     edges: tuple[Edge, ...] = ()
154:     debug: tuple[Mapping[str, object], ...] = ()
155: 
156: 
157: @dataclass(frozen=True)
158: class SBSolution:
159:     """Solved log-space SB potentials aligned with the graph layers."""
160: 
161:     problem: SBProblem
162:     log_forward_potentials: Tuple[Tuple[float, ...], ...]
163:     log_backward_potentials: Tuple[Tuple[float, ...], ...]
164:     trace: SBConvergenceTrace
165:     marginals: BridgeMarginals | None = None
166: 
167:     def __post_init__(self) -> None:
168:         if not isinstance(self.problem, SBProblem):
169:             raise TypeError("problem must be an SBProblem.")
170:         if not isinstance(self.trace, SBConvergenceTrace):
171:             raise TypeError("trace must be an SBConvergenceTrace.")
172: 
173:         forward = tuple(tuple(layer) for layer in self.log_forward_potentials)
174:         backward = tuple(tuple(layer) for layer in self.log_backward_potentials)
175:         expected_sizes = self.problem.diagnostics.layer_sizes
176:         if len(forward) != len(expected_sizes) or len(backward) != len(expected_sizes):
177:             raise ValueError(
178:                 "Potential layers must align with the SBProblem graph layers."
179:             )
180:         for idx, (expected_size, f_layer, b_layer) in enumerate(
181:             zip(expected_sizes, forward, backward)
182:         ):
183:             if len(f_layer) != expected_size or len(b_layer) != expected_size:
184:                 raise ValueError(f"Potential size mismatch at layer {idx}.")
185:             for value in f_layer + b_layer:
186:                 if (
187:                     not isinstance(value, (int, float))
188:                     or not np.isfinite(value)
189:                     and value != float("-inf")
190:                 ):
191:                     raise ValueError("Potential values must be finite or -inf.")
192: 
193:         object.__setattr__(self, "log_forward_potentials", forward)
194:         object.__setattr__(self, "log_backward_potentials", backward)
195: 
196:     def to_bridge(self) -> SolvedBridge:
197:         """Convert potentials into normalized sparse bridge transitions."""
198:         return solved_bridge_from_solution(self)
199: 
200: 
201: @dataclass(frozen=True)
202: class _IndexedEdgeBucket:
203:     """Layer-local sparse edge indices and log-kernel weights."""
204: 
205:     time_index: int
206:     source_size: int
207:     target_size: int
208:     source_indices: Tuple[int, ...]
209:     target_indices: Tuple[int, ...]
210:     log_kernel_weights: Tuple[float, ...]
211: 
212:     def __post_init__(self) -> None:
213:         fields = (
214:             ("time_index", self.time_index),
215:             ("source_size", self.source_size),
216:             ("target_size", self.target_size),
217:         )
218:         for name, value in fields:
219:             if not isinstance(value, int) or value < 0:
220:                 raise ValueError(f"{name} must be a non-negative int.")
221: 
222:         source_indices = tuple(self.source_indices)
223:         target_indices = tuple(self.target_indices)
224:         log_kernel_weights = tuple(float(weight) for weight in self.log_kernel_weights)
225:         if not (len(source_indices) == len(target_indices) == len(log_kernel_weights)):
226:             raise ValueError("Indexed edge bucket fields must have equal lengths.")
227: 
228:         for src_idx in source_indices:
229:             if src_idx < 0 or src_idx >= self.source_size:
230:                 raise ValueError("source_indices contain out-of-range values.")
231:         for dst_idx in target_indices:
232:             if dst_idx < 0 or dst_idx >= self.target_size:
233:                 raise ValueError("target_indices contain out-of-range values.")
234:         for weight in log_kernel_weights:
235:             if not isfinite(weight):
236:                 raise ValueError("log_kernel_weights must be finite.")
237: 
238:         object.__setattr__(self, "source_indices", source_indices)
239:         object.__setattr__(self, "target_indices", target_indices)
240:         object.__setattr__(self, "log_kernel_weights", log_kernel_weights)
241: 
242: 
243: @dataclass(frozen=True)
244: class _IndexedSBProblem:
245:     """Solver-internal indexed view of an SB problem."""
246: 
247:     problem: SBProblem
248:     indexed_buckets: Tuple[_IndexedEdgeBucket, ...]
249:     log_pi0: Tuple[float, ...]
250:     log_piT: Tuple[float, ...]
251: 
252: 
253: class SBContractError(ValueError):
254:     """Raised when SB graph inputs violate the solver contract."""
255: 
256: 
257: class SBSolverError(ValueError):
258:     """Raised when SB solver iterations encounter invalid numeric conditions."""
259: 
260: 
261: class _NumpySBBackend:
262:     """Small sparse log-space backend used by the SB solver."""
263: 
264:     @staticmethod
265:     def logsumexp(
266:         values: np.ndarray,
267:         *,
268:         underflow_floor: Optional[float] = None,
269:         context: str = "logsumexp",
270:     ) -> float:
271:         if values.ndim != 1:
272:             raise ValueError("logsumexp expects a 1D array.")
273:         if values.size == 0:
274:             return float("-inf")
275:         finite_mask = np.isfinite(values)
276:         if not np.any(finite_mask):
277:             return float("-inf")
278:         finite_values = values[finite_mask]
279:         max_value = float(np.max(finite_values))
280:         shifts = finite_values - max_value
281:         if underflow_floor is not None:
282:             min_shift = float(np.min(shifts))
283:             if min_shift < underflow_floor:
284:                 raise SBSolverError(
285:                     f"{context} encountered shift below underflow floor: "
286:                     f"min_shift={min_shift:.6g}, floor={underflow_floor:.6g}."
287:                 )
288:         shifted = np.exp(shifts)
289:         return float(max_value + np.log(np.sum(shifted)))
290: 
291:     @classmethod
292:     def reduce_by_source(
293:         cls,
294:         bucket: _IndexedEdgeBucket,
295:         next_values: np.ndarray,
296:         *,
297:         underflow_floor: Optional[float] = None,
298:     ) -> np.ndarray:
299:         result = np.full(bucket.source_size, float("-inf"), dtype=float)
300:         edge_values = (
301:             np.asarray(bucket.log_kernel_weights, dtype=float)
302:             + next_values[np.asarray(bucket.target_indices, dtype=int)]
303:         )
304:         grouped: list[list[float]] = [[] for _ in range(bucket.source_size)]
305:         for src_idx, edge_value in zip(bucket.source_indices, edge_values):
306:             grouped[src_idx].append(float(edge_value))
307:         for idx, group in enumerate(grouped):
308:             if group:
309:                 result[idx] = cls.logsumexp(
310:                     np.asarray(group, dtype=float),
311:                     underflow_floor=underflow_floor,
312:                     context=f"reduce_by_source[t={bucket.time_index},src={idx}]",
313:                 )
314:         return result
315: 
316:     @classmethod
317:     def reduce_by_target(
318:         cls,
319:         bucket: _IndexedEdgeBucket,
320:         prev_values: np.ndarray,
321:         *,
322:         underflow_floor: Optional[float] = None,
323:     ) -> np.ndarray:
324:         result = np.full(bucket.target_size, float("-inf"), dtype=float)
325:         edge_values = (
326:             np.asarray(bucket.log_kernel_weights, dtype=float)
327:             + prev_values[np.asarray(bucket.source_indices, dtype=int)]
328:         )
329:         grouped: list[list[float]] = [[] for _ in range(bucket.target_size)]
330:         for dst_idx, edge_value in zip(bucket.target_indices, edge_values):
331:             grouped[dst_idx].append(float(edge_value))
332:         for idx, group in enumerate(grouped):
333:             if group:
334:                 result[idx] = cls.logsumexp(
335:                     np.asarray(group, dtype=float),
336:                     underflow_floor=underflow_floor,
337:                     context=f"reduce_by_target[t={bucket.time_index},dst={idx}]",
338:                 )
339:         return result
340: 
341: 
342: def _ensure_layer_times_are_contiguous(layers: Sequence[Layer]) -> None:
343:     for idx, layer in enumerate(layers):
344:         if layer.time_index != idx:
345:             raise SBContractError(
346:                 f"Layer time_index mismatch at position {idx}: "
347:                 f"expected {idx}, got {layer.time_index}."
348:             )
349: 
350: 
351: def _validate_edges_against_layers(
352:     layers: Sequence[Layer],
353:     edges_by_time: Sequence[Sequence[Edge]],
354: ) -> None:
355:     if len(edges_by_time) != len(layers) - 1:
356:         raise SBContractError(
357:             "edges_by_time must have len(layers) - 1 entries "
358:             f"(got {len(edges_by_time)} for {len(layers)} layers)."
359:         )
360: 
361:     for t, edge_group in enumerate(edges_by_time):
362:         source_layer = layers[t]
363:         target_layer = layers[t + 1]
364: 
365:         source_states = set(source_layer.states)
366:         target_states = set(target_layer.states)
367: 
368:         for edge in edge_group:
369:             if edge.time_index != t:
370:                 raise SBContractError(
371:                     f"Edge time_index mismatch in bucket {t}: got {edge.time_index}."
372:                 )
373:             if edge.source not in source_states:
374:                 raise SBContractError(f"Edge source is not in layer {t} support.")
375:             if edge.target not in target_states:
376:                 raise SBContractError(f"Edge target is not in layer {t + 1} support.")
377: 
378: 
379: def _layers_have_identical_support(left: Layer, right: Layer) -> bool:
380:     if left.time_index != right.time_index:
381:         return False
382:     return left.states == right.states
383: 
384: 
385: def _validate_endpoints(
386:     layers: Sequence[Layer],
387:     pi0: EndpointDistribution,
388:     piT: EndpointDistribution,
389: ) -> None:
390:     if not _layers_have_identical_support(pi0.layer, layers[0]):
391:         raise SBContractError(
392:             "pi0.layer must exactly match graph.layers[0] support and time_index."
393:         )
394:     if not _layers_have_identical_support(piT.layer, layers[-1]):
395:         raise SBContractError(
396:             "piT.layer must exactly match graph.layers[-1] support and time_index."
397:         )
398: 
399: 
400: def _compute_in_out_degrees(
401:     layers: Sequence[Layer],
402:     edges_by_time: Sequence[Sequence[Edge]],
403: ) -> tuple[Dict[BeatState, int], Dict[BeatState, int]]:
404:     out_degree: Dict[BeatState, int] = {}
405:     in_degree: Dict[BeatState, int] = {}
406: 
407:     for layer in layers:
408:         for state in layer.states:
409:             out_degree[state] = 0
410:             in_degree[state] = 0
411: 
412:     for edge_group in edges_by_time:
413:         for edge in edge_group:
414:             out_degree[edge.source] += 1
415:             in_degree[edge.target] += 1
416: 
417:     return out_degree, in_degree
418: 
419: 
420: def _validate_reachability_sanity(
421:     layers: Sequence[Layer],
422:     out_degree: Dict[BeatState, int],
423:     in_degree: Dict[BeatState, int],
424: ) -> None:
425:     for layer in layers[:-1]:
426:         if not any(out_degree[state] > 0 for state in layer.states):
427:             raise SBContractError(
428:                 f"Layer {layer.time_index} has no outgoing support to the next layer."
429:             )
430: 
431:     final_layer = layers[-1]
432:     if not any(in_degree[state] > 0 for state in final_layer.states):
433:         raise SBContractError("Final layer has no incoming support.")
434: 
435: 
436: def _validate_horizon_matches_graph(
437:     sb_config: SBConfig,
438:     layers: Sequence[Layer],
439: ) -> None:
440:     expected_horizon = len(layers) - 1
441:     if sb_config.horizon_t != expected_horizon:
442:         raise SBContractError(
443:             "SBConfig horizon_t must match the sparse graph horizon "
444:             f"(expected {expected_horizon}, got {sb_config.horizon_t})."
445:         )
446: 
447: 
448: def _positive_mass_state_indices(endpoint: EndpointDistribution) -> Tuple[int, ...]:
449:     return tuple(
450:         idx
451:         for idx, probability in enumerate(endpoint.probabilities)
452:         if probability > 0.0
453:     )
454: 
455: 
456: def _compute_endpoint_reachability(
457:     layers: Sequence[Layer],
458:     edges_by_time: Sequence[Sequence[Edge]],
459:     pi0: EndpointDistribution,
460:     piT: EndpointDistribution,
461: ) -> tuple[Tuple[set[BeatState], ...], Tuple[set[BeatState], ...]]:
462:     forward_reachable: list[set[BeatState]] = [set() for _ in layers]
463:     backward_reachable: list[set[BeatState]] = [set() for _ in layers]
464: 
465:     for idx in _positive_mass_state_indices(pi0):
466:         forward_reachable[0].add(layers[0].states[idx])
467:     for time_index, edge_group in enumerate(edges_by_time):
468:         next_reachable = forward_reachable[time_index + 1]
469:         current_reachable = forward_reachable[time_index]
470:         for edge in edge_group:
471:             if edge.source in current_reachable:
472:                 next_reachable.add(edge.target)
473: 
474:     for idx in _positive_mass_state_indices(piT):
475:         backward_reachable[-1].add(layers[-1].states[idx])
476:     for reverse_index, edge_group in enumerate(reversed(edges_by_time)):
477:         time_index = len(edges_by_time) - 1 - reverse_index
478:         current_reachable = backward_reachable[time_index]
479:         next_reachable = backward_reachable[time_index + 1]
480:         for edge in edge_group:
481:             if edge.target in next_reachable:
482:                 current_reachable.add(edge.source)
483: 
484:     return tuple(forward_reachable), tuple(backward_reachable)
485: 
486: 
487: def _validate_endpoint_reachability(
488:     layers: Sequence[Layer],
489:     edges_by_time: Sequence[Sequence[Edge]],
490:     pi0: EndpointDistribution,
491:     piT: EndpointDistribution,
492: ) -> None:
493:     forward_reachable, backward_reachable = _compute_endpoint_reachability(
494:         layers,
495:         edges_by_time,
496:         pi0,
497:         piT,
498:     )
499: 
500:     for idx in _positive_mass_state_indices(pi0):
501:         state = layers[0].states[idx]
502:         if state not in backward_reachable[0]:
503:             raise SBContractError(
504:                 "pi0 has positive mass on support that cannot reach any positive-mass "
505:                 f"piT state at index {idx}."
506:             )
507: 
508:     final_layer_index = len(layers) - 1
509:     for idx in _positive_mass_state_indices(piT):
510:         state = layers[-1].states[idx]
511:         if state not in forward_reachable[final_layer_index]:
512:             raise SBContractError(
513:                 "piT has positive mass on support unreachable from any positive-mass "
514:                 f"pi0 state at index {idx}."
515:             )
516: 
517: 
518: def _endpoint_probabilities_to_logs(
519:     endpoint: EndpointDistribution,
520: ) -> Tuple[float, ...]:
521:     return tuple(
522:         float("-inf") if prob == 0.0 else float(np.log(prob))
523:         for prob in endpoint.probabilities
524:     )
525: 
526: 
527: def _select_backend(sb_config: SBConfig) -> type[_NumpySBBackend]:
528:     if sb_config.backend_selection is SBBackend.NUMPY:
529:         return _NumpySBBackend
530:     if sb_config.backend_selection is SBBackend.JAX:
531:         raise NotImplementedError("SBBackend.JAX is not implemented yet.")
532:     raise SBSolverError(f"Unsupported SB backend: {sb_config.backend_selection!r}")
533: 
534: 
535: def _index_problem(problem: SBProblem) -> _IndexedSBProblem:
536:     layers = problem.graph.layers
537:     state_to_index = [
538:         {state: idx for idx, state in enumerate(layer.states)} for layer in layers
539:     ]
540:     indexed_buckets = []
541:     for bucket_idx, edge_group in enumerate(problem.graph.edges_by_time):
542:         source_indices = []
543:         target_indices = []
544:         log_kernel_weights = []
545:         for edge in edge_group:
546:             source_indices.append(state_to_index[bucket_idx][edge.source])
547:             target_indices.append(state_to_index[bucket_idx + 1][edge.target])
548:             log_kernel_weights.append(edge.log_weight / problem.sb_config.temperature)
549:         indexed_buckets.append(
550:             _IndexedEdgeBucket(
551:                 time_index=bucket_idx,
552:                 source_size=len(layers[bucket_idx]),
553:                 target_size=len(layers[bucket_idx + 1]),
554:                 source_indices=tuple(source_indices),
555:                 target_indices=tuple(target_indices),
556:                 log_kernel_weights=tuple(log_kernel_weights),
557:             )
558:         )
559: 
560:     return _IndexedSBProblem(
561:         problem=problem,
562:         indexed_buckets=tuple(indexed_buckets),
563:         log_pi0=_endpoint_probabilities_to_logs(problem.pi0),
564:         log_piT=_endpoint_probabilities_to_logs(problem.piT),
565:     )
566: 
567: 
568: def _validate_log_array(
569:     name: str, values: np.ndarray, allow_negative_inf: bool = True
570: ) -> None:
571:     if values.ndim != 1:
572:         raise SBSolverError(f"{name} must be a 1D array.")
573:     if np.any(np.isnan(values)) or np.any(np.isposinf(values)):
574:         raise SBSolverError(f"{name} contains invalid numeric values.")
575:     if not allow_negative_inf and np.any(~np.isfinite(values)):
576:         raise SBSolverError(f"{name} must be finite.")
577: 
578: 
579: def _require_non_empty_log_support(name: str, values: np.ndarray) -> None:
580:     if not np.any(np.isfinite(values)):
581:         raise SBSolverError(f"{name} has empty finite support.")
582: 
583: 
584: def _propagate_backward(
585:     indexed_problem: _IndexedSBProblem,
586:     backend: type[_NumpySBBackend],
587:     log_terminal_backward: np.ndarray,
588:     *,
589:     underflow_floor: float,
590: ) -> list[np.ndarray]:
591:     layers = indexed_problem.problem.graph.layers
592:     backward = [np.full(len(layer), float("-inf"), dtype=float) for layer in layers]
593:     backward[-1] = log_terminal_backward.copy()
594:     _validate_log_array("log_terminal_backward", backward[-1])
595:     _require_non_empty_log_support("log_terminal_backward", backward[-1])
596:     for bucket in reversed(indexed_problem.indexed_buckets):
597:         backward[bucket.time_index] = backend.reduce_by_source(
598:             bucket,
599:             backward[bucket.time_index + 1],
600:             underflow_floor=underflow_floor,
601:         )
602:         _validate_log_array(
603:             f"log_backward_potentials[{bucket.time_index}]",
604:             backward[bucket.time_index],
605:         )
606:         _require_non_empty_log_support(
607:             f"log_backward_potentials[{bucket.time_index}]",
608:             backward[bucket.time_index],
609:         )
610:     return backward
611: 
612: 
613: def _propagate_forward(
614:     indexed_problem: _IndexedSBProblem,
615:     backend: type[_NumpySBBackend],
616:     log_initial_forward: np.ndarray,
617:     *,
618:     underflow_floor: float,
619: ) -> list[np.ndarray]:
620:     layers = indexed_problem.problem.graph.layers
621:     forward = [np.full(len(layer), float("-inf"), dtype=float) for layer in layers]
622:     forward[0] = log_initial_forward.copy()
623:     _validate_log_array("log_initial_forward", forward[0])
624:     _require_non_empty_log_support("log_initial_forward", forward[0])
625:     for bucket in indexed_problem.indexed_buckets:
626:         forward[bucket.time_index + 1] = backend.reduce_by_target(
627:             bucket,
628:             forward[bucket.time_index],
629:             underflow_floor=underflow_floor,
630:         )
631:         _validate_log_array(
632:             f"log_forward_potentials[{bucket.time_index + 1}]",
633:             forward[bucket.time_index + 1],
634:         )
635:         _require_non_empty_log_support(
636:             f"log_forward_potentials[{bucket.time_index + 1}]",
637:             forward[bucket.time_index + 1],
638:         )
639:     return forward
640: 
641: 
642: def _require_finite_support(
643:     message: np.ndarray,
644:     endpoint_log_probs: Tuple[float, ...],
645:     *,
646:     endpoint_name: str,
647: ) -> None:
648:     for idx, (message_value, endpoint_value) in enumerate(
649:         zip(message, endpoint_log_probs)
650:     ):
651:         if np.isfinite(endpoint_value) and not np.isfinite(message_value):
652:             raise SBSolverError(
653:                 f"{endpoint_name} has positive mass on unreachable support at index {idx}."
654:             )
655: 
656: 
657: def _safe_difference(
658:     log_probs: Tuple[float, ...],
659:     message: np.ndarray,
660:     *,
661:     name: str,
662:     underflow_floor: float,
663: ) -> np.ndarray:
664:     _require_finite_support(message, log_probs, endpoint_name=name)
665:     result = np.full(len(log_probs), float("-inf"), dtype=float)
666:     for idx, (log_prob, message_value) in enumerate(zip(log_probs, message)):
667:         if np.isfinite(log_prob):
668:             result[idx] = float(log_prob - message_value)
669:     _validate_log_array(name, result)
670:     _require_non_empty_log_support(name, result)
671:     return result
672: 
673: 
674: def _max_abs_delta(left: np.ndarray, right: np.ndarray) -> float:
675:     max_delta = 0.0
676:     for lhs, rhs in zip(left, right):
677:         if np.isneginf(lhs) and np.isneginf(rhs):
678:             continue
679:         if not np.isfinite(lhs) or not np.isfinite(rhs):
680:             return float("inf")
681:         max_delta = max(max_delta, abs(float(lhs - rhs)))
682:     return float(max_delta)
683: 
684: 
685: def _tuplify_layers(values: Sequence[np.ndarray]) -> Tuple[Tuple[float, ...], ...]:
686:     return tuple(tuple(float(item) for item in layer) for layer in values)
687: 
688: 
689: def _normalize_log_probs(log_values: np.ndarray) -> np.ndarray:
690:     normalizer = _NumpySBBackend.logsumexp(log_values, context="normalize_log_probs")
691:     return log_values - normalizer
692: 
693: 
694: def _validate_conditioned_edge_probabilities(
695:     graph: SparseGraph,
696:     time_index: int,
697:     probs: Sequence[float],
698:     *,
699:     source_masses: Optional[Sequence[float]] = None,
700:     atol: float = 1e-8,
701: ) -> None:
702:     grouped_totals: dict[BeatState, float] = {}
703:     grouped_counts: dict[BeatState, int] = {}
704:     for edge, prob in zip(graph.edges_by_time[time_index], probs):
705:         if not isfinite(prob):
706:             raise ValueError(f"edge_probabilities_by_time[{time_index}] contains non-finite values.")
707:         if prob < 0.0:
708:             raise ValueError(f"edge_probabilities_by_time[{time_index}] contains negative values.")
709:         grouped_totals[edge.source] = grouped_totals.get(edge.source, 0.0) + float(prob)
710:         grouped_counts[edge.source] = grouped_counts.get(edge.source, 0) + 1
711:     if source_masses is not None and len(source_masses) != len(graph.layers[time_index].states):
712:         raise ValueError("source_masses must align with the source layer support size.")
713:     for source_index, source in enumerate(graph.layers[time_index].states):
714:         source_mass = None if source_masses is None else float(source_masses[source_index])
715:         is_active_source = source_mass is None or source_mass > 0.0
716:         if grouped_counts.get(source, 0) == 0:
717:             if is_active_source:
718:                 raise ValueError(
719:                     f"edge_probabilities_by_time[{time_index}] has no outgoing support for an active source state."
720:                 )
721:             continue
722:         total = grouped_totals[source]
723:         expected_total = 1.0 if is_active_source else 0.0
724:         if abs(total - expected_total) > atol:
725:             raise ValueError(
726:                 f"edge_probabilities_by_time[{time_index}] must normalize over active source support."
727:             )
728: 
729: 
730: def _compute_bridge_marginals_and_conditionals(
731:     solution: SBSolution,
732: ) -> tuple[tuple[tuple[float, ...], ...], BridgeMarginals]:
733:     graph = solution.problem.graph
734:     temperature = solution.problem.sb_config.temperature
735:     backward = solution.log_backward_potentials
736:     forward = solution.log_forward_potentials
737:     state_to_index = [
738:         {state: idx for idx, state in enumerate(layer.states)} for layer in graph.layers
739:     ]
740: 
741:     node_marginals_by_layer: list[tuple[float, ...]] = []
742:     for layer_idx, layer in enumerate(graph.layers):
743:         log_mass = np.asarray(forward[layer_idx], dtype=float) + np.asarray(
744:             backward[layer_idx], dtype=float
745:         )
746:         normalized = _normalize_log_probs(log_mass)
747:         probs = tuple(float(np.exp(value)) for value in normalized)
748:         _require_probs(f"node_marginals_by_layer[{layer_idx}]", probs)
749:         node_marginals_by_layer.append(probs)
750: 
751:     edge_conditionals_by_time: list[tuple[float, ...]] = []
752:     edge_marginals_by_time: list[tuple[float, ...]] = []
753:     for time_index, edges in enumerate(graph.edges_by_time):
754:         source_log_norm = np.asarray(backward[time_index], dtype=float)
755:         source_log_mass = np.asarray(forward[time_index], dtype=float) + source_log_norm
756:         conditioned_probs: list[float] = []
757:         edge_marginals: list[float] = []
758:         for edge in edges:
759:             source_idx = state_to_index[time_index][edge.source]
760:             target_idx = state_to_index[time_index + 1][edge.target]
761:             log_edge_marginal = (
762:                 forward[time_index][source_idx]
763:                 + (edge.log_weight / temperature)
764:                 + backward[time_index + 1][target_idx]
765:             )
766:             if not np.isfinite(source_log_mass[source_idx]):
767:                 conditioned_probs.append(0.0)
768:             else:
769:                 log_conditional = (
770:                     (edge.log_weight / temperature)
771:                     + backward[time_index + 1][target_idx]
772:                     - source_log_norm[source_idx]
773:                 )
774:                 conditioned_probs.append(float(np.exp(log_conditional)))
775:             edge_marginals.append(float(np.exp(log_edge_marginal)))
776:         conditioned_tuple = tuple(conditioned_probs)
777:         edge_conditionals_by_time.append(conditioned_tuple)
778:         edge_marginals_tuple = tuple(edge_marginals)
779:         _require_probs(f"edge_marginals_by_time[{time_index}]", edge_marginals_tuple)
780:         edge_marginals_by_time.append(edge_marginals_tuple)
781:         _validate_conditioned_edge_probabilities(
782:             graph,
783:             time_index,
784:             conditioned_tuple,
785:             source_masses=node_marginals_by_layer[time_index],
786:         )
787: 
788:     marginals = BridgeMarginals(
789:         node_marginals_by_layer=tuple(node_marginals_by_layer),
790:         edge_marginals_by_time=tuple(edge_marginals_by_time),
791:     )
792:     return tuple(edge_conditionals_by_time), marginals
793: 
794: 
795: def solved_bridge_from_solution(solution: SBSolution) -> SolvedBridge:
796:     """Build a normalized sparse bridge object from a solved SB solution."""
797:     if not isinstance(solution, SBSolution):
798:         raise TypeError("solution must be an SBSolution.")
799:     edge_probabilities_by_time, marginals = _compute_bridge_marginals_and_conditionals(solution)
800:     return SolvedBridge(
801:         graph=solution.problem.graph,
802:         edge_probabilities_by_time=edge_probabilities_by_time,
803:         initial_distribution=solution.problem.pi0,
804:         marginals=marginals,
805:     )
806: 
807: 
808: def map_bridge_path(
809:     bridge: SolvedBridge,
810:     *,
811:     start_state: BeatState | None = None,
812: ) -> tuple[tuple[BeatState, ...], float]:
813:     """Extract the highest-probability bridge path with deterministic tie-breaking."""
814:     if not isinstance(bridge, SolvedBridge):
815:         raise TypeError("bridge must be a SolvedBridge.")
816: 
817:     graph = bridge.graph
818:     transition_tables = _build_conditioned_transition_table(graph, bridge.edge_probabilities_by_time)
819:     state_to_index = [
820:         {state: idx for idx, state in enumerate(layer.states)} for layer in graph.layers
821:     ]
822: 
823:     if start_state is not None and start_state not in state_to_index[0]:
824:         raise ValueError("start_state must come from the bridge start layer.")
825: 
826:     initial_scores = np.full(len(graph.layers[0]), float("-inf"), dtype=float)
827:     if start_state is None:
828:         if bridge.initial_distribution is None:
829:             initial_scores[0] = 0.0
830:         else:
831:             for idx, prob in enumerate(bridge.initial_distribution.probabilities):
832:                 if prob > 0.0:
833:                     initial_scores[idx] = float(np.log(prob))
834:     else:
835:         initial_scores[state_to_index[0][start_state]] = 0.0
836: 
837:     scores: list[np.ndarray] = [
838:         np.full(len(layer.states), float("-inf"), dtype=float) for layer in graph.layers
839:     ]
840:     backpointers: list[list[int | None]] = [
841:         [None for _ in layer.states] for layer in graph.layers
842:     ]
843:     scores[0] = initial_scores
844: 
845:     for time_index, layer in enumerate(graph.layers[:-1]):
846:         next_scores = np.full(len(graph.layers[time_index + 1]), float("-inf"), dtype=float)
847:         for source_idx, source_state in enumerate(layer.states):
848:             source_score = scores[time_index][source_idx]
849:             if not np.isfinite(source_score):
850:                 continue
851:             outgoing_edges, outgoing_probs = transition_tables[time_index][source_state]
852:             for edge, prob in zip(outgoing_edges, outgoing_probs):
853:                 if prob <= 0.0:
854:                     continue
855:                 target_idx = state_to_index[time_index + 1][edge.target]
856:                 candidate_score = float(source_score + np.log(prob))
857:                 if candidate_score > next_scores[target_idx]:
858:                     next_scores[target_idx] = candidate_score
859:                     backpointers[time_index + 1][target_idx] = source_idx
860:         scores[time_index + 1] = next_scores
861: 
862:     final_scores = scores[-1]
863:     if not np.any(np.isfinite(final_scores)):
864:         raise ValueError("Bridge has no finite-support MAP path.")
865:     best_final_idx = int(np.argmax(final_scores))
866:     best_score = float(final_scores[best_final_idx])
867: 
868:     path_indices = [best_final_idx]
869:     for layer_idx in range(len(graph.layers) - 1, 0, -1):
870:         previous_idx = backpointers[layer_idx][path_indices[-1]]
871:         if previous_idx is None:
872:             raise ValueError("Bridge backpointer reconstruction failed.")
873:         path_indices.append(previous_idx)
874:     path_indices.reverse()
875: 
876:     path = tuple(
877:         graph.layers[layer_idx].states[state_idx]
878:         for layer_idx, state_idx in enumerate(path_indices)
879:     )
880:     return path, best_score
881: 
882: 
883: def build_sb_problem(
884:     graph: SparseGraph,
885:     pi0: EndpointDistribution,
886:     piT: EndpointDistribution,
887:     sb_config: Optional[SBConfig] = None,
888: ) -> SBProblem:
889:     """Build and strictly validate a solver-ready SB problem contract."""
890: 
891:     if not isinstance(graph, SparseGraph):
892:         raise TypeError("graph must be a SparseGraph.")
893:     if not isinstance(pi0, EndpointDistribution):
894:         raise TypeError("pi0 must be an EndpointDistribution.")
895:     if not isinstance(piT, EndpointDistribution):
896:         raise TypeError("piT must be an EndpointDistribution.")
897: 
898:     layers = graph.layers
899:     edges_by_time = graph.edges_by_time
900: 
901:     if len(layers) < 2:
902:         raise SBContractError("SparseGraph must contain at least two layers.")
903: 
904:     if sb_config is None:
905:         resolved_config = SBConfig(horizon_t=len(layers) - 1)
906:     else:
907:         resolved_config = sb_config
908:     if not isinstance(resolved_config, SBConfig):
909:         raise TypeError("sb_config must be an SBConfig.")
910: 
911:     _validate_horizon_matches_graph(resolved_config, layers)
912:     _ensure_layer_times_are_contiguous(layers)
913:     _validate_edges_against_layers(layers, edges_by_time)
914:     _validate_endpoints(layers, pi0, piT)
915: 
916:     out_degree, in_degree = _compute_in_out_degrees(layers, edges_by_time)
917:     _validate_reachability_sanity(layers, out_degree, in_degree)
918:     _validate_endpoint_reachability(layers, edges_by_time, pi0, piT)
919: 
920:     layer_sizes = tuple(len(layer) for layer in layers)
921:     edge_counts_by_time = tuple(len(group) for group in edges_by_time)
922: 
923:     diagnostics = SBProblemDiagnostics(
924:         horizon_t=len(layers) - 1,
925:         layer_sizes=layer_sizes,
926:         edge_counts_by_time=edge_counts_by_time,
927:         total_edge_count=sum(edge_counts_by_time),
928:         zero_outdegree_count=sum(
929:             1
930:             for layer in layers[:-1]
931:             for state in layer.states
932:             if out_degree[state] == 0
933:         ),
934:         zero_indegree_count=sum(
935:             1 for layer in layers[1:] for state in layer.states if in_degree[state] == 0
936:         ),
937:         pi0_support_size=len(pi0.layer),
938:         piT_support_size=len(piT.layer),
939:     )
940: 
941:     return SBProblem(
942:         graph=graph,
943:         pi0=pi0,
944:         piT=piT,
945:         sb_config=resolved_config,
946:         diagnostics=diagnostics,
947:     )
948: 
949: 
950: def solve_sb(problem: SBProblem) -> SBSolution:
951:     """Solve SB forward/backward endpoint scaling updates in log-space."""
952: 
953:     if not isinstance(problem, SBProblem):
954:         raise TypeError("problem must be an SBProblem.")
955: 
956:     backend = _select_backend(problem.sb_config)
957:     indexed_problem = _index_problem(problem)
958:     log_terminal_backward = np.zeros(problem.diagnostics.piT_support_size, dtype=float)
959:     final_max_delta = float("inf")
960:     converged = False
961:     iterations = 0
962:     residual_history: list[float] = []
963: 
964:     for iteration in range(1, problem.sb_config.max_iterations + 1):
965:         backward = _propagate_backward(
966:             indexed_problem,
967:             backend,
968:             log_terminal_backward,
969:             underflow_floor=problem.sb_config.log_underflow_floor,
970:         )
971:         log_initial_forward = _safe_difference(
972:             indexed_problem.log_pi0,
973:             backward[0],
974:             name="log_initial_forward",
975:             underflow_floor=problem.sb_config.log_underflow_floor,
976:         )
977:         forward = _propagate_forward(
978:             indexed_problem,
979:             backend,
980:             log_initial_forward,
981:             underflow_floor=problem.sb_config.log_underflow_floor,
982:         )
983:         next_log_terminal_backward = _safe_difference(
984:             indexed_problem.log_piT,
985:             forward[-1],
986:             name="log_terminal_backward",
987:             underflow_floor=problem.sb_config.log_underflow_floor,
988:         )
989: 
990:         final_max_delta = _max_abs_delta(
991:             next_log_terminal_backward,
992:             log_terminal_backward,
993:         )
994:         iterations = iteration
995:         residual_history.append(float(final_max_delta))
996:         log_terminal_backward = next_log_terminal_backward
997:         _logger.debug(f"SB iteration {iteration}/{problem.sb_config.max_iterations}: max_delta={final_max_delta:g}")
998:         if final_max_delta <= problem.sb_config.tolerance:
999:             converged = True
1000:             break
1001: 
1002:     _logger.info(f"SB finished: {iterations} iterations, converged={converged}, final_delta={final_max_delta:g}")
1003:     if not converged:
1004:         _logger.warning(f"SB did not converge after {iterations} iterations (delta={final_max_delta:g})")
1005:         if problem.sb_config.raise_on_non_convergence:
1006:             raise SBSolverError(
1007:                 "SB solver did not converge within max_iterations "
1008:                 f"({problem.sb_config.max_iterations})."
1009:             )
1010: 
1011:     backward = _propagate_backward(
1012:         indexed_problem,
1013:         backend,
1014:         log_terminal_backward,
1015:         underflow_floor=problem.sb_config.log_underflow_floor,
1016:     )
1017:     log_initial_forward = _safe_difference(
1018:         indexed_problem.log_pi0,
1019:         backward[0],
1020:         name="log_initial_forward",
1021:         underflow_floor=problem.sb_config.log_underflow_floor,
1022:     )
1023:     forward = _propagate_forward(
1024:         indexed_problem,
1025:         backend,
1026:         log_initial_forward,
1027:         underflow_floor=problem.sb_config.log_underflow_floor,
1028:     )
1029: 
1030:     trace = SBConvergenceTrace(
1031:         iterations=iterations,
1032:         converged=converged,
1033:         final_max_delta=float(final_max_delta),
1034:         residual_history=tuple(residual_history),
1035:     )
1036:     solution = SBSolution(
1037:         problem=problem,
1038:         log_forward_potentials=_tuplify_layers(forward),
1039:         log_backward_potentials=_tuplify_layers(backward),
1040:         trace=trace,
1041:     )
1042:     _, marginals = _compute_bridge_marginals_and_conditionals(solution)
1043:     return SBSolution(
1044:         problem=solution.problem,
1045:         log_forward_potentials=solution.log_forward_potentials,
1046:         log_backward_potentials=solution.log_backward_potentials,
1047:         trace=solution.trace,
1048:         marginals=marginals,
1049:     )
1050: 
1051: 
1052: # --- Pure Path Sampling Implementation ---
1053: 
1054: def _require_probs(name: str, values: Sequence[float]) -> tuple[float, ...]:
1055:     probs = tuple(float(value) for value in values)
1056:     if not probs:
1057:         raise ValueError(f"{name} must not be empty.")
1058:     for idx, prob in enumerate(probs):
1059:         if not isfinite(prob):
1060:             raise ValueError(f"{name}[{idx}] must be finite.")
1061:         if prob < 0.0:
1062:             raise ValueError(f"{name}[{idx}] must be >= 0.")
1063:     total = sum(probs)
1064:     if total <= 0.0:
1065:         raise ValueError(f"{name} must have positive total mass.")
1066:     return probs
1067: 
1068: 
1069: def _sample_categorical(key: RNGKey, probs: Sequence[float]) -> tuple[int, RNGKey]:
1070:     normalized = _require_probs("probs", probs)
1071:     total = float(sum(normalized))
1072:     threshold, next_key = random_unit(key)
1073:     cutoff = threshold * total
1074:     running = 0.0
1075:     for idx, prob in enumerate(normalized):
1076:         running += prob
1077:         if cutoff <= running:
1078:             return idx, next_key
1079:     return len(normalized) - 1, next_key
1080: 
1081: 
1082: def _build_conditioned_transition_table(
1083:     graph: SparseGraph, edge_probabilities_by_time: tuple[tuple[float, ...], ...]
1084: ) -> tuple[dict[BeatState, tuple[tuple[Edge, ...], tuple[float, ...]]], ...]:
1085:     tables: list[dict[BeatState, tuple[tuple[Edge, ...], tuple[float, ...]]]] = []
1086:     for edges, probs in zip(graph.edges_by_time, edge_probabilities_by_time):
1087:         by_source: dict[BeatState, list[tuple[Edge, float]]] = {}
1088:         for edge, prob in zip(edges, probs):
1089:             by_source.setdefault(edge.source, []).append((edge, float(prob)))
1090:         conditioned: dict[BeatState, tuple[tuple[Edge, ...], tuple[float, ...]]] = {}
1091:         for source, items in by_source.items():
1092:             outgoing_edges = tuple(edge for edge, _ in items)
1093:             raw_probs = tuple(prob for _, prob in items)
1094:             if float(sum(raw_probs)) <= 0.0:
1095:                 continue
1096:             outgoing_probs = _require_probs("outgoing_probs", raw_probs)
1097:             conditioned[source] = (outgoing_edges, outgoing_probs)
1098:         tables.append(conditioned)
1099:     return tuple(tables)
1100: 
1101: 
1102: def sample_bridge_path(
1103:     bridge: SolvedBridge,
1104:     rng: RNGKey,
1105:     *,
1106:     start_state: BeatState | None = None,
1107:     include_edges: bool = False,
1108:     include_debug: bool = False,
1109: ) -> tuple[SampledBridgePath, RNGKey]:
1110:     """Sample a full path from a solved bridge using its conditioned transitions."""
1111: 
1112:     if not isinstance(bridge, SolvedBridge):
1113:         raise TypeError("bridge must be a SolvedBridge.")
1114:     if not isinstance(rng, RNGKey):
1115:         raise TypeError("rng must be an RNGKey.")
1116: 
1117:     graph = bridge.graph
1118:     transition_tables = _build_conditioned_transition_table(graph, bridge.edge_probabilities_by_time)
1119: 
1120:     if start_state is None:
1121:         if bridge.initial_distribution is None:
1122:             start_state = graph.layers[0].states[0]
1123:         else:
1124:             idx, rng = _sample_categorical(rng, bridge.initial_distribution.probabilities)
1125:             start_state = bridge.initial_distribution.layer.states[idx]
1126:     else:
1127:         if start_state not in set(graph.layers[0].states):
1128:             raise ValueError("start_state must come from the bridge start layer.")
1129: 
1130:     path: list[BeatState] = [start_state]
1131:     edges: list[Edge] = []
1132:     debug: list[Mapping[str, object]] = []
1133: 
1134:     current = start_state
1135:     for t in range(len(graph.layers) - 1):
1136:         table = transition_tables[t]
1137:         if current not in table:
1138:             raise ValueError(f"No outgoing bridge transitions from state at time {t}.")
1139:         outgoing_edges, outgoing_probs = table[current]
1140:         chosen_idx, rng = _sample_categorical(rng, outgoing_probs)
1141:         edge = outgoing_edges[chosen_idx]
1142:         next_state = edge.target
1143:         path.append(next_state)
1144:         if include_edges:
1145:             edges.append(edge)
1146:         if include_debug:
1147:             debug.append(
1148:                 {
1149:                     "time_index": t,
1150:                     "source": edge.source,
1151:                     "target": edge.target,
1152:                     "edge_probability": float(outgoing_probs[chosen_idx]) / float(sum(outgoing_probs)),
1153:                     "edge_log_weight": edge.log_weight,
1154:                 }
1155:             )
1156:         current = next_state
1157: 
1158:     return SampledBridgePath(path=tuple(path), edges=tuple(edges), debug=tuple(debug)), rng
1159: 
1160: 
1161: def uniform_bridge_from_graph(graph: SparseGraph) -> SolvedBridge:
1162:     """Utility for tests: make a bridge with uniform mass on each outgoing edge."""
1163:     probabilities: list[tuple[float, ...]] = []
1164:     for time_index, edges in enumerate(graph.edges_by_time):
1165:         if not edges:
1166:             raise ValueError("graph.edges_by_time must not contain empty edge groups.")
1167:         counts_by_source: dict[BeatState, int] = {}
1168:         for edge in edges:
1169:             counts_by_source[edge.source] = counts_by_source.get(edge.source, 0) + 1
1170:         probabilities.append(
1171:             tuple(1.0 / counts_by_source[edge.source] for edge in edges)
1172:         )
1173:     return SolvedBridge(graph=graph, edge_probabilities_by_time=tuple(probabilities))

(End of file - total 1173 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/decode.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/decode.py</path>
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
81:     return low + ((high - low) * tension)
82: 
83: 
84: def _unit_to_expression(tension: float, decode_config: DecodeConfig) -> float:
85:     low, high = decode_config.tension_expression_range
86:     return low + ((high - low) * tension)
87: 
88: 
89: def _should_emit(
90:     track_density: float, beat_index: int, tension: float, *, strong: bool
91: ) -> bool:
92:     if track_density <= 0.0:
93:         return False
94:     activation = track_density + (0.15 * tension) + (0.2 if strong else 0.0)
95:     cycle = ((beat_index * 37) % 100) / 100.0
96:     return cycle < min(1.0, activation)
97: 
98: 
99: def build_subbeat_grid(
100:     path: Sequence[BeatState],
101:     *,
102:     decode_config: Optional[DecodeConfig] = None,
103:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
104:     include_terminal_state: bool = False,
105: ) -> Tuple[Tuple[int, ...], ...]:
106:     states = _decode_states(path, include_terminal_state=include_terminal_state)
107:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
108:     if ticks_per_beat % resolved_decode.subbeats_per_beat != 0:
109:         raise ValueError("ticks_per_beat must be divisible by subbeats_per_beat.")
110:     step = ticks_per_beat // resolved_decode.subbeats_per_beat
111:     grids = []
112:     for beat_index, _ in enumerate(states):
113:         start = beat_index * ticks_per_beat
114:         grids.append(
115:             tuple(
116:                 start + (step * offset)
117:                 for offset in range(resolved_decode.subbeats_per_beat)
118:             )
119:         )
120:     return tuple(grids)
121: 
122: 
123: def _family_offsets(groove: GrooveToken, subbeats_per_beat: int) -> Tuple[int, ...]:
124:     if groove.family == "straight":
125:         return (0, 2) if subbeats_per_beat >= 4 else (0,)
126:     if groove.family == "syncopated":
127:         return (0, 3) if subbeats_per_beat >= 4 else (0,)
128:     if groove.family == "swing":
129:         return (0, 2) if subbeats_per_beat >= 3 else (0,)
130:     return (0,)
131: 
132: 
133: def _fit_pitch_to_register(pitch_pc: int, register: tuple[int, int], edo: int) -> int:
134:     low, high = register
135:     candidate = low + ((pitch_pc - low) % edo)
136:     while candidate < low:
137:         candidate += edo
138:     while candidate > high:
139:         candidate -= edo
140:     if candidate < low:
141:         candidate += edo
142:     if candidate > high:
143:         candidate = high - ((high - pitch_pc) % edo)
144:     return min(max(candidate, low), high)
145: 
146: 
147: def _nearest_pitch(
148:     prev_pitch: Optional[int],
149:     pitch_classes: Iterable[int],
150:     register: tuple[int, int],
151:     edo: int,
152: ) -> int:
153:     pcs = tuple(pitch_classes)
154:     candidates = []
155:     for pitch_pc in pcs:
156:         base = _fit_pitch_to_register(pitch_pc, register, edo)
157:         for octave_shift in (-edo, 0, edo):
158:             pitch = base + octave_shift
159:             if register[0] <= pitch <= register[1]:
160:                 candidates.append(pitch)
161:     if not candidates:
162:         return _fit_pitch_to_register(pcs[0], register, edo)
163:     if prev_pitch is None:
164:         return min(candidates)
165:     return min(candidates, key=lambda pitch: (abs(pitch - prev_pitch), pitch))
166: 
167: 
168: def _head_pitch_class(state: BeatState, vocabularies: Vocabularies, edo: int) -> int:
169:     chord = _chord_token(state, vocabularies)
170:     major_seventh = round(11 * edo / 12)
171:     minor_seventh = round(10 * edo / 12)
172:     diminished_seventh = round(9 * edo / 12)
173:     seventh_interval = {
174:         "maj": major_seventh,
175:         "maj7": major_seventh,
176:         "maj9": major_seventh,
177:         "6": major_seventh,
178:         "69": major_seventh,
179:         "dim": diminished_seventh,
180:         "dim7": diminished_seventh,
181:     }.get(chord.quality, minor_seventh)
182:     intervals = {
183:         "root": 0,
184:         "third": round(4 * edo / 12)
185:         if chord.quality != "min" and chord.quality != "dim"
186:         else round(3 * edo / 12),
187:         "fifth": get_fifth_steps(edo),
188:         "seventh": seventh_interval,
189:         "upper_approach": 1,
190:         "lower_approach": -1,
191:         "extension": round(2 * edo / 12),
192:         "rest": 0,
193:     }
194:     head = _head_label(state, vocabularies)
195:     interval = intervals.get(head, 0)
196:     return pc(chord.root_pc + interval, edo)
197: 
198: 
199: def _clamp_leap(prev_pitch: Optional[int], next_pitch: int, max_leap: int) -> int:
200:     if prev_pitch is None:
201:         return next_pitch
202:     if abs(next_pitch - prev_pitch) <= max_leap:
203:         return next_pitch
204:     return prev_pitch + max_leap if next_pitch > prev_pitch else prev_pitch - max_leap
205: 
206: 
207: def _append_event(
208:     events: list[NoteEvent],
209:     *,
210:     ton: int,
211:     duration: int,
212:     pitch: int,
213:     velocity: float,
214:     expression: float,
215:     track: str,
216: ) -> None:
217:     events.append(
218:         NoteEvent(
219:             ton=ton,
220:             toff=ton + duration,
221:             h=pitch,
222:             v=velocity,
223:             e=(expression,),
224:             track=track,
225:         )
226:     )
227: 
228: 
229: def _cleanup_events(events: Sequence[NoteEvent]) -> Tuple[NoteEvent, ...]:
230:     by_track = sorted(
231:         events, key=lambda event: (event.track, event.h, event.ton, event.toff)
232:     )
233:     cleaned: list[NoteEvent] = []
234:     last_by_voice: dict[tuple[str, int], NoteEvent] = {}
235:     for event in by_track:
236:         key = (event.track, event.h)
237:         previous = last_by_voice.get(key)
238:         if previous is not None and event.ton < previous.toff:
239:             if event.ton <= previous.ton:
240:                 continue
241:             cleaned[-1] = NoteEvent(
242:                 ton=previous.ton,
243:                 toff=event.ton,
244:                 h=previous.h,
245:                 v=previous.v,
246:                 e=previous.e,
247:                 track=previous.track,
248:             )
249:             last_by_voice[key] = cleaned[-1]
250:         cleaned.append(event)
251:         last_by_voice[key] = event
252:     return tuple(
253:         sorted(cleaned, key=lambda event: (event.ton, event.track, event.h, event.toff))
254:     )
255: 
256: 
257: def generate_bass_events(
258:     path: Sequence[BeatState],
259:     *,
260:     decode_config: Optional[DecodeConfig] = None,
261:     vocabularies: Vocabularies,
262:     edo: int = 12,
263:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
264:     include_terminal_state: bool = False,
265: ) -> Tuple[NoteEvent, ...]:
266:     states = _decode_states(path, include_terminal_state=include_terminal_state)
267:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
268:     events: list[NoteEvent] = []
269:     prev_pitch: Optional[int] = None
270:     for beat_index, state in enumerate(states):
271:         tension = _tension_level(state, vocabularies)
272:         strong = state.beat_in_bar in _strong_beats(state, vocabularies)
273:         if not _should_emit(
274:             resolved_decode.bass_density, beat_index, tension, strong=strong
275:         ):
276:             continue
277:         chord = _chord_token(state, vocabularies)
278:         role = _role_label(state, vocabularies)
279:         pitch_pc = chord.root_pc if role != "prep" else pc(chord.root_pc - 1, edo)
280:         pitch = _nearest_pitch(
281:             prev_pitch,
282:             (pitch_pc, pc(chord.root_pc + get_fifth_steps(edo), edo)),
283:             resolved_decode.bass_register,
284:             edo,
285:         )
286:         if state.boundary_lvl > 0:
287:             pitch = _fit_pitch_to_register(
288:                 chord.root_pc, resolved_decode.bass_register, edo
289:             )
290:         ton = beat_index * ticks_per_beat
291:         duration = ticks_per_beat if role != "change" else ticks_per_beat // 2
292:         _append_event(
293:             events,
294:             ton=ton,
295:             duration=duration,
296:             pitch=pitch,
297:             velocity=_unit_to_velocity(tension, resolved_decode),
298:             expression=_unit_to_expression(tension, resolved_decode),
299:             track="bass",
300:         )
301:         prev_pitch = pitch
302:     return _cleanup_events(events)
303: 
304: 
305: def generate_comping_events(
306:     path: Sequence[BeatState],
307:     *,
308:     decode_config: Optional[DecodeConfig] = None,
309:     vocabularies: Vocabularies,
310:     edo: int = 12,
311:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
312:     include_terminal_state: bool = False,
313: ) -> Tuple[NoteEvent, ...]:
314:     states = _decode_states(path, include_terminal_state=include_terminal_state)
315:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
316:     events: list[NoteEvent] = []
317:     previous_voicing: Optional[Tuple[int, ...]] = None
318:     for beat_index, state in enumerate(states):
319:         if resolved_decode.comping_density <= 0.0:
320:             continue
321:         groove = _groove_token(state, vocabularies)
322:         offsets = _family_offsets(groove, resolved_decode.subbeats_per_beat)
323:         tension = _tension_level(state, vocabularies)
324:         chord = _chord_token(state, vocabularies)
325:         pitch_classes = tuple(
326:             sorted(chord_pitch_classes(chord.root_pc, chord.quality, edo))
327:         )
328:         voice_count = max(
329:             resolved_decode.min_comping_voices,
330:             min(resolved_decode.max_comping_voices, len(pitch_classes)),
331:         )
332:         if state.boundary_lvl > 0:
333:             voice_count = resolved_decode.max_comping_voices
334:         voices: list[int] = []
335:         for voice_idx in range(voice_count):
336:             target_pc = pitch_classes[voice_idx % len(pitch_classes)]
337:             prev_pitch = (
338:                 None
339:                 if previous_voicing is None or voice_idx >= len(previous_voicing)
340:                 else previous_voicing[voice_idx]
341:             )
342:             voices.append(
343:                 _nearest_pitch(
344:                     prev_pitch, (target_pc,), resolved_decode.comping_register, edo
345:                 )
346:             )
347:         previous_voicing = tuple(sorted(voices))
348:         for offset in offsets[
349:             : max(1, round(resolved_decode.comping_density * len(offsets)))
350:         ]:
351:             ton = (beat_index * ticks_per_beat) + (
352:                 (ticks_per_beat // resolved_decode.subbeats_per_beat) * offset
353:             )
354:             for pitch in previous_voicing:
355:                 _append_event(
356:                     events,
357:                     ton=ton,
358:                     duration=ticks_per_beat // 2,
359:                     pitch=pitch,
360:                     velocity=_unit_to_velocity(tension, resolved_decode),
361:                     expression=_unit_to_expression(tension, resolved_decode),
362:                     track="comping",
363:                 )
364:     return _cleanup_events(events)
365: 
366: 
367: def generate_lead_events(
368:     path: Sequence[BeatState],
369:     *,
370:     decode_config: Optional[DecodeConfig] = None,
371:     vocabularies: Vocabularies,
372:     edo: int = 12,
373:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
374:     include_terminal_state: bool = False,
375: ) -> Tuple[NoteEvent, ...]:
376:     states = _decode_states(path, include_terminal_state=include_terminal_state)
377:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
378:     events: list[NoteEvent] = []
379:     prev_pitch: Optional[int] = None
380:     for beat_index, state in enumerate(states):
381:         tension = _tension_level(state, vocabularies)
382:         strong = state.beat_in_bar in _strong_beats(state, vocabularies)
383:         if not _should_emit(
384:             resolved_decode.lead_density, beat_index, tension, strong=strong
385:         ):
386:             continue
387:         head = _head_label(state, vocabularies)
388:         if head == "rest" and state.boundary_lvl == 0:
389:             continue
390:         head_pc = _head_pitch_class(state, vocabularies, edo)
391:         pitch = _nearest_pitch(
392:             prev_pitch, (head_pc,), resolved_decode.lead_register, edo
393:         )
394:         pitch = _clamp_leap(prev_pitch, pitch, resolved_decode.max_lead_leap_steps)
395:         ton = beat_index * ticks_per_beat
396:         duration = ticks_per_beat if state.boundary_lvl > 0 else ticks_per_beat // 2
397:         _append_event(
398:             events,
399:             ton=ton,
400:             duration=duration,
401:             pitch=pitch,
402:             velocity=_unit_to_velocity(tension, resolved_decode),
403:             expression=_unit_to_expression(tension, resolved_decode),
404:             track="lead",
405:         )
406:         prev_pitch = pitch
407:     return _cleanup_events(events)
408: 
409: 
410: def generate_drum_events(
411:     path: Sequence[BeatState],
412:     *,
413:     decode_config: Optional[DecodeConfig] = None,
414:     vocabularies: Vocabularies,
415:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
416:     include_terminal_state: bool = False,
417: ) -> Tuple[NoteEvent, ...]:
418:     states = _decode_states(path, include_terminal_state=include_terminal_state)
419:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
420:     events: list[NoteEvent] = []
421:     step_ticks = ticks_per_beat // resolved_decode.subbeats_per_beat
422:     for beat_index, state in enumerate(states):
423:         tension = _tension_level(state, vocabularies)
424:         strong = state.beat_in_bar in _strong_beats(state, vocabularies)
425:         if not _should_emit(
426:             resolved_decode.drum_density, beat_index, tension, strong=strong
427:         ):
428:             continue
429:         groove = _groove_token(state, vocabularies)
430:         offsets = _family_offsets(groove, resolved_decode.subbeats_per_beat)
431:         offset_count = max(1, round(resolved_decode.drum_density * len(offsets)))
432:         for offset in offsets[:offset_count]:
433:             ton = (beat_index * ticks_per_beat) + (offset * step_ticks)
434:             pitch = (
435:                 DRUM_PITCHES["kick"]
436:                 if strong and offset == 0
437:                 else DRUM_PITCHES["hat_closed"]
438:             )
439:             if offset == 0 and not strong:
440:                 pitch = DRUM_PITCHES["snare"]
441:             if state.boundary_lvl > 1 and offset == 0:
442:                 pitch = DRUM_PITCHES["kick"]
443:             _append_event(
444:                 events,
445:                 ton=ton,
446:                 duration=max(step_ticks // 2, 1),
447:                 pitch=pitch,
448:                 velocity=_unit_to_velocity(tension, resolved_decode),
449:                 expression=_unit_to_expression(tension, resolved_decode),
450:                 track="drums",
451:             )
452:     return _cleanup_events(events)
453: 
454: 
455: def decode_path_to_score(
456:     path: Sequence[BeatState],
457:     *,
458:     decode_config: Optional[DecodeConfig] = None,
459:     vocabularies: Vocabularies,
460:     edo: int = 12,
461:     ticks_per_beat: int = DEFAULT_TICKS_PER_BEAT,
462:     tempo_bpm: float = 120.0,
463:     include_terminal_state: bool = False,
464: ) -> Score:
465:     """Decode a BeatState path into a multi-track symbolic score."""
466:     states = _decode_states(path, include_terminal_state=include_terminal_state)
467:     resolved_decode = DecodeConfig() if decode_config is None else decode_config
468:     events = (
469:         list(
470:             generate_comping_events(
471:                 states,
472:                 decode_config=resolved_decode,
473:                 vocabularies=vocabularies,
474:                 edo=edo,
475:                 ticks_per_beat=ticks_per_beat,
476:                 include_terminal_state=True,
477:             )
478:         )
479:         + list(
480:             generate_bass_events(
481:                 states,
482:                 decode_config=resolved_decode,
483:                 vocabularies=vocabularies,
484:                 edo=edo,
485:                 ticks_per_beat=ticks_per_beat,
486:                 include_terminal_state=True,
487:             )
488:         )
489:         + list(
490:             generate_lead_events(
491:                 states,
492:                 decode_config=resolved_decode,
493:                 vocabularies=vocabularies,
494:                 edo=edo,
495:                 ticks_per_beat=ticks_per_beat,
496:                 include_terminal_state=True,
497:             )
498:         )
499:         + list(
500:             generate_drum_events(
501:                 states,
502:                 decode_config=resolved_decode,
503:                 vocabularies=vocabularies,
504:                 ticks_per_beat=ticks_per_beat,
505:                 include_terminal_state=True,
506:             )
507:         )
508:     )
509:     _logger.info(f"Decoded {len(events)} note events ({len(states)} beats)")
510:     return Score(
511:         note_events=_cleanup_events(events),
512:         ticks_per_beat=ticks_per_beat,
513:         tempo_bpm=tempo_bpm,
514:     )

(End of file - total 514 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 5.2s)

_Thinking:_

Now let me read the remaining files - render, app, and some test files.

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/render/midi_render.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/render/midi_render.py</path>
<type>file</type>
<content>
1: import mido
2: from dataclasses import dataclass
3: from typing import List, Tuple, Dict
4: 
5: from aimusic.theory.edo import EDO
6: from aimusic.core.config import MicrotonalRendering
7: 
8: @dataclass(frozen=True)
9: class SymbolicNote:
10:     """A renderer-agnostic representation of a musical note."""
11:     pitch_height: int
12:     start_time: float  
13:     end_time: float    
14:     velocity: int = 64  
15:     timbre: int | None = None      
16:     pressure: int | None = None    
17: 
18: def _allocate_channels(notes: List[SymbolicNote]) -> List[Tuple[SymbolicNote, int]]:
19:     """
20:     Allocates MIDI channels (1-15) for notes to support MPE-style polyphony.
21:     Channel 0 is reserved as the MPE master channel.
22:     Raises ValueError if more than 15 notes overlap simultaneously.
23:     """
24:     
25:     sorted_notes = sorted(notes, key=lambda n: n.start_time)
26:     
27:     allocated_notes = []
28:     channel_free_times: Dict[int, float] = {ch: 0.0 for ch in range(1, 16)}
29:     
30:     for note in sorted_notes:
31:         free_channels = [ch for ch, free_time in channel_free_times.items() if free_time <= note.start_time]
32:         
33:         # Explicit policy for MPE polyphony overflow.
34:         if not free_channels:
35:             raise ValueError(
36:                 f"MPE polyphony limit exceeded: Attempted to play > 15 overlapping notes "
37:                 f"at time {note.start_time}. No free channels available."
38:             )
39:             
40:         chosen_ch = free_channels[0]
41:         
42:         channel_free_times[chosen_ch] = note.end_time
43:         allocated_notes.append((note, chosen_ch))
44:         
45:     return allocated_notes
46: 
47: def render_midi(
48:     notes: List[SymbolicNote], 
49:     edo: EDO, 
50:     output_path: str, 
51:     ticks_per_beat: int = 480
52: ) -> None:
53:     """
54:     Renders a symbolic score into a deterministic MIDI file.
55:     Supports N-EDO tunings via MPE-style channel allocation and pitch bends.
56:     """
57:     
58:     if edo.config.microtonal_rendering_method == MicrotonalRendering.MTS:
59:         raise NotImplementedError(
60:             "MTS (MIDI Tuning Standard) rendering is currently deferred. "
61:             "Due to limited modern VST support, please use MicrotonalRendering.MPE."
62:         )
63: 
64:     allocated_notes = _allocate_channels(notes)
65: 
66:     events: List[Tuple[int, int, str, int, int, int]] = []
67:     
68:     # Set Pitch Bend Range via RPN for each channel (except master)
69:     pb_range = edo.config.pitch_bend_range
70:     unique_channels = set(ch for _, ch in allocated_notes)
71:     
72:     for ch in unique_channels:
73:         events.append((0, -4, 'control_change', 101, 0, ch))        # RPN MSB
74:         events.append((0, -3, 'control_change', 100, 0, ch))        # RPN LSB (Pitch Bend Sensitivity)
75:         events.append((0, -2, 'control_change', 6, pb_range, ch))   # Data MSB (Semitones)
76:         events.append((0, -1, 'control_change', 38, 0, ch))         # Data LSB (Cents)
77:     
78:     for note, channel in allocated_notes:
79:         midi_note, pitch_bend = edo.to_midi(note.pitch_height)
80:         start_tick = int(note.start_time * ticks_per_beat)
81:         end_tick = int(note.end_time * ticks_per_beat)
82:         
83:         events.append((end_tick, 0, 'note_off', midi_note, 0, channel))
84:         
85:         # Explicit pitchwheel reset to clear stale MPE detunes
86:         events.append((start_tick, 1, 'pitchwheel', pitch_bend, 0, channel))
87:             
88:         if note.timbre is not None:
89:             events.append((start_tick, 2, 'control_change', 74, note.timbre, channel))
90:             
91:         if note.pressure is not None:
92:             events.append((start_tick, 3, 'aftertouch', note.pressure, 0, channel))
93:         
94:         events.append((start_tick, 4, 'note_on', midi_note, note.velocity, channel))
95:         
96:     events.sort()
97:     
98:     mid = mido.MidiFile(ticks_per_beat=ticks_per_beat)
99:     track = mido.MidiTrack()
100:     mid.tracks.append(track)
101:     
102:     track_name = f"{edo.config.n}-EDO Export"
103:     track.append(mido.MetaMessage('track_name', name=track_name, time=0))
104:     track.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(120), time=0))
105:     
106:     current_tick = 0
107:     for abs_tick, _, msg_type, val1, val2, ch in events:
108:         delta_tick = abs_tick - current_tick
109:         
110:         if msg_type == 'pitchwheel':
111:             track.append(mido.Message('pitchwheel', pitch=val1, time=delta_tick, channel=ch))
112:         elif msg_type == 'control_change':
113:             track.append(mido.Message('control_change', control=val1, value=val2, time=delta_tick, channel=ch))
114:         elif msg_type == 'aftertouch':
115:             track.append(mido.Message('aftertouch', value=val1, time=delta_tick, channel=ch))
116:         else:
117:             track.append(mido.Message(msg_type, note=val1, velocity=val2, time=delta_tick, channel=ch))
118:             
119:         current_tick = abs_tick
120:         
121:     track.append(mido.MetaMessage('end_of_track', time=0))
122:     
123:     mid.save(output_path)
124: 
125: @dataclass(frozen=True)
126: class MidiSummary:
127:     """A statistical summary of a rendered MIDI file for quick inspection."""
128:     total_notes: int
129:     unique_channels: Tuple[int, ...]
130:     pitch_bend_events: int
131:     timbre_events: int
132:     pressure_events: int
133: 
134:     def print_report(self) -> None:
135:         """Prints a human-readable console report of the MIDI file."""
136:         print("\n=== MIDI Rendering Summary ===")
137:         print(f"Total Notes Played:   {self.total_notes}")
138:         print(f"Unique Channels Used: {len(self.unique_channels)} {self.unique_channels}")
139:         print(f"Pitch Bend Events:    {self.pitch_bend_events}")
140:         print(f"Timbre (CC74) Events: {self.timbre_events}")
141:         print(f"Pressure Events:      {self.pressure_events}")
142:         print("==============================\n")
143: 
144: def summarize_midi(filepath: str) -> MidiSummary:
145:     """Reads a .mid file from disk and tallies its expressive and structural contents."""
146:     mid = mido.MidiFile(filepath)
147:     
148:     note_count = 0
149:     channels = set()
150:     pb_count = 0
151:     timbre_count = 0
152:     pressure_count = 0
153:     
154:     for track in mid.tracks:
155:         for msg in track:
156:             if msg.type == 'note_on' and msg.velocity > 0:
157:                 note_count += 1
158:                 channels.add(msg.channel)
159:             elif msg.type == 'pitchwheel':
160:                 pb_count += 1
161:             elif msg.type == 'control_change' and msg.control == 74:
162:                 timbre_count += 1
163:             elif msg.type == 'aftertouch':
164:                 pressure_count += 1
165:                 
166:     return MidiSummary(
167:         total_notes=note_count,
168:         unique_channels=tuple(sorted(channels)),
169:         pitch_bend_events=pb_count,
170:         timbre_events=timbre_count,
171:         pressure_events=pressure_count
172:     )

(End of file - total 172 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app/main.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app/main.py</path>
<type>file</type>
<content>
1: from aimusic.core.config import EDOConfig, MicrotonalRendering
2: from aimusic.theory.edo import EDO
3: from aimusic.theory.tonal import TonalSystem
4: 
5: 
6: def main():
7:     """Demonstrates the use of the EDO formalization."""
8: 
9:     # 1. Configure and create a 12-EDO system
10:     print("--- 12-EDO System ---")
11:     config_12_edo = EDOConfig(n=12)
12:     edo_12 = EDO(config_12_edo)
13:     tonal_system_12 = TonalSystem(edo_12)
14: 
15:     print(f"Configuration: {config_12_edo}")
16:     print(f"EDO System: {edo_12}")
17:     print(f"Tonal System: {tonal_system_12}")
18: 
19:     # Demonstrate pitch calculations for 12-EDO
20:     pitch_height_c4 = 0  # Middle C
21:     pitch_height_g4 = 7  # G above Middle C
22:     pitch_height_c5 = 12  # C one octave higher
23: 
24:     print(f"Pitch height {pitch_height_c4} -> Pitch Class: {edo_12.pitch_class(pitch_height_c4)}")
25:     print(f"Pitch height {pitch_height_g4} -> Pitch Class: {edo_12.pitch_class(pitch_height_g4)}")
26:     print(f"Pitch height {pitch_height_c5} -> Pitch Class: {edo_12.pitch_class(pitch_height_c5)}")
27: 
28:     print(f"Pitch height {pitch_height_c4} -> MIDI: {edo_12.to_midi(pitch_height_c4)}")
29:     print(f"Pitch height {pitch_height_g4} -> MIDI: {edo_12.to_midi(pitch_height_g4)}")
30:     print(f"Pitch height {pitch_height_c5} -> MIDI: {edo_12.to_midi(pitch_height_c5)}")
31: 
32:     print("\n" + "=" * 20 + "\n")
33: 
34:     # 2. Configure and create a 19-EDO system
35:     print("--- 19-EDO System ---")
36:     config_19_edo = EDOConfig(n=19, microtonal_rendering_method=MicrotonalRendering.MPE)
37:     edo_19 = EDO(config_19_edo)
38:     tonal_system_19 = TonalSystem(edo_19)
39: 
40:     print(f"Configuration: {config_19_edo}")
41:     print(f"EDO System: {edo_19}")
42:     print(f"Tonal System: {tonal_system_19}")
43: 
44:     # Demonstrate pitch calculations for 19-EDO
45:     # In 19-EDO, a "perfect fifth" is 11 steps.
46:     pitch_height_c4_19 = 0
47:     pitch_height_g4_19 = 11
48:     pitch_height_c5_19 = 19
49: 
50:     print(f"Pitch height {pitch_height_c4_19} -> Pitch Class: {edo_19.pitch_class(pitch_height_c4_19)}")
51:     print(f"Pitch height {pitch_height_g4_19} -> Pitch Class: {edo_19.pitch_class(pitch_height_g4_19)}")
52:     print(f"Pitch height {pitch_height_c5_19} -> Pitch Class: {edo_19.pitch_class(pitch_height_c5_19)}")
53: 
54:     # Note how non-12-EDO pitches are mapped to MIDI note + pitch bend
55:     print(f"Pitch height {pitch_height_c4_19} -> MIDI: {edo_19.to_midi(pitch_height_c4_19)}")
56:     print(f"Pitch height {pitch_height_g4_19} -> MIDI: {edo_19.to_midi(pitch_height_g4_19)}")
57:     print(f"Pitch height {pitch_height_c5_19} -> MIDI: {edo_19.to_midi(pitch_height_c5_19)}")
58: 
59: 
60: if __name__ == "__main__":
61:     main()

(End of file - total 61 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app/cli.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/app/cli.py</path>
<type>file</type>
<content>
1: import argparse
2: import json
3: import sys
4: from pathlib import Path
5: 
6: from aimusic.core.config import EDOConfig
7: from aimusic.core.diagnostics import RunManifest
8: from aimusic.decode import decode_path_to_score
9: from aimusic.planning.plans import MethodARunConfig, run_method_a
10: from aimusic.render.midi_render import SymbolicNote, render_midi
11: from aimusic.theory.edo import EDO
12: 
13: 
14: def handle_generate(args: argparse.Namespace) -> None:
15:     """Handles the 'generate' CLI command."""
16:     print(f"Starting generation with seed: {args.seed}")
17:     result = run_method_a(MethodARunConfig(
18:         total_beats=args.beats, seed=args.seed, edo=args.edo,
19:     ))
20:     print(f"Pipeline: {len(result.path) - 1} beats, converged={result.sb_solution.trace.converged}")
21: 
22:     score = decode_path_to_score(result.path, vocabularies=result.vocabularies, edo=args.edo)
23:     print(f"Decoded: {len(score.note_events)} notes")
24: 
25:     out_dir = Path(args.out)
26:     out_dir.mkdir(parents=True, exist_ok=True)
27: 
28:     midi_path = out_dir / f"output_{args.seed}.mid"
29:     tpb = score.ticks_per_beat
30:     edo_obj = EDO(EDOConfig(n=args.edo))
31:     notes_out = []
32:     for n in score.note_events:
33:         h = n.h
34:         midi_note, _ = edo_obj.to_midi(h)
35:         while midi_note > 127:
36:             h -= args.edo
37:             midi_note, _ = edo_obj.to_midi(h)
38:         while midi_note < 0:
39:             h += args.edo
40:             midi_note, _ = edo_obj.to_midi(h)
41:         notes_out.append(SymbolicNote(h, n.ton / tpb, n.toff / tpb, int(n.v * 127)))
42:     render_midi(notes_out, edo_obj, str(midi_path))
43:     print(f"MIDI file saved to: {midi_path}")
44: 
45:     manifest = RunManifest(
46:         seed=args.seed,
47:         config_dump={"beats": args.beats, "edo": args.edo},
48:     )
49:     manifest_path = out_dir / f"{manifest.run_id}_manifest.json"
50:     with open(manifest_path, "w") as f:
51:         json.dump(manifest.to_dict(), f, indent=2)
52:         
53:     print(f"Run manifest saved to: {manifest_path}")
54:     print("Generation complete. use 'inspect' cli command to view diagnostics.")
55: 
56: def handle_inspect(args: argparse.Namespace) -> None:
57:     """Handles the 'inspect' CLI command."""
58:     manifest_path = Path(args.file)
59:     if not manifest_path.exists():
60:         print(f"Error: Could not find manifest at {args.file}")
61:         sys.exit(1)
62:         
63:     with open(manifest_path, "r") as f:
64:         data = json.load(f)
65:         
66:     print(f"\n=== Inspection Report for Run: {data.get('run_id')} ===")
67:     print(f"Generated on: {data.get('timestamp')}")
68:     print(f"Seed:         {data.get('seed')}")
69:     print(f"Config:       {json.dumps(data.get('config'), indent=2)}")
70:     print("=========================================================\n")
71: 
72: def main() -> None:
73:     parser = argparse.ArgumentParser(description="GTTM + SB Symbolic Music Generator")
74:     subparsers = parser.add_subparsers(dest="command", required=True)
75: 
76:     gen_parser = subparsers.add_parser("generate", help="Generate a new symbolic score")
77:     gen_parser.add_argument("--beats", type=int, default=64, help="Number of beats to generate")
78:     gen_parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducibility")
79:     gen_parser.add_argument("--edo", type=int, default=12, help="Equal division of the octave (e.g., 12, 19)")
80:     gen_parser.add_argument("--out", type=str, default="./outputs", help="Output directory")
81:     gen_parser.set_defaults(func=handle_generate)
82: 
83:     ins_parser = subparsers.add_parser("inspect", help="Inspect diagnostics from a previous run")
84:     ins_parser.add_argument("file", type=str, help="Path to the manifest JSON file")
85:     ins_parser.set_defaults(func=handle_inspect)
86: 
87:     
88:     exp_parser = subparsers.add_parser("export", help="Export a generated score to MIDI")
89:     exp_parser.add_argument("file", type=str, help="Path to the score data")
90:     
91:     exp_parser.set_defaults(func=lambda args: print("Export command placeholder invoked."))
92: 
93:     args = parser.parse_args()
94:     args.func(args)
95: 
96: if __name__ == "__main__":
97:     main()

(End of file - total 97 lines)
</content>
```

**Tool: read**

**Input:**
```json
{
  "filePath": "/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/diagnostics.py"
}
```

**Output:**
```
<path>/mnt/c/Users/kalfarm/.config/musicGeneration/aimusic/core/diagnostics.py</path>
<type>file</type>
<content>
1: import time
2: import uuid
3: from dataclasses import dataclass, field
4: from typing import Any, Dict
5: 
6: @dataclass(frozen=True)
7: class RunManifest:
8:     """Captures all parameters required to perfectly reproduce a generation run."""
9:     seed: int
10:     config_dump: Dict[str, Any]
11:     run_id: str = field(default_factory=lambda: str(uuid.uuid4()))
12:     timestamp: float = field(default_factory=time.time)
13:     version: str = "0.1.0"
14: 
15:     def to_dict(self) -> Dict[str, Any]:
16:         """Converts the manifest to a JSON-serializable dictionary."""
17:         return {
18:             "run_id": self.run_id,
19:             "timestamp": self.timestamp,
20:             "version": self.version,
21:             "seed": self.seed,
22:             "config": self.config_dump,
23:         }

(End of file - total 23 lines)
</content>
```

---

## Assistant (Build · DeepSeek V4 Flash Free · 38.4s)

_Thinking:_

Now I have a comprehensive understanding of the entire project. Let me present a detailed analysis from scratch.

Here is a complete analysis of this project from first principles:

---

## WHAT IS THIS PROJECT?

This is a **symbolic music generation system** — it generates MIDI music algorithmically without any trained neural network. It combines two mathematical frameworks:

1. **GTTM (Generative Theory of Tonal Music)** — a music-theoretic model that defines rules for what makes music "structurally good" (meter, harmony, cadences, phrasing)
2. **Schrödinger Bridge (SB)** — a statistical inference method that finds the most likely path between a starting musical state and an ending musical state

The output is a **MIDI file** (drums, bass, comping chords, lead melody).

---

## PROJECT STRUCTURE

```
musicGeneration/
├── aimusic/                    # Main Python package
│   ├── __init__.py             # Package init, sets up logging
│   ├── decode.py               # BeatState path → multi-track Score (drums, bass, comping, lead)
│   ├── app/                    # Application entrypoints
│   │   ├── main.py             # Simple EDO demo
│   │   └── cli.py              # CLI: `generate`, `inspect`, `export`
│   ├── core/                   # Shared foundation
│   │   ├── config.py           # All immutable config dataclasses
│   │   ├── core_types.py       # Core types: BeatState, NoteEvent, Score, Layer, Edge, EndpointDistribution
│   │   ├── diagnostics.py      # RunManifest for reproducible runs
│   │   ├── rng.py              # Deterministic RNG (SplitMix64-based)
│   │   └── vocab.py            # Token vocabularies (meters, chords, keys, grooves, roles, heads)
│   ├── planning/               # The "brain" of the system
│   │   ├── candidates.py       # Hard gating rules + state proposal functions
│   │   ├── graph.py            # Sparse layered graph construction
│   │   ├── plans.py            # Method A orchestration (end-to-end)
│   │   └── sb.py               # Schrödinger Bridge solver + MAP/sampling
│   ├── render/
│   │   └── midi_render.py      # MIDI file export (12-EDO and microtonal MPE)
│   ├── scoring/
│   │   ├── gttm_features.py    # GTTM feature functions (meter, harmony, grouping, roles, heads, grooves)
│   │   ├── priors.py           # Prior interfaces, NullPrior, NeuralPrior placeholder
│   │   └── rhythm_features.py  # Legacy compatibility wrappers
│   └── theory/
│       ├── edo.py              # EDO pitch math (pitch classes, MIDI conversion)
│       └── tonal.py            # Chord templates, tonal distance, Lerdahl's Tonal Pitch Space
├── tests/                      # pytest suite
├── notebooks/                  # Jupyter notebooks
├── outputs/                    # Generated MIDI output
├── wheels/                     # Design documents (PDFs, plans)
├── pyproject.toml              # Package metadata
└── requirements.txt            # Dependencies: numpy, mido, pytest, flake8, mypy
```

---

## PIPELINE (HOW IT WORKS STEP BY STEP)

```
Config + Vocabularies
       ↓
  Method A Plan ───→ Generate start/end endpoint distributions
       ↓
  Build Sparse Layered Graph ───→ Propose legal BeatState candidates at each time step
       ↓
  Score Edges ───→ Combine GTTM energy + Prior log-probability
       ↓
  Solve Schrödinger Bridge ───→ Iterative forward-backward scaling (log-space)
       ↓
  Extract Path ───→ MAP (most likely) or Sample from the bridge
       ↓
  Decode Path ───→ Generate drums, bass, comping, lead NoteEvents
       ↓
  Render to MIDI ───→ Write .mid file
```

---

## CORE CONCEPTS EXPLAINED

### 1. BeatState (the central data object)
Each beat of music is represented by an 8-tuple of token IDs:

| Field | Meaning | Example |
|---|---|---|
| `meter_id` | Time signature | 0 = "4/4", 1 = "5/4" |
| `beat_in_bar` | Which beat (0-indexed) | 0, 1, 2, 3 |
| `boundary_lvl` | Phrase/section boundary | 0 = none, 1 = local, 2 = phrase, 3 = section |
| `key_id` | Tonal key | 0 = C, 5 = F, 7 = G |
| `chord_id` | Chord (root + quality) | 0 = Cmaj, 1 = Cmin, ... |
| `role_id` | Harmonic function | 0 = hold, 1 = prep, 2 = change, 3 = cad |
| `head_id` | Melodic anchor | 0 = rest, 1 = root, 2 = third, 3 = fifth, ... |
| `groove_id` | Rhythmic feel | straight_8ths, swing_8ths, syncopated_16ths |

### 2. Config (`aimusic/core/config.py`)
Frozen dataclasses that control everything:
- **`EDOConfig`**: N (e.g. 12 or 19), microtonal rendering method
- **`StyleConfig`**: Allowed meters, groove families, register ranges, chord/key vocabulary size
- **`PriorWeights`**: How much each GTTM feature family weighs + lambda_data vs lambda_gttm
- **`SBConfig`**: Horizon length, K_max (layer cap), D_max (outdegree cap), iterations, temperature
- **`PlanConfig`**: Method A/B, sectioning strategy, endpoint selection temperature
- **`DecodeConfig`**: Track densities, register ranges, tension→velocity mapping

### 3. Vocabulary (`aimusic/core/vocab.py`)
Every dimension of BeatState has a `TokenVocabulary` — an immutable mapping from int IDs to labeled tokens:
- Meters: "4/4", "3/4", "5/4", "7/4"
- Beat positions: beat_1 through beat_N
- Boundaries: none, local, phrase, section
- Keys: C, C#, D, ... (or pc_0, pc_1 for non-12-EDO)
- Chords: 48 combinations (12 roots × 4 qualities: maj, min, 7, dim)
- Roles: hold, prep, change, cad
- Heads: rest, root, third, fifth, seventh, extension, upper_approach, lower_approach
- Grooves: straight_8ths, straight_16ths, swing_8ths, syncopated_8ths, syncopated_16ths

### 4. EDO & Tonal Theory (`aimusic/theory/`)
- **`EDO` class**: Converts pitch heights to MIDI note + pitch bend. For 12-EDO it's a direct mapping. For 19-EDO (or any N), it uses MPE pitch bends.
- **`tonal.py`**: Defines chord templates (scaled from 12-EDO semitones to any EDO), functional classification (dominant, tonic, etc.), and Lerdahl's Tonal Pitch Space distance metric.

### 5. GTTM Scoring (`aimusic/scoring/gttm_features.py`)
18 feature functions grouped into 6 families:

| Family | Features |
|---|---|
| **meter** | meter_stability, beat_position_validity, boundary_placement, strong_beat_bias |
| **grouping** | grouping_onset, grouping_boundary_resolution, grouping_downbeat_alignment |
| **harmonic** | key_proximity, key_neighbor, chord_proximity, cadential_motion |
| **prolongational_role** | role_meter_alignment, role_transition |
| **melodic_head** | head_anchor, head_resolution |
| **groove** | groove_continuity, groove_boundary_change |

Each feature returns a float score. The total GTTM energy is `E_gttm = -(sum of weighted features)`.

### 6. Candidates (`aimusic/planning/candidates.py`)
Hard constraint rules that prevent illegal transitions:
- Meter can only change at phrase boundaries on downbeats
- Beat positions must advance contiguously
- Roles follow legal progressions (hold→prep→change→cad→hold)
- Groove family changes require boundaries
- Cadences require strong beats and boundaries
- Approach heads (upper_approach, lower_approach) cannot be on strong beats
- Seventh head requires dominant quality chord

The `_candidate_generator` yields possible next states (lazily), and `get_valid_next_states` collects up to `D_max` legal ones.

### 7. Sparse Graph (`aimusic/planning/graph.py`)
Builds a layered graph where:
- Each layer = candidate BeatStates at time t
- Edges = legal transitions scored as: `w = lambda_data * log p_data - lambda_gttm * E_gttm`
- Pruning: keeps top K_max per layer, top D_max edges per source, endpoint-aware heuristic pruning

### 8. Schrödinger Bridge (`aimusic/planning/sb.py`)
The solver iterates forward-backward in log-space:
```
Initialize log_piT
For each iteration:
  Backward: φ_t(s) = logsumexp_{s'→s}(K(s,s') + φ_{t+1}(s'))
  Forward:  ψ_t(s) = logsumexp_{s→s'}(K(s,s') + ψ_{t-1}(s'))
  Update terminal with piT constraint
Check convergence (max_delta < tolerance)
```

Outputs a `SolvedBridge` with conditioned transition probabilities. From this you can:
- **MAP path**: Viterbi-style dynamic programming for the most likely state sequence
- **Sampled path**: Forward sampling using categorical draws

### 9. Decoder (`aimusic/decode.py`)
Converts a BeatState path into 4 tracks of `NoteEvent`s:
- **Bass**: Root/fifth approach tones, register-controlled, density-gated
- **Comping**: Chord voicings from pitch-class sets, voice-led, sub-beat grid from groove
- **Lead**: Melody from head tokens, chord-tone anchored, leap-clamped
- **Drums**: Kick/snare/hat from groove family offsets, boundary-sensitive

### 10. MIDI Render (`aimusic/render/midi_render.py`)
Converts `NoteEvent`s to `.mid` files using `mido`:
- MPE-style channel allocation for microtonal pitch bends
- RPN pitch-bend range setup
- Timbre (CC74) and aftertouch for expression

### 11. CLI (`aimusic/app/cli.py`)
```bash
python -m aimusic.app.cli generate --beats 64 --seed 42 --edo 12 --out ./outputs
python -m aimusic.app.cli inspect ./outputs/<run_id>_manifest.json
```

---

## CURRENT IMPLEMENTATION STATUS (from epics_and_phases.md)

Based on the checklist in both the README and the EPICs document:
- ✅ EPIC 1 (Core Domain Model) — complete
- ✅ EPIC 2 (GTTM Energy Library) — complete
- ✅ EPIC 3 (Prior Interfaces) — complete (NullPrior + NeuralPrior placeholder)
- ✅ EPIC 4 (Candidate Generation & Graph) — complete
- ✅ EPIC 5 (SB Solver) — complete
- ✅ EPIC 6 (Method A Orchestration) — complete
- ✅ EPIC 7 (Decoder) — complete
- ❌ EPIC 8 (MIDI Rendering) — **partial**: 12-EDO works, 19-EDO MPE needs testing
- ❌ EPIC 9 (CLI, Diagnostics, Evaluation) — **partial**: CLI exists, diagnostics basic
- ❌ EPIC 10 (Long-Form, Method B, Neural Prior) — not started

---

## HOW TO USE YOUR VENV

```bash
# Your existing venv is at ~/venvwsl
source ~/venvwsl/bin/activate

# Install dependencies
cd /mnt/c/Users/kalfarm/.config/musicGeneration
pip install -r requirements.txt

# Run tests
pytest

# Generate music!
python -m aimusic.app.cli generate --beats 64 --seed 42 --edo 12 --out ./outputs
```

---

## NAVIGATING THE CODE (clickable references)

| What you want | File |
|---|---|
| All configuration options | `aimusic/core/config.py:122-378` |
| BeatState definition | `aimusic/core/core_types.py:48-147` |
| Token vocabularies | `aimusic/core/vocab.py:1-416` |
| GTTM feature functions | `aimusic/scoring/gttm_features.py:663-709` |
| Candidate generation (hard rules) | `aimusic/planning/candidates.py:202-338` |
| Graph building with pruning | `aimusic/planning/graph.py:255-459` |
| Method A orchestration | `aimusic/planning/plans.py:529-617` |
| SB solver | `aimusic/planning/sb.py:950-1049` |
| Path sampling from bridge | `aimusic/planning/sb.py:1102-1158` |
| MAP extraction | `aimusic/planning/sb.py:808-880` |
| Decoder (drums/bass/comping/lead) | `aimusic/decode.py:455-514` |
| MIDI rendering | `aimusic/render/midi_render.py:47-123` |
| CLI entry point | `aimusic/app/cli.py:72-97` |
| EDO pitch math | `aimusic/theory/edo.py:5-68` |
| Tonal distances / chord templates | `aimusic/theory/tonal.py:92-123, 198-275` |
| Test suite | `tests/` directory |

Would you like me to walk through any specific part in more detail?

---

