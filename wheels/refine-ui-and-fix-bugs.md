# UI Refinement & Bug Fixes

## Overview

Refactored the Gradio-based web UI (`ui.py`) for the AIMusic symbolic music generation system. The goal was a cleaner, single-page layout with no scrolling, better input organization, and improved output presentation.

## Layout Changes

### Before
- Single left column held all 18 config inputs stacked vertically
- Right column showed outputs (status, dashboard, downloads, analysis)
- Long scroll required to see all inputs

### After
- **Two-column main layout** with `fill_height=True` to fill the viewport
- **Left column** (`scale=0`, minimum width): main config inputs
  - seed, beats, edo, meter, groove-family, tempo-bpm
  - pitch-bend-range, rendering-method
- **Right column** (`scale=2`, fills remaining space):
  - **Overflow row** split into two sub-columns:
    - Tracks config (narrow): bass program, comping program, lead program, drum track
    - Density sliders (wider): drum, bass, comping, lead densities, plus sample-path checkbox
  - Generate button
  - Dashboard (HTML audio player with inline visualization)
  - **Analysis row** (3 columns, visible only on success):
    - Summary: tempo, meter, duration
    - Table: per-track note counts
    - Downloads: MIDI, score JSON, manifest JSON (stacked vertically)

### Key Layout Decisions
- Config inputs stay compact via CSS: minimal gaps (2px), small labels (11px), no wasted spacing
- Per-density borders (subtle `#374151` rounded boxes) for visual grouping
- Outer column borders removed — soft `#374151` borders used only where needed
- Analysis section hidden until generation succeeds; error messages shown in status area instead

## Styling
- Custom CSS injected via `gr.Blocks(css=...)`:
  - `.block` padding minimized
  - `.form`, `.wrap` gaps tightened
  - Label font-size: 11px
  - Density sliders: compact 3px height, individual bordered boxes
  - Number inputs: compact padding

## Output Improvements
- Dashboard grid: notes column widened to `2fr` (time/chord at `1fr`)
- Status message simplified (removed verbose UUID-based text)
- Score analysis split into two markdown components (summary + table)
- Downloads stacked vertically instead of horizontally for cleaner layout

---

# Critical Errors — Deep Analysis

## Issue 1: MTS Rendering Method — Hard Crash `NotImplementedError`

### What happens
User selects "MTS" in the rendering-method dropdown → clicks Generate → **crashes**.

### Step-by-step trace

1. **UI dropdown** (`ui.py:878-882`) lists both `MPE` and `MTS` from the `MicrotonalRendering` enum → user picks "MTS"
2. **`_normalize_inputs`** (`ui.py:166-170`) validates that "MTS" is in `MicrotonalRendering.__members__` → passes
3. **`_generate_artifacts`** (`ui.py:276`) converts the string back: `MicrotonalRendering["MTS"]` → `MicrotonalRendering.MTS`
4. **`render_midi`** (`aimusic/render/midi_render.py:421-425`) has this explicit guard:
   ```python
   if edo.config.microtonal_rendering_method == MicrotonalRendering.MTS:
       raise NotImplementedError(
           "MTS (MIDI Tuning Standard) rendering is currently deferred. "
           "Due to limited modern VST support, please use MicrotonalRendering.MPE."
       )
   ```
5. **All generated work is lost** — the `Score` object was already created, the `BeatState` path was decoded, the graph and SB were fully computed, but the MIDI file is never written.

### Why the MTS code is a placeholder
- `aimusic/theory/edo.py:41-47` has MTS code that rounds to nearest 12-EDO note — incorrect for non-12 EDOs
- No actual MTS SysEx tuning-table messages are implemented
- MTS requires sending a MIDI Tuning Standard bulk dump (SysEx) to define custom tuning per-channel, which modern DAWs/VSTs often ignore

### Root cause
MTS was registered as a valid `MicrotonalRendering` enum member but the implementation was never completed. The UI exposes it to users without a guard.

