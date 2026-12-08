# Sillage 3.9.1 — Quick Start

For M-VAVE FM-1. By T-TAURI, based on Skiff and Felucca. Maintainer-approved public release; exact validated firmware, with the selected-track frame added to 3.9.

## Install and return

Extract the entire ZIP. Back up projects, user presets and samples. Close other MIDI applications. Connect one FM-1 by a USB data cable. Open Installer Sillage 3.9.1.html in desktop Chrome or Edge, allow MIDI/SysEx, confirm the device and keep USB connected until the unit restarts. Not for SMK-37.

The Retour Sillage 3.9 folder contains the exact validated 3.9 firmware and its installer. Keep older data backups separately; new settings are not automatically converted when rolling back.

## Play the new engine

Select T1–T8 with ALGORITHM. Load a WT preset, or go to EDIT → PRESET INIT, select WAVETABLE with K1 and press EDIT. SELECT / EDIT visits its pages. End Sound Design at SAVE SOUND; OCT+ opens user-slot selection and naming. SAVE PROJECT stores the piece.

| Page | K1 | K2 | K3 | K4 |
| --- | --- | --- | --- | --- |
| WAVETABLE | TABLE | POSITION | RATE | DEPTH |
| FILTER | CUTOFF | RES | DRIVE | DRIFT |
| WAVE SHAPE | SUB | FOLD | ENV | unused |

Five original tables: DIGITAL, VOCAL, GLASS, SPECTRAL, STRINGS. POSITION morphs between frames. DEPTH controls the automatic motion. Below the minimum Hz rate, K3 selects SYNC divisions from 4BAR down to 1/32, including 8T/16T. Turn back up for Hz. Increase DEPTH to hear RATE.

SUB adds a sine one octave below. FOLD gently adds harmonics and backs off in high registers. ENV moves table position with the envelope. DRIFT is independent slow per-voice tuning movement: zero is neutral, about ±6 cents at half and ±24 cents at full. Try 20–40% for subtle movement or 60–80% for a stronger effect.

## Longer patterns and polymeter

Stop playback. SEQ → CHAIN / LIVE RECORD: K1–K4 set A–D lengths, 1–64 steps; B–D can be OFF below 1. Earlier parts must contain 64 steps to enable the next. The final active part can be shorter: A64+B32 gives 96 steps. Shortening a part disables the next parts without erasing their notes. Each part holds up to 64 steps; four full parts give 256 per track. SELECT/SEQ visits parts and other pages. PRESETS moves through steps and crosses part boundaries. During playback, NOTES follows the playing part and SELECT still browses both ways.

SEQ → PATTERN: turn LENGTH below 1 STEP to choose a compatible meter. DIV skips incompatible choices. Examples: 5/4 at 1/16 gives 20 steps; 7/8 gives 14. Active parts share the track timing; other tracks may use other lengths. Global tempo and launch clocks remain shared. While playing, LENGTH/DIV show * until the current measure ends. Stop, then SAVE PROJECT to keep your changes.

Part references use the existing shared 64-pattern bank; they do not create unlimited project storage. The web editor handles the current 64-step part, not a single 256-step grid. Use the FM-1 to create/navigate A–D and save the project for the complete piece.

## Live controls retained

Long-press GLO to latch LIVE JAM open. ALGORITHM selects T1–T8; K1–K3 control the selected engine’s key sound parameters and K4 its volume. For WAVETABLE: POSITION, CUTOFF, RES, VOLUME. The selected track’s SOLO/MUTE pair has a coloured frame; its track and sound name appear large in the footer. OCT- restores the three Live Jam sound controls on all eight tracks, preserving volume, notes, mutes and solos. Live Jam mutes/solos/reset remain immediate; PRESETS quantization is not included. Keyboard mutes/solos, ALL, FILL and TAP remain. Tap GLO to close. Long-press FX to latch live FX; K2 quantizes their start/stop and E5 FILL calls prepared conditional steps. Hold ENV for live transpose; drums are excluded. EVOLVE adds temporary scale-aware notes; K3 chooses -1/0/+1 octave, K4 duration, OCT- resets one track and OCT+ all. EVOLVE and live transpose are not saved in projects. Fill conditions apply to a whole step, including simultaneous drum hits.

## First physical test

Start with one WT INIT note, then chords. Compare SUB/FOLD/DRIFT at zero and active, then run a full piece and watch CPU for clicks or stolen notes. Save, restart and reload the sound/project. The maintainer validated the 3.9 base on FM-1 and approved this 3.9.1 frame update. Heavy effects can still overload the device.

448 existing presets plus six WT sounds = 454. Piano and original reverbs remain. USB identity: FM-1_946391. Build memory figures are in the included verification report.


## Final 3.8: LIVE JAM RESET ALL

Long-press GLO to open LIVE JAM. ALGORITHM selects the track, K1-K3 shape its sound and K4 adjusts volume. OCT- restores the three Live Jam sound controls of all eight tracks to their values when entering the page. Volumes, notes, mutes and solos are preserved. Replaced presets/engines are protected from incompatible resets. Mutes, solos and RESET ALL remain immediate; no additional Live Jam quantization is included.

## HOME and CC1 recording

HOME: PRESETS browses all sound families; the header shows P001…P454 or the user slot. K4 retains the engine parameter.

For the modulation wheel, assign MODW to CUTOFF (or another destination) in LFO → MOD with an audible depth. Select the track, press PLAY and arm REC, then move the external MIDI wheel (CC1). Disarm REC and replay hands off. SAVE PROJECT stores these step-based MODW events. This does not record pitch bend.

The reverb implementation avoids redundant work while retaining the same sound equations. No universal overload cure is claimed.
