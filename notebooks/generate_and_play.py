"""Generate music, render to MIDI, convert to WAV, and play.

Outputs: outputs/notebook_{SEED}.mid   — MIDI file
         outputs/notebook_{SEED}.wav   — playable audio file
"""

import sys, logging, subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT))

import soundfile as sf

from aimusic.planning.plans import MethodARunConfig, run_method_a
from aimusic.decode import decode_path_to_score
from aimusic.core.config import EDOConfig
from aimusic.theory.edo import EDO
from aimusic.render.midi_render import SymbolicNote, render_midi, summarize_midi

logging.basicConfig(stream=sys.stderr, level=logging.WARNING)

# ── config ──────────────────────────────────────────────────────
BEATS = 16
SEED = 42
EDO_N = 12
BPM = 120
SOUNDFONT = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
# ────────────────────────────────────────────────────────────────

# 1. Run planning pipeline
print("Generating music...", flush=True)
config = MethodARunConfig(total_beats=BEATS, seed=SEED, edo=EDO_N)
result = run_method_a(config)
path = result.path
vocabs = result.vocabularies
print(f"  beats={len(path) - 1}  converged={result.diagnostics.bridge_converged}")

# 2. Decode to symbolic score
score = decode_path_to_score(path, vocabularies=vocabs, tempo_bpm=BPM, edo=EDO_N)
print(f"  notes={len(score.note_events)}")
for track, count in score.track_event_counts().items():
    print(f"    {track}: {count}")

# 3. Render to MIDI
tpb = score.ticks_per_beat
edo_obj = EDO(EDOConfig(n=EDO_N))
notes_out = []
for n in score.note_events:
    h = n.h
    midi_note, _ = edo_obj.to_midi(h)
    while midi_note > 127:
        h -= EDO_N
        midi_note, _ = edo_obj.to_midi(h)
    while midi_note < 0:
        h += EDO_N
        midi_note, _ = edo_obj.to_midi(h)
    notes_out.append(SymbolicNote(h, n.ton / tpb, n.toff / tpb, int(n.v * 127)))

midi_path = PROJECT / "outputs" / f"notebook_{SEED}.mid"
render_midi(notes_out, edo_obj, str(midi_path))
summarize_midi(str(midi_path)).print_report()

# 4. Convert MIDI → WAV via FluidSynth
wav_path = PROJECT / "outputs" / f"notebook_{SEED}.wav"
print(f"Rendering WAV: {wav_path}...", flush=True)
subprocess.run(
    ["fluidsynth", "-ni", SOUNDFONT, str(midi_path), "-F", str(wav_path), "-r", "44100"],
    check=True, capture_output=True,
)

data, sr = sf.read(str(wav_path))
duration = len(data) / sr
channels = data.shape[1] if data.ndim > 1 else 1
print(f"Saved: {wav_path}  ({duration:.1f}s @ {sr}Hz, {channels} ch)")

# 5. Attempt to play (may fail in WSL with no audio device)
try:
    import sounddevice as sd
    print(f"Playing {duration:.1f}s of audio...")
    sd.play(data, sr)
    sd.wait()
except Exception as e:
    print(f"Playback skipped (no audio device): {e}")
    print(f"Open {wav_path} in a media player to hear it.")

print("Done.")