### Fix needed
Either (a) remove MTS from the UI dropdown choices until implemented, or (b) implement MTS rendering with proper SysEx tuning tables.

| File | Line | Problem |
|------|------|---------|
| `midi_render.py` | 421-425 | Hard `NotImplementedError` crash |
| `edo.py` | 41-47 | Placeholder MTS code (incorrect rounding) |
| `ui.py` | 878-882 | Exposes MTS as valid choice |

---

## Issue 2: EDO > 12 — Wrong Tonal Space in Candidate Generation

### What happens
When user sets EDO to a non-12 value (e.g., 19), the candidate generation uses 12-EDO tonal relationships instead of the user's EDO. Graph edges are scored with wrong tonal distances.

### Step-by-step trace

1. User sets `edo=19` in UI → `MethodARunConfig(edo=19)` in `_generate_artifacts` (`ui.py:229`)
2. `run_method_a` (`aimusic/planning/plans.py:539`) passes `edo=19` to `build_sparse_graph`
3. **Graph building** (`graph.py:284`) correctly resolves EDO to 19:
   ```python
   resolved_edo = _edo_size(resolved_vocabs) if edo is None else edo  # = 19
   ```
4. **Candidate generation** (`candidates.py:51-52`) defines its own `_edo_size`:
   ```python
   def _edo_size(vocabularies: Vocabularies) -> int:
       return len(vocabularies.keys)  # returns 12 — the key cardinality!
   ```
5. **`propose_key_ids`** (`candidates.py:398`) and **`propose_chord_ids`** (`candidates.py:421`) call this:
   ```python
   edo = _edo_size(vocabularies)  # = 12, NOT 19
   ```
6. **`nearest_roots`** (`theory/tonal.py:162-196`) is called with EDO=12, computing circle-of-fifths step as `get_fifth_steps(12) = 7` instead of `get_fifth_steps(19) = 11`

### Why it matters (music theory)
In 12-EDO: step along circle of fifths = 7 semitones (perfect fifth = 700 cents)
In 19-EDO: step along circle of fifths = 11 steps (perfect fifth ≈ 694.7 cents)

The circle of fifths has **different topology** in different EDOs:
- 12-EDO: 12 keys, fifth = 7 steps, circle closes after 12 steps
- 19-EDO: 19 keys, fifth = 11 steps, circle closes after 19 steps

Using 12-EDO tonal distances for 19-EDO means:
- Key relationships are computed incorrectly
- `nearest_roots` returns wrong "nearby" roots
- Chord transitions prefer wrong targets
- The entire graph topology is based on wrong music theory

### Root cause
`candidates.py` defines `_edo_size` as `len(vocabularies.keys)` — which is the key vocabulary cardinality (12 by default), **not** the actual EDO. The graph builder correctly passes `edo` from the run config, but the candidate generator ignores it and derives EDO from vocabulary size.

### Math: The `_edo_size` bug
```
candidates.py:51-52:
    def _edo_size(vocabularies):
        return len(vocabularies.keys)   # = 12 always (key count)

Should be passed from run_config.edo (= 19)
```

### Modules affected vs. unaffected
| Module | EDO source | For EDO=19 | Correct? |
|--------|-----------|------------|----------|
| `candidates.py` | `len(keys)` | 12 | **WRONG** |
| `graph.py` | explicit param | 19 | OK |
| `gttm_features.py` | explicit param | 19 | OK |
| `decode.py` | explicit param | 19 | OK |
| `plans.py` | `run_config.edo` | 19 | OK |
| `tonal.py` | explicit param | 19 | OK |

| File | Line | Problem |
|------|------|---------|
| `candidates.py` | 51-52 | `_edo_size` returns vocab key count, not actual EDO |
| `candidates.py` | 398 | `propose_key_ids` calls `nearest_roots(key, 12)` instead of `(key, 19)` |
| `candidates.py` | 421 | `propose_chord_ids` same wrong EDO |

---

## Issue 3: Strong Beat Definitions — Two Competing Systems

### What happens
For meters like 5/4 and 7/4, the candidate constraint system and the note decoder disagree on which beats are "strong." This causes structural boundaries to be placed differently from drum accents.

### Two independent systems

**System A: `is_strong_beat`** (`aimusic/scoring/gttm_features.py:175-180`) — used by candidate constraints
```python
def is_strong_beat(beat_in_bar, beats_per_bar_value):
    if beat_in_bar == 0: return True
    if beats_per_bar_value % 2 == 0 and beat_in_bar == (beats_per_bar_value // 2):
        return True  # only for EVEN-length bars
    return False
```

**System B: `_strong_beats_for_meter`** (`aimusic/core/vocab.py:75-82`) — stored in `MeterToken.strong_beats`, used by decoder
```python
if beats_per_bar == 4: return (0, 2)
if beats_per_bar == 5: return (0, 3)
if beats_per_bar == 7: return (0, 4)
return (0,)  # fallback
```

### Disagreement matrix

| Meter | System A (`is_strong_beat`) | System B (`_strong_beats_for_meter`) | Match? |
|-------|---------------------------|--------------------------------------|--------|
| 4/4 | {0, 2} | (0, 2) | ✓ Yes |
| 3/4 | {0} | (0) | ✓ Yes |
| 5/4 | {0} | (0, 3) | **✗ No** — beat 3 not recognized as strong |
| 7/4 | {0} | (0, 4) | **✗ No** — beat 4 not recognized as strong |

### Why it matters
- **Candidate constraints** use System A: boundaries, cadences, and role changes are filtered based on "is this a strong beat?"
- **Decoder note generation** uses System B (via `MeterToken.strong_beats`): drum accents and bass emphasis are placed on beats defined as strong by the vocabulary

For 5/4 music:
- The constraint system says "beat 3 is weak" → no section boundaries, no cadences, no role changes on beat 3
- The decoder says "beat 3 is strong" → places kick drum and bass accents on beat 3
- Result: **accented drum hits on beat 3 without any structural event** — musically inconsistent

### Root cause
`is_strong_beat` in `gttm_features.py` uses a generic mathematical formula (beat 0 + mid-bar for even meters), which is a simplification of music theory. The vocabulary (`_strong_beats_for_meter`) has correct per-meter strong beat definitions but these are never consulted during candidate filtering.

| File | Line | Problem |
|------|------|---------|
| `gttm_features.py` | 175-180 | Generic formula misses strong beats for odd meters |
| `candidates.py` | 357 | Calls `is_strong_beat` instead of querying `MeterToken.strong_beats` |
| `vocab.py` | 75-82 | Correct data exists but is unused by constraints |

---

## Issue 4: Meter Denominator Silently Discarded

### What happens
The user selects meter "6/8" or "3/8". The denominator is parsed and then thrown away.

### Code trace
`aimusic/core/vocab.py:264-267`:
```python
def _build_meter_vocabulary(meter_signatures):
    meter_tokens = []
    for meter_id, signature in enumerate(meter_signatures):
        beats_per_bar, _ = _parse_meter_signature(signature)
        #                        ^ denominator discarded here
```

The denominator (8 in "6/8") determines: beat subdivision (compound vs simple meter), default tempo unit, and metric feel. In 6/8, the beat unit is the dotted quarter, not the quarter note. By discarding the denominator, all meters are treated as simple meters with quarter-note beats.

### Root cause
`MeterToken` stores `beats_per_bar` (the numerator) but has no field for `beat_unit` or `denominator`. The dataclass needs extending.

```python
# vocab.py:56-59
@dataclass(frozen=True)
class MeterToken:
    beats_per_bar: int
    strong_beats: Tuple[int, ...]
    # MISSING: beat_unit: int  (e.g., 4 for quarter, 8 for eighth)
```

