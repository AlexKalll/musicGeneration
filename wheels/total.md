1. What is SysEx?
System Exclusive (SysEx) is a MIDI message type for commands that aren't standardized in the core MIDI spec. Instead of a fixed-length status byte + data bytes like note_on (3 bytes), SysEx has a variable-length format:
F0 <manufacturer_ID> <payload_bytes...> F7
- F0 = SysEx start byte
- F7 = SysEx end byte  
- All bytes between must be in range 0x00–0x7F (bit 7 always 0 — the "MSB=0" rule of MIDI)
The manufacturer_ID tells the receiving synth which device family the message targets. IDs can be:
- 1 byte (e.g., 0x41 = Roland, 0x43 = Yamaha) — for single-company protocols
- 3 bytes (e.g., 0x00 0x21 0x1D = Korg) — extended IDs
- 0x7E = Universal Non-Real-Time — commands any device should obey, regardless of brand
- 0x7F = Universal Real-Time — same, but processed immediately during playback
SysEx is how you do anything MIDI doesn't have a built-in message for: firmware updates, sample dumps, synth patch editing, tuning tables, etc.
2. What is MIDI Tuning Standard (MTS) SysEx?
MTS (defined by MMA/AMEI RP-024) is a Universal Non-Real-Time SysEx protocol that retunes a synth's pitch map globally. Instead of sending every note at A=440Hz with pitch bends, you send a tuning table once, and then all subsequent note_on/note_off messages play at the frequencies you defined, not the default 12-TET.
The message we send
F0 7E 7F 08 01 <bank> <name16> <128_tunings> <checksum> F7
- 7E = Universal Non-Real-Time
- 7F = Device ID (broadcast to all devices)
- 08 = Sub-ID #8 (MIDI Tuning Standard)
- 01 = Sub-ID #1 (Bulk Tuning Dump — sends all 128 notes at once)
- bank (1 byte) = which tuning bank to write (0–127, we use 0)
- name (16 bytes) = ASCII name padded with spaces
- 128 tunings = for each note (0–127), 3 bytes: [MIDI_note, detune_hi, detune_lo]
- MIDI_note is the reference note (can differ from the incoming note for non-octave tunings)
- detune is a 14-bit signed value: 8192 + cents_dev * 8192/100
- 8192 = 0 cents (no detune)
- 16383 = +100 cents (up a semitone)
- 0 = −100 cents (down a semitone)
- checksum (1 byte) = (128 − Σ(data_bytes) mod 128) mod 128
Real example
For 7-EDO (7 equal divisions of the octave, ~171.4 cents/step):
MIDI Note	7-EDO step	Exact Semitones
60	0 (C)	60.00
61	0.58 ≈ 1	61.71
62	1.17 ≈ 1	61.71
3. Why MTS instead of MPE?
We have both available. The choice depends on context:
Aspect	MTS (SysEx Bulk Tuning)
Pitch resolution	~0.012 cents (14-bit detune)
Channel usage	1 channel per track
Latency	Zero (table is pre-loaded)
Polyphony per track	Unlimited (1 channel for all notes)
EDO collisions	Notes map to same MIDI note and collide
Synth compatibility	Common in hardware synths, spotty in DAWs
Real-time changes	Must send new Bulk Dump (takes ~400 bytes)
For EDOs ≤ 12: MTS is simpler and uses fewer channels. MPE is overkill.
For EDOs > 12: MPE is much better because an EDO like 19 has 19 unique pitches/octave but only 12 MIDI note numbers — two different EDO steps will inevitably map to the same MIDI note number inside the 128-entry tuning table, causing pitch collisions. MPE avoids this because each note plays on its own channel with independent pitch bend, so the 12-note limitation doesn't apply.
TL;DR: We use MTS for ≤12 EDO because it's clean and efficient. We use MPE for >12 EDO because the 128-entry tuning table can't represent more than 12 distinct pitches per octave uniquely.
4. Other SysEx tuning variants
There are five defined MTS message types in the specification:
a) Bulk Tuning Dump (Sub-ID #1) ✅ This is what we use
Sends the full 128-note table in one message (~410 bytes). Supported by FluidSynth, hardware synths with MTS (Roland, Yamaha, Korg, Kawai). Destructive overwrite of the target bank.
b) Single Note Tuning Change (Sub-ID #2)
Changes one note at a time:
F0 7E 7F 08 02 <bank> <note> <MIDI_note> <detune_hi> <detune_lo> F7
Useful for tweaking individual notes on the fly without resending 128 entries.
c) Single Note Tuning Change with Bank (Sub-ID #3)
Same as #2 but parameters are packed differently for backward compatibility.
d) Scale/Octave Tuning Dump (Sub-ID #4)
Sends a tuning per pitch class (C, C#, D, … B) that repeats across all octaves:
F0 7E 7F 08 04 <bank> <name16> <12_tunings> <checksum> F7
Only 12 entries instead of 128. Saves space and is perfect for EDOs with integer octave ratio (all our EDOs). We should probably switch to this — 12 entries × 3 bytes = 36 bytes instead of 384, same result.
e) Key-Based Tuning Dump (Sub-ID #5)
Assigns a tuning per key signature — esoteric and rarely used.
f) Device Real-Time Tuning variants
There is also a Universal Real-Time counterpart (starts with 0x7F instead of 0x7E) that processes the tuning immediately without waiting for a "load" command. Same sub-IDs, just real-time.
g) Non-MTS SysEx tuning (manufacturer proprietary)
- Yamaha XG (0x43): Sysex for keyboard velocity curves, alternate tunings via "System On" parameters
- Roland GS (0x41) / GS-ST (Scalable Tuning): Uses NRPN + SysEx to set each note's fine-tune per part
- Korg (0x42): Uses a different sub-addressing scheme for scale tuning
- FluidSynth (our primary synth): Supports MTS Bulk Dump natively via fluid_synth_set_tuning()
Key takeaway for your mentor
SysEx is the escape hatch of MIDI. MIDI only defines 12 semitones/octave natively. For anything beyond 12-TET (microtonal, EDO, just intonation, Turkish maqam, Balinese gamelan), you must either bend notes per-channel (MPE) or reprogram the pitch map via SysEx (MTS). We implemented the Bulk Tuning Dump (Sub-ID #1) because FluidSynth supports it and it's the most widely recognized format.
One improvement we should make: Switch from Bulk Tuning Dump (128 entries) to Scale/Octave Tuning Dump (Sub-ID #4, 12 entries) since all our EDOs repeat every octave. Same result, 10x smaller message.