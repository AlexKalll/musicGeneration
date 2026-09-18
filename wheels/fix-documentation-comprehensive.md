# Comprehensive Fix Documentation: UI Refinement & Pipeline Bug Fixes

## Table of Contents

1. [Overview](#overview)
2. [Fix #1 — Strong-Beat Disagreement for Odd Meters](#fix-1--strong-beat-disagreement-for-odd-meters)
3. [Fix #2 — Endpoint Boundary/Role Alignment with Strong Beats](#fix-2--endpoint-boundaryrole-alignment-with-strong-beats)
4. [Fix #3 — MTS (MIDI Tuning Standard) Rendering](#fix-3--mts-midi-tuning-standard-rendering)
5. [Fix #4 — EDO Vocabulary Scaling & Tonal Space](#fix-4--edo-vocabulary-scaling--tonal-space)
6. [Music Theory Glossary](#music-theory-glossary)
7. [Appendix: Complete Music Theory Formulas](#appendix-complete-music-theory-formulas)

---

## Overview

This document covers all fixes applied across the following branches:

| Branch | Commits | Purpose |
|--------|---------|---------|
| `fix-meter` | `cc129ca` | Strong-beat disagreement, MTS rendering |
| `refine-ui-and-fix-bugs` | `d3fb43c` | Endpoint boundary/role alignment |
| `fix-edo` | (unmerged) | EDO vocabulary scaling & tonal space threading |

The fixes address four distinct bugs that caused generation failures or incorrect output when using non-standard meter signatures or microtonal EDO systems.

---

## Fix #1 - Strong-Beat Disagreement for Odd Meters

### Problem

When generating music with odd meter signatures (3/4, 5/4, 7/4), the constraint system rejected valid states, producing empty graphs and the error `"Endpoint support vanished after graph construction."`

### Root Cause

The system used a generic `is_strong_beat()` function to determine which beats within a bar could carry structural boundaries or cadences. This function was mathematically incorrect for odd meters.

#### The generic `is_strong_beat()` algorithm (wrong for odd meters)

```python
def is_strong_beat(beat_in_bar: int, beats_per_bar_value: int) -> bool:
    if beat_in_bar == 0:
        return True                      # Downbeat is always strong
    if beats_per_bar_value % 2 == 0 and beat_in_bar == (beats_per_bar_value // 2):
        return True                      # Even meters only: mid-bar beat is strong
    return False                         # Everything else is weak
```

**What this computes:**

| Meter | Beats | Expected strong beats | Old function result |
|-------|-------|-----------------------|-------------------|
| 4/4   | 0,1,2,3 | 0 (downbeat), 2 (mid-bar) | 0, 2 ✅ |
| 3/4   | 0,1,2 | 0 (downbeat only in waltz) | 0 ✅ — but 3/4 has no mid-bar strong beat |
| 5/4   | 0,1,2,3,4 | 0, 3 (typical stress pattern) | 0 ❌ (beat 3 is missed) |
| 7/4   | 0,1,2,3,4,5,6 | 0, 4 (typical stress pattern) | 0 ❌ (beat 4 is missed) |

**Why odd meters differ from even meters:**

In standard Western music theory, strong beats within a bar follow the metrical hierarchy:
- **Duple meters** (2/4, 4/4, 6/8): Strong on downbeat (beat 1) and mid-bar (beat 3 in 4/4).
- **Triple meters** (3/4, 3/8): Strong only on the downbeat — beats 2 and 3 are weak.
- **Odd/irregular meters** (5/4, 7/4): Strong-beat placement depends on the beat grouping:
  - 5/4 is typically grouped as **2+3** or **3+2** beats, making beats 0 and 3 (for 2+3) or 0 and 2 (for 3+2) the strong positions.
  - 7/4 is typically grouped as **2+2+3**, **2+3+2**, or **3+2+2**, making beats 0 and 4 (for 2+2+3) the strong positions.

The old function only captured the **duple-meter pattern** (downbeat + mid-bar for even meters) and failed for all other patterns.

### Solution

Replace the generic `is_strong_beat()` function with data-driven lookups from `MeterToken.strong_beats` — a property that stores the correct strong-beat indices for each meter explicitly.

#### The correct strong-beat mapping (`_strong_beats_for_meter`)

```python
def _strong_beats_for_meter(beats_per_bar: int) -> Tuple[int, ...]:
    if beats_per_bar == 4:
        return (0, 2)    # 4/4: downbeat + beat 3 (mid-bar)
    if beats_per_bar == 5:
        return (0, 3)    # 5/4: downbeat + beat 4 (for 2+3 grouping)
    if beats_per_bar == 7:
        return (0, 4)    # 7/4: downbeat + beat 5 (for 2+2+3 grouping)
    return (0,)          # All others (3/4, 6/4, etc.): downbeat only
```

**Correct results:**

| Meter | Strong beats | Correct? |
|-------|-------------|---------|
| 4/4   | (0, 2) | ✅ downbeat + mid-bar |
| 3/4   | (0,)  | ✅ downbeat only (waltz pattern) |
| 5/4   | (0, 3) | ✅ downbeat + second grouping stress |
| 7/4   | (0, 4) | ✅ downbeat + second grouping stress |

### Files Changed

- `aimusic/planning/candidates.py` — 6 instances of `is_strong_beat()` replaced with `MeterToken.strong_beats` lookups:

  | Function | Line | Change |
  |----------|------|--------|
  | `apply_position_constraints` | 250 | `strong = next_candidate.beat_in_bar in vocabularies.meters.token_for_id(...).strong_beats` |
  | `apply_role_constraints` | 272 | same |
  | `apply_boundary_and_groove_constraints` | 310 | same |
  | `propose_boundary_levels` | 359 | same |
  | `propose_role_ids` | 377 | same |
  | `propose_head_ids` | 458 | same |

- `aimusic/core/vocab.py` — `MeterToken.strong_beats` field + `_strong_beats_for_meter()` helper.

### Why This Works Better

1. **Data-driven**: Each meter declares its own strong beats explicitly rather than relying on a one-size-fits-all formula.
2. **Extensible**: Adding a new meter (e.g., 11/8, 13/8) only requires updating `_strong_beats_for_meter()` — no algorithm changes needed.
3. **Self-documenting**: The vocabulary token carries both the meter signature and its stress pattern, making it easy to inspect and debug.
4. **Auditable**: The explicitly stored tuple can be verified against music theory references.

---

## Fix #2 - Endpoint Boundary/Role Alignment with Strong Beats

### Problem

After Fix #1, odd meters like 3/4 and 7/4 still failed with `"Endpoint support vanished after graph construction."` The endpoint distribution was generating end states that were immediately rejected by the constraint system.

### Root Cause

The endpoint system generates two special states:
- **Start endpoint** (beat 0 of the first bar) — the initial state of the composition
- **End endpoint** (a target beat chosen based on `total_beats`) — the final state the composition must reach

For an 8-beat composition in 3/4:
```
Bar 1: beat 0, beat 1, beat 2
Bar 2: beat 0, beat 1, beat 2
Bar 3: beat 0, beat 1, beat 2 (final beat = beat 2)
```

The **end endpoint** falls on **beat 2** of 3/4, which is a **weak beat** (not in `strong_beats`).

#### The old `_endpoint_boundary_level()` function

```python
def _endpoint_boundary_level(*, is_start: bool, beat_in_bar: int) -> int:
    if beat_in_bar != 0:
        return 0 if is_start else 1
    return 3 if is_start else 2
```

For the end endpoint on beat 2 (not beat 0): returns `boundary_level = 1` ("local" boundary).

#### The constraint system interaction

When the graph builder tries to connect the last layer to the end state, it calls `is_legal_transition()`, which includes:

```python
if next_role == "cad":
    if next_candidate.boundary_lvl <= 0:
        return False, "cadence_requires_boundary"
    if not strong:
        return False, "cadence_requires_strong_beat"
```

The end endpoint is always created with `role_id` 3 (cadence) or 2 (change). For 3/4:

| End state field | Value | Issue |
|----------------|-------|-------|
| `beat_in_bar`  | 2 | Weak beat (not in `(0,)`) |
| `boundary_lvl` | 1 (after Fix #1: 0) | Old code: 1, new code: 0 |
| `role_id`      | 3 (cad) | Requires boundary AND strong beat |

**After Fix #1**, the code correctly identified beat 2 as weak, setting `boundary_level = 0`. But the endpoint generation still assigned `role_id = 3` (cadence). The constraint system then rejected this state because:
- `boundary_lvl <= 0` → "cadence requires boundary" ❌
- (if boundary were > 0): beat is not strong → "cadence requires strong beat" ❌

### Solution

Two changes worked together:

#### Change 1: Boundary level depends on strong beats

```python
def _endpoint_boundary_level(*, is_start: bool, beat_in_bar: int, strong_beats: Tuple[int, ...]) -> int:
    if beat_in_bar not in strong_beats:
        return 0                   # Weak beat → no boundary
    if is_start:
        return 3                   # Downbeat start → section boundary
    return 2 if beat_in_bar == 0 else 1   # End on downbeat → phrase, on strong → local
```

**Boundary level meanings:**

| Level | Label | Meaning |
|-------|-------|---------|
| 0 | `none` | No structural boundary |
| 1 | `local` | Weak boundary (e.g., mid-bar grouping) |
| 2 | `phrase` | Strong boundary — must be on downbeat |
| 3 | `section` | Strongest boundary — must be on downbeat |

**Results for end endpoints:**

| Meter | End beat | Strong beats | Boundary level |
|-------|----------|-------------|----------------|
| 4/4   | 0 (bar boundary) | (0, 2) | 2 (phrase) |
| 4/4   | 2 (mid-bar) | (0, 2) | 1 (local) |
| 3/4   | 0 (bar boundary) | (0,) | 2 (phrase) |
| 3/4   | 1 | (0,) | 0 (none) |
| 3/4   | 2 | (0,) | 0 (none) |
| 5/4   | 0 (bar boundary) | (0, 3) | 2 (phrase) |
| 5/4   | 3 | (0, 3) | 1 (local) |
| 7/4   | 4 | (0, 4) | 1 (local) |

#### Change 2: Role IDs match boundary level

Cadence and change roles require a boundary. If the end point has `boundary_level = 0` (weak beat), we must NOT use cadence or change roles — instead, use only "hold" (0) and "prep" (1) roles.

```python
if is_start or boundary_level > 0:
    role_ids = (0, 1) if is_start else (3, 2)   # Start: hold/prep  End: cad/change
else:
    role_ids = (0, 1)                             # Weak end: only hold/prep
```

**Role ID meanings:**

| ID | Label | Meaning | Constraints |
|----|-------|---------|-------------|
| 0 | `hold` | Maintain current harmony | Cannot define phrase boundary |
| 1 | `prep` | Prepare upcoming cadence | Precedes cadence |
| 2 | `change` | Shift to new key/chord | Requires boundary or harmonic change |
| 3 | `cad` | Cadence (resolution) | Requires boundary AND strong beat |

This means:
- End points on **strong beats** → can be cadences (musical resolution)
- End points on **weak beats** → must be holds or preparations (no resolution, just continuation)

### Why This Is Musically Correct

In music theory, a **cadence** — a harmonic resolution that creates a sense of conclusion — naturally occurs on a **strong beat** (typically the downbeat). Ending a phrase on a weak beat without a cadence is perfectly valid (e.g., an anacrusis/upbeat ending). The fix ensures the generator produces musically sensible endpoints.

### Files Changed

- `aimusic/planning/plans.py` — `_endpoint_boundary_level()` and `_build_endpoint_distribution()`.

---

## Fix #3 — MTS (MIDI Tuning Standard) Rendering

### Problem

The system had a stub that raised `NotImplementedError` for MTS rendering, making it impossible to export microtonal music (19-EDO, 31-EDO, etc.) when using MIDI Tuning Standard. Users were forced to use MPE (MIDI Polyphonic Expression) rendering, which not all synthesizers support.

### Background: Two Microtonal Rendering Methods

| Method | Abbrev. | How It Works | Pros | Cons |
|--------|---------|-------------|------|------|
| **MIDI Tuning Standard** | MTS | A SysEx message retunes all 128 MIDI notes so that standard note numbers play microtonal pitches. Sent once at the start of the track. | Works with any GM-compatible synth; no per-note pitch bend. | Synth must support MTS SysEx; limited to 128 discrete pitches. |
| **MIDI Polyphonic Expression** | MPE | Uses per-note pitch bend to adjust each note's pitch by a few cents. Each note gets its own channel. | Works on most modern synths; no special SysEx needed. | Requires 15 melodic channels; more complex event stream. |

### Solution

Implemented the **MIDI Tuning Standard Bulk Tuning Dump** SysEx message specification as specified by the MMA (MIDI Manufacturers Association).

#### MTS SysEx Message Format

```
F0 7E 7F 08 01 <bank> <16-char-name> <128 × [note, detune_hi, detune_lo]> <checksum> F7
```

**Byte-by-byte breakdown:**

| Byte(s) | Value | Meaning |
|---------|-------|---------|
| `F0` | — | SysEx start |
| `7E` | — | Universal Non-Real Time SysEx |
| `7F` | — | Device ID (all devices) |
| `08` | — | Sub-ID #1: MIDI Tuning Standard |
| `01` | — | Sub-ID #2: Bulk Tuning Dump (note-based) |
| `<bank>` | 0x00 | Tuning bank number |
| `<name>` | 16 bytes | ASCII name (null-padded), e.g., "19-EDO MTS" |
| `128 × [note, detune_hi, detune_lo]` | — | Per-note tuning data |
| `<checksum>` | — | Checksum byte |
| `F7` | — | SysEx end |

#### Per-Note Tuning Calculation

For a given MIDI note number `m` and an N-EDO tuning:

```
edo_step      = round((m - base) * N / 12)
exact_semitones = base + edo_step * 12.0 / N
cents_dev     = (exact_semitones - m) * 100.0
detune        = 8192 + round(cents_dev * 8192 / 100)
```

**Explanation:**

1. **`edo_step`**: Find the nearest EDO step for MIDI note `m`. Standard equal temperament has 12 semitones per octave. In N-EDO, each MIDI note corresponds to `round((m - base) * N / 12)` EDO steps above the reference.

   Example: In 19-EDO, MIDI note 60 (middle C) with `base = 0`:
   ```
   edo_step = round(60 * 19 / 12) = round(95) = 95
   ```
   This means MIDI note 60 plays the 95th step of 19-EDO.

2. **`exact_semitones`**: Convert the EDO step back to standard 12-EDO semitones for deviation calculation:
   ```
   exact_semitones = 0 + 95 * 12.0 / 19 = 60.0
   ```
   In this case, middle C aligns exactly. But other notes may deviate.

3. **`cents_dev`**: Difference in cents (1 cent = 1/100 of a 12-EDO semitone):
   ```
   cents_dev = (60.0 - 60) * 100 = 0 cents
   ```
   A positive value means the EDO pitch is higher than the standard note.

4. **`detune`**: Encode the deviation as a 14-bit value centered at 8192 (0 cents deviation):
   ```
   detune = 8192 + round(0 * 8192 / 100) = 8192
   ```
   Range: 0 to 16383, where 8192 = 0 cents, 0 = -100 cents, 16383 = +100 cents.

#### Checksum Calculation

```python
checksum = (128 - (sum(data) % 128)) % 128
```

The checksum ensures the sum of all data bytes (excluding the checksum itself) is evenly divisible by 128. This is the standard Roland-style SysEx checksum.

#### Channel Allocation for MTS

With MTS, all notes use a single channel (or one-per-track) because tuning is applied globally via SysEx — no per-note pitch bend is needed. The allocation simplifies to:

```python
if use_simple_allocation:
    for track_name, track_notes in grouped_notes.items():
        channel = next_melodic_channel  # One channel per track
        for note in track_notes:
            allocations.setdefault(track_name, []).append((note, channel))
```

This also applies to 12-EDO rendering, since 12-EDO needs no microtonal adjustment at all.

### Single-Track vs Multi-Track MTS

| Mode | Where SysEx is placed |
|------|----------------------|
| Single-track (list of notes) | In the single track's header |
| Multi-track (Score object) | In the conductor track before the first note |

### Files Changed

- `aimusic/render/midi_render.py` — New `_mts_tuning_sysex()` function, updated `_build_single_track_midi()`, `_build_multitrack_midi()`, and `_allocate_score_track_channels()`.
- `aimusic/theory/edo.py` — `EDO.to_midi()` updated to return `(rounded_note, 0)` for MTS mode (no pitch bend needed).
- `tests/test_midi_render.py` — Updated test from "assert raises NotImplementedError" to "verify SysEx message + correct notes".

### Limitation

MTS only works with synthesizers that explicitly support the MIDI Tuning Standard SysEx message. Many software synthesizers and some hardware synths ignore this message and fall back to standard 12-EDO tuning. For broad compatibility, MPE rendering remains the default.

---

## Fix #4 — EDO Vocabulary Scaling & Tonal Space

### Problem

When generating music in a non-12 EDO (e.g., 19-EDO, 31-EDO), the system used the vocabulary key count (always 12 for default vocabularies) instead of the actual EDO step count for tonal calculations. This produced incorrect tonal relationships in two places:

1. **Tonal distance calculations** — `nearest_roots()` and `get_fifth_steps()` need the correct EDO size to compute proper intervals.
2. **Vocabulary cardinality** — the key and chord vocabularies defaulted to 12-EDO sizes even when the EDO was configured to be 19 or 31.

### Root Cause

The code relied on `_edo_size(vocabularies)` which returned `len(vocabularies.keys)` — always 12 for the default vocabulary. This value was used for:

- Circle-of-fifths traversal: `get_fifth_steps(12) = 7` but `get_fifth_steps(19) = 11`
- Nearest-root selection: `nearest_roots(root_pc, 12, ...)` vs `nearest_roots(root_pc, 19, ...)`

The EDO parameter was configured on the `MethodARunConfig.edo` field (part of the pipeline config) but never threaded through to the tonal proposal functions.

### Solution

#### Part A: Thread `edo` through the candidate generation pipeline

The `edo` parameter flows through:

```
run_method_a         → build_sparse_graph      (plans.py:580 → graph.py)
build_sparse_graph   → get_valid_next_states    (graph.py:330 → candidates.py)
get_valid_next_states → _candidate_generator     (candidates.py:562 → candidates.py:499)
_candidate_generator → propose_key_ids          (candidates.py:519)
_candidate_generator → propose_chord_ids        (candidates.py:520-522)
```

Each function accepts `Optional[int]` for `edo`, defaulting to `_edo_size(vocabularies)` when not specified.

#### Part B: Rebuild vocabularies with correct cardinality

When `run_config.edo != len(resolved_vocabs.keys)`, rebuild the key and chord vocabularies:

```python
if run_config.edo != len(resolved_vocabs.keys):
    adjusted_style = replace(
        run_config.style_config,
        key_vocabulary_size=run_config.edo,
        chord_vocabulary_size=run_config.edo * 4,  # 4 chord qualities per root
    )
    resolved_vocabs = build_default_vocabularies(adjusted_style)
```

**Why `chord_vocabulary_size = edo * 4`:**

The `_build_chord_vocabulary()` function expects the size to be a multiple of the core chord-quality count (4: maj, min, 7, dim). With each root having 4 qualities:
- 12-EDO: 12 × 4 = 48 chords
- 19-EDO: 19 × 4 = 76 chords
- 31-EDO: 31 × 4 = 124 chords

```python
def _build_chord_vocabulary(chord_vocabulary_size: int) -> TokenVocabulary[ChordToken]:
    # ...
    root_cardinality = chord_vocabulary_size // quality_count  # e.g., 19 for 19-EDO
    for root_idx in range(root_cardinality):
        for quality_idx, quality in enumerate(("maj", "min", "7", "dim")):
            tokens.append(ChordToken(
                # ...
                root_pc=root_idx,
                quality=quality,
            ))
```

### Why This Matters: Tonal Math in 19-EDO vs 12-EDO

#### Circle of Fifths in 12-EDO

```
get_fifth_steps(12) = round(7 * 12 / 12) = 7
```

The perfect fifth is 7 semitones. The circle of fifths: C → G → D → A → E → B → F♯ → ... (wrap after 12 steps).

#### Circle of Fifths in 19-EDO

```
get_fifth_steps(19) = round(7 * 19 / 12) = round(11.083) = 11
```

The perfect fifth is 11 EDO steps. The circle of fifths wraps differently:
- Step 0 → step 11 → step 3 → step 14 → step 6 → ...
- Wraps after 19 steps (but the fifth is slightly flat: 11/19 ≈ 694.7¢ vs ideal 700¢)

Using `get_fifth_steps(12) = 7` on a 19-key vocabulary produces wrong tonal neighbors:

| 12-EDO fifth | 19-EDO fifth | Consequence |
|:------------:|:------------:|-------------|
| `7` | `11` | Dominant → tonic is wrong; chord proposals off |
| `5` (fourth) | `8` | Cadential patterns shifted |

### Files Changed (fix-edo branch, unmerged)

- `aimusic/planning/graph.py` — Threads `resolved_edo` to `get_valid_next_states`.
- `aimusic/planning/candidates.py` — All tonal proposal functions (`propose_key_ids`, `propose_chord_ids`, `_candidate_generator`, `get_valid_next_states`) accept optional `edo` parameter.
- `aimusic/planning/plans.py` — `run_method_a()` rebuilds vocabularies when EDO ≠ 12.

---

## Music Theory Glossary

### Meter & Beat

| Term | Definition | Example |
|------|------------|---------|
| **Meter / Time Signature** | Notation indicating how many beats are in each bar (numerator) and which note value gets one beat (denominator). | `3/4` = 3 quarter-note beats per bar |
| **Beat** | The basic unit of time in music. Beats are numbered starting from **0**. | In 4/4: beats are 0, 1, 2, 3 |
| **Bar / Measure** | A segment of time containing a fixed number of beats. | In 3/4: each bar has 3 beats |
| **Downbeat** | The first beat of a bar (beat 0). The strongest metrical position. | In any meter, beat 0 |
| **Strong Beat** | A beat that receives natural accentuation within the metrical structure. | 4/4: beats 0 and 2 |
| **Weak Beat** | A beat that receives less accentuation. | 4/4: beats 1 and 3 |
| **Odd Meter / Irregular Meter** | A meter with a numerator that is not a power of 2 (3, 5, 7, etc.). | 5/4 (often 2+3 or 3+2) |
| **Beat Grouping** | How an odd meter's beats are subdivided into groups of 2 and 3. | 7/4 as 2+2+3 |

### Structural Roles

| Term | Definition | Role ID |
|------|------------|---------|
| **Hold** | A state where harmony is maintained (no change, no resolution). | 0 |
| **Prep** | A state that prepares for an upcoming cadence (typically dominant function). | 1 |
| **Change** | A state where harmony changes to a new key or chord quality. | 2 |
| **Cadence** | A harmonic resolution that provides a sense of conclusion or arrival. | 3 |

### Boundaries

| Term | Definition | Level | Allowed on |
|------|------------|-------|------------|
| **None** | No structural boundary. | 0 | Any beat |
| **Local** | A subordinate boundary within a phrase (mid-bar grouping). | 1 | Any strong beat |
| **Phrase** | A boundary marking the end of a musical phrase. | 2 | Downbeat only |
| **Section** | The strongest boundary, marking a major structural division. | 3 | Downbeat only |

### EDO (Equal Division of the Octave)

| Term | Definition | Formula |
|------|------------|---------|
| **EDO** | A tuning system that divides the octave into N equal steps. | 12-EDO = standard piano tuning |
| **Step** | One unit of an EDO system. In 12-EDO, 1 step = 1 semitone (100 cents). | step = 1200/N cents |
| **Cents** | A logarithmic unit for measuring musical intervals. 100 cents = 1 semitone in 12-EDO. | 1200 cents = 1 octave |
| **Pitch Class (PC)** | A note modulo the octave (mod EDO). In 12-EDO, C=0, C♯=1, ..., B=11. | `pc(x) = x % N` |
| **Base Tuning** | The MIDI note number that maps to pitch 0 (the tonic reference). | 60 = middle C |

### Microtonal Rendering

| Term | Definition |
|------|------------|
| **MIDI Tuning Standard (MTS)** | A MIDI SysEx protocol that retunes all 128 MIDI notes to arbitrary pitches. |
| **MIDI Polyphonic Expression (MPE)** | A MIDI protocol using per-note pitch bend on separate channels for microtonal playback. |
| **SysEx** | System Exclusive message — a MIDI message type for manufacturer-specific data. |
| **Detune** | A 14-bit value encoding how much a note deviates from standard pitch (centered at 8192 = 0 deviation). |

### Tonal Theory

| Term | Definition | Formula |
|------|------------|---------|
| **Tonal Distance** | A metric for harmonic relatedness between two pitch classes. Lower = more closely related. | `tonal_distance(a, b, N)` |
| **Circle of Fifths** | A sequence of pitch classes spaced by perfect fifths. | C → G → D → A → E → B → F♯ → ... |
| **Perfect Fifth** | An interval of 7 semitones in 12-EDO, or `round(7*N/12)` steps in N-EDO. | Ratio = 3:2 |
| **Root Motion** | The interval between successive chord roots in a harmonic progression. | C → F is a fifth down |
| **Nearest Roots** | The pitch classes tonally closest to a given root (using tonal distance metric). | `nearest_roots(C, 12) → (G, F, A)` |

---

## Appendix: Complete Music Theory Formulas

### EDO Interval Formulas

```
get_fifth_steps(N)   = round(7 * N / 12)
get_fourth_steps(N)  = round(5 * N / 12)
get_major_third_steps(N) = round(4 * N / 12)
get_minor_third_steps(N) = round(3 * N / 12)
get_major_second_steps(N) = round(2 * N / 12)
get_minor_second_steps(N) = round(1 * N / 12)
```

### EDO Examples

| EDO | Fifth steps | Fourth steps | Major Third |
|-----|:-----------:|:------------:|:-----------:|
| 12 | 7 | 5 | 4 |
| 19 | 11 | 8 | 6 |
| 22 | 13 | 9 | 7 |
| 24 | 14 | 10 | 8 |
| 31 | 18 | 13 | 10 |
| 41 | 24 | 17 | 14 |
| 53 | 31 | 22 | 18 |

### Tonal Distance

The tonal distance between two pitch classes `a` and `b` in N-EDO is computed by comparing their **interval vectors** through the **FIFTHS** and **THIRDS** frameworks:

```
tonal_distance(a, b, N) = J + K

J = sum of absolute differences in FIFTHS components
K = sum of absolute differences in THIRDS components
```

A lower value means the pitch classes are more closely related harmonically.

### Strong Beat Detection (Correct)

```python
strong_beats = {
    3:  (0,),        # Triple: downbeat only
    4:  (0, 2),      # Duple: downbeat + mid-bar
    5:  (0, 3),      # Odd (2+3): downbeat + beat 4
    7:  (0, 4),      # Odd (2+2+3): downbeat + beat 5
}
```

### Boundary Level Logic (Correct)

```python
def endpoint_boundary_level(is_start, beat_in_bar, strong_beats):
    if beat_in_bar not in strong_beats:
        return 0         # No boundary on weak beat
    if is_start:
        return 3         # Section boundary for start
    if beat_in_bar == 0:
        return 2         # Phrase boundary for end on downbeat
    return 1             # Local boundary for end on strong non-downbeat

def candidate_boundary_proposal(next_beat_in_bar, strong_beats):
    levels = [0]                                  # Always allow no boundary
    if next_beat_in_bar in strong_beats:
        levels.append(1)                          # Local on strong beat
    if next_beat_in_bar == 0:
        levels.append(2)                          # Phrase on downbeat
        levels.append(3)                          # Section on downbeat
    return tuple(levels)
```

### Endpoint Role Selection (Correct)

```python
if is_start:
    role_ids = (0, 1)      # Hold, Prep
elif boundary_level > 0:
    role_ids = (3, 2)      # Cad, Change (strong position)
else:
    role_ids = (0, 1)      # Hold, Prep (weak position — no cadence possible)
```

### MTS Tuning Calculation

```python
def mts_tuning(n, midi_note, base_tuning=0):
    """Calculate the tune value for a MIDI note in n-EDO."""
    edo_step = round((midi_note - base_tuning) * n / 12)
    exact_semitones = base_tuning + edo_step * 12.0 / n
    cents_dev = (exact_semitones - midi_note) * 100.0
    detune = 8192 + round(cents_dev * 8192 / 100)
    return max(0, min(16383, detune))
```