| File | Line | Problem |
|------|------|---------|
| `vocab.py` | 267 | Denominator from "N/M" is parsed but assigned to `_` and discarded |
| `vocab.py` | 56-59 | `MeterToken` has no `beat_unit` field |

---

## Issue 5: Windows WAV Conversion — Hardcoded Linux SoundFont Path

### What happens
On Windows, even if FluidSynth is installed, the WAV conversion always falls through to the low-quality built-in synth.

### Code trace
`ui.py:30-31`:
```python
SOUNDFONT_PATH = Path("/usr/share/sounds/sf2/FluidR3_GM.sf2")
```

This path never exists on Windows. The check at `ui.py:442`:
```python
if fluidsynth is not None and SOUNDFONT_PATH.exists():  # always False on Windows
```

Cascade:
1. fluidsynth + `/usr/share/sounds/sf2/` → path doesn't exist → skip
2. timidity → likely not installed → skip
3. Built-in preview synth → always used on Windows

The built-in synth uses:
- 22050 Hz sample rate (half of CD quality)
- Simple sine waves (kick: 58 Hz sine + exponential decay; snare: noise + 180 Hz sine; hats: 2300 Hz × 3100 Hz ring modulation)
- No General MIDI soundfont instruments
- Result: sounds like a cheap toy synth, not realistic instruments

| File | Line | Problem |
|------|------|---------|
| `ui.py` | 31 | Hardcoded Linux path `/usr/share/sounds/sf2/` |
| `ui.py` | 442 | `SOUNDFONT_PATH.exists()` always False on Windows |
| `ui.py` | 472-476 | Falls through to low-quality 22050 Hz sine-wave synth |

---

## Issue 6: `MeterToken.strong_beats` Data Is Unused by Constraints

### What happens
`MeterToken` objects carry correct per-meter strong beat definitions (e.g., `MeterToken(beats_per_bar=5, strong_beats=(0,3))`), but the candidate constraint functions never query this field. Instead they call the generic `is_strong_beat` function.

### Code evidence
`candidates.py:354-357`:
```python
# This calls the generic function:
is_strong = is_strong_beat(candidate.beat_in_bar, beats_per_bar)
# Instead of querying the MeterToken:
# meter_token = vocabularies.meters.token_for_id(candidate.meter_id)
# is_strong = candidate.beat_in_bar in meter_token.strong_beats
```

The same pattern repeats in `gttm_features.py` for scoring — the `is_strong_beat` function is called with raw `beats_per_bar` instead of looking up the `MeterToken.strong_beats` tuple.

| File | Line | Problem |
|------|------|---------|
| `candidates.py` | 357 | Uses generic `is_strong_beat` instead of `MeterToken.strong_beats` |
| `candidates.py` | 237, 281, 302 | Same pattern — `is_strong_beat` called without meter context |

---

## Issue 7: `propose_key_ids` Returns Wrong EDO Scope

### What happens
When proposing key changes, `nearest_roots` is called with EDO=12 even when the user selected EDO=19. This means the set of "nearby keys" is computed using 12-EDO circle-of-fifths topology instead of 19-EDO topology.

### Why the math differs
- **12-EDO circle of fifths**: 12 positions, step = 7 semitones, generating all 12 chromatic pitches
- **19-EDO circle of fifths**: 19 positions, step = 11 steps, generating all 19 chromatic pitches

`tonal_distance` (`tonal.py:198-220`) computes the shortest distance along the circle of fifths:
```python
def tonal_distance(pc1, pc2, edo):
    step = get_fifth_steps(edo)  # 7 for 12-EDO, 11 for 19-EDO
```

With wrong EDO=12, `step=7`, `nearest_roots` computes the closest root along the 12-EDO circle, proposing only 2 nearby keys (e.g., C→G, C→F). With correct EDO=19, `step=11`, the circle has 19 positions and the nearest keys are different (e.g., in 19-EDO, the fifth is 11 steps, not 7).

| File | Line | Problem |
|------|------|---------|
| `candidates.py` | 51-52 | `_edo_size` = 12 instead of actual EDO |
| `candidates.py` | 398-404 | `nearest_roots(key, 12, limit=2)` should be `(key, 19, limit=2)` |
| `tonal.py` | 162-196 | `nearest_roots` computes circle-of-fifths distances using `get_fifth_steps(edo)` — correct function, but called with wrong EDO |

---

## Solutions

### Fix #1 — MTS Rendering via MIDI Tuning Standard SysEx

**Problem**: Selecting "MTS" in the rendering-method dropdown caused a hard `NotImplementedError` crash. All computation (graph, SB, decode) completed successfully, but the MIDI renderer refused to write the file.

**What MIDI Tuning Standard (MTS) is**: MTS is a MIDI specification (MMA/AMEI RP-024) that allows a synthesizer to retune its internal pitch mapping via a System Exclusive (SysEx) message. Instead of sending per-note pitch bends like MPE, MTS sends a single "Bulk Tuning Dump" at the start of the file that redefines the frequency of every MIDI note number (0–127). After receiving the dump, the synthesizer plays standard MIDI note_on/note_off messages at the retuned frequencies.

**How the fix works**:

1. **`aimusic/theory/edo.py`** — Updated `EDO.to_midi()` for MTS mode
   - Previously returned placeholder rounding that was incorrect
   - Now computes the nearest 12-EDO MIDI note and returns `pitch_bend = 0`
   - Rationale: with MTS, pitch deviation is handled globally by the tuning table, not per-note

2. **`aimusic/render/midi_render.py`** — Added `_mts_tuning_sysex()` function
   - Builds a proper **MTS Bulk Tuning Dump** SysEx message per the MMA specification
   - Format: `F0 7E 7F 08 01 <bank> <16-byte-name> <128 × [note, detune_hi, detune_lo]> <checksum> F7`
   - For each MIDI note `m` (0–127), computes:
     - `edo_step = round((m - base) * N / 12)` — closest EDO step
     - `exact_semitones = base + edo_step * 12.0 / N` — exact pitch in semitones
     - `cents_dev = (exact_semitones - m) * 100.0` — deviation from standard 12-EDO
     - `detune = 8192 + round(cents_dev * 8192 / 100)` — 14-bit MTS detune value
     - `detune_hi = (detune >> 7) & 0x7F`, `detune_lo = detune & 0x7F`
   - **Checksum**: `(128 - (Σ data_bytes mod 128)) mod 128` per the MTS spec
   - The SysEx is placed in the conductor track at time 0, before any note events

3. **Channel allocation** — MTS uses one channel per track (like 12-EDO)
   - MPE requires channel pooling because each note needs its own pitch bend
   - MTS tuning is global, so all notes on a track share one channel
   - Modified `_allocate_score_track_channels()` to use simple allocation when `rendering_method == MTS`

4. **Removed the `NotImplementedError` guard**
   - `render_midi()` now routes MTS through the same pipeline as MPE
   - For MTS, the conductor track gets the SysEx tuning dump instead of MPE pitch-bend-range setup events

5. **Updated test** (`tests/test_midi_render.py`)
   - Old test: `test_mts_rendering_is_deferred` asserted that `NotImplementedError` was raised
   - New test: `test_mts_rendering_produces_sysex_and_notes` verifies that:
     - The MIDI file contains at least one SysEx message (the tuning dump)
     - Note-on events are present and map to the correct MIDI note
   - All 216 tests pass after the fix

**Files changed**:
- `aimusic/theory/edo.py` — MTS note mapping
- `aimusic/render/midi_render.py` — MTS SysEx builder, channel allocation, conductor track
- `tests/test_midi_render.py` — Updated test to verify MTS output

**Limitations** (documented for transparency):
- MTS only works with synthesizers that support the MIDI Tuning Standard (e.g., FluidSynth, some hardware synths). Many modern DAWs and VSTs ignore MTS SysEx.
- For EDOs where multiple EDO steps round to the same MIDI note (e.g., 19-EDO: steps 1 and 2 both round to MIDI note 1), the MTS table can only assign one frequency. The second EDO step will play at a slightly wrong pitch. This is a fundamental limitation of MTS (128 tunings for potentially more than 12 distinct pitches per octave).
- MPE remains the recommended method for EDOs > 12 because it handles per-note pitch independently without collisions.

**Commit messages**:
```
feat: implement MTS rendering via MIDI Tuning Standard SysEx
test: update MTS test to verify SysEx output instead of NotImplementedError
```

---

### Fix #2 — EDO > 12: Wrong Tonal Space in Candidate Generation (Two-Part Fix)

**Part A: Threading actual EDO through candidate generation**

**Problem**: When user selected EDO=19, the graph builder correctly used EDO=19 for scoring and edge weights, but the **candidate generator** internally derived EDO from `len(vocabularies.keys)` — which was always 12. This meant `propose_key_ids` and `propose_chord_ids` computed tonal distances using 12-EDO circle-of-fifths topology (step=7) instead of 19-EDO topology (step=11).

**Why the math matters**:
- 12-EDO circle of fifths: step = `round(7 × 12 / 12) = 7` semitones (700¢)
- 19-EDO circle of fifths: step = `round(7 × 19 / 12) = 11` steps (~694.7¢)
- `nearest_roots` traverses the circle to find "nearby" keys. With wrong step=7 on a 19-note circle, the algorithm skips valid nearby keys and proposes musically unrelated ones.

**Fix**: Added `edo: Optional[int] = None` parameter to `propose_key_ids`, `propose_chord_ids`, `_candidate_generator`, and `get_valid_next_states`. The `graph.py:build_sparse_graph` function now passes its `resolved_edo` (from the run config) through the entire candidate chain.

**Files changed**:
- `aimusic/planning/candidates.py` — `propose_key_ids`, `propose_chord_ids`, `_candidate_generator`, `get_valid_next_states`
- `aimusic/planning/graph.py` — passes `resolved_edo` into `get_valid_next_states`

**Part B: Scaling vocabulary to match EDO**

**Problem discovered after Part A**: Even with correct tonal distances, the system still only knew 12 pitch classes because `StyleConfig.key_vocabulary_size` defaulted to 12 and `StyleConfig.chord_vocabulary_size` defaulted to 48 (12 roots × 4 qualities). The decoder generated notes within these 12 pitch classes, so there were no microtonal pitch bends to apply — every note mapped exactly to a standard MIDI note.

**The vocabulary math**:
- Default: `key_vocabulary_size = 12`, `chord_vocabulary_size = 48` (12 roots × 4 qualities)
- For EDO=19: needs `key_vocabulary_size = 19`, `chord_vocabulary_size = 76` (19 roots × 4 qualities)

**Fix**: In `run_method_a`, before building vocabularies, check if `run_config.edo != len(existing_vocab_keys)`. If mismatched, create an adjusted `StyleConfig` with `key_vocabulary_size = edo` and `chord_vocabulary_size = edo * 4`, then rebuild vocabularies. Uses `dataclasses.replace` for immutable update.

**Verification**:
```python
>>> r = run_method_a(MethodARunConfig(total_beats=8, seed=42, edo=19))
>>> len(r.vocabularies.keys)
19
>>> len(r.vocabularies.chords)
76
```

**Files changed**:
- `aimusic/planning/plans.py` — `_resolved_vocabs` adjustment in `run_method_a`

**Commit message**:
```
fix: thread actual EDO through candidate generation instead of vocab key count
fix: scale key/chord vocabularies to match EDO for microtonal pitch coverage
```


