# Sillage 3.9.1

Sillage by T-TAURI is an eight-track groovebox for the M-VAVE FM-1, based on Skiff and Felucca. This release publishes the exact maintainer-approved firmware and complete installation ZIP, without rebuilding the validated binary.

## Changes since the published 3.8

- **Clearer LIVE JAM:** the selected T1–T8 SOLO/MUTE pair has a coloured frame. The track and sound name are larger in the footer. ALGORITHM selects the track; K1–K3 shape its sound and K4 keeps volume. Pressing GLO again closes the latched page reliably, including after another long press.
- **HOME preset browsing:** PRESETS crosses all sound families instead of getting trapped in BASS. The header shows the preset number. K4 retains its engine parameter.
- **Flexible linked-part lengths:** while stopped, CHAIN / LIVE RECORD K1–K4 set A–D lengths up to 64 steps each. Earlier parts must be 64 steps to enable the next; the final active part may be shorter. Example: A64 + B32 = 96 steps. Shortening a part disables following parts without erasing their notes. Lengths follow into the sequencer and project storage.
- **Record MIDI modulation wheel (CC1):** assign MODW to a destination such as cutoff, then record wheel movements on the selected, armed, playing track. The step automation replays and is saved with the project. This is CC1 modulation, not pitch-bend recording.
- **Reverb processing made more economical:** Hall/Stadium avoid redundant memory passes; zero predelay skips an unused read while maintaining history. The effect equations and integer output are preserved. No new reverb model or guaranteed CPU-overload cure is claimed.

The coloured track frame is the only functional addition from the validated private 3.9 to 3.9.1. Experimental PRESETS quantization for Live Jam is not included: mutes, solos and RESET ALL remain immediate. Quantized FX HOLD remains available.

## The Sillage foundation

8 tracks, up to 256 steps per track through A–B–C–D, polymeter, 454 factory presets (448 plus six WAVETABLE presets), five original WAVETABLE banks with morphing, tempo-synced modulation, SUB, gentle FOLD and DRIFT. EVOLVE, Sound Design / SAVE SOUND, live transpose, FX HOLD and Fill, bar editing, automation, parameter locks, SONG, groove, four-band track EQ, Juno Chorus I/II, ping-pong delay, Final Master and web editor with A/B comparison are retained.

## Installation and guides

Use the [web installer](https://lelacnoir-lab.github.io/Sillage/installer.html), or download **Sillage-3.9.1.zip**, extract everything and open **Installer Sillage 3.9.1.html** in desktop Chrome/Edge. Back up projects, presets and samples. Keep USB connected until installation completes. The ZIP includes the exact validated 3.9 rollback.

[Overview](https://lelacnoir-lab.github.io/Sillage/) · [Web editor](https://lelacnoir-lab.github.io/Sillage/editor.html) · [Demo](https://lelacnoir-lab.github.io/Sillage/demo.html) · [English quick start](https://lelacnoir-lab.github.io/Sillage/quick-start-3.9.1.md) · [French reference manual](https://lelacnoir-lab.github.io/Sillage/manual-3.9.1.md)

The release asset **Sillage.fwsc** is identical to the firmware in the ZIP and installer. SHA-256: `c79d4af9488776caedbfe8baee9fae48deafab9de9e4b00d123bc3aa175dc840`. Displayed version: **Sillage 3.9.1**. USB identity: **FM-1_946391**.

Native build/package checks pass. Image 581556/581564 bytes; main RAM 94124/94208; RAM code/undo 31452/32512; pool 351728/360448 with the mandatory 8192-byte reserve retained. The FM-1 remains limited hardware: demanding combinations can still overload it. Browser timings do not measure FM-1 CPU load. Target: FM-1; no new Bluetooth or SMK-37 compatibility claim.

EVOLVE and live transpose remain temporary controls. Fill conditions concern a whole step. The web editor handles the currently loaded 64-step part; use the FM-1 for linked-part navigation. Previous releases are preserved.

## Français

Cette mise à jour reprend la 3.9 validée et ajoute le cadre de piste dans LIVE JAM. Depuis la 3.8 publiée : navigation HOME corrigée avec numéro de preset, fermeture GLO fiabilisée, nom du son agrandi, longueurs A–D réglables, enregistrement de la molette CC1 et traitement des réverbes plus économique à sortie audio inchangée. Les mutes, solos et RESET ALL restent immédiats : pas de nouvelle grille PRESETS. La quantification FX HOLD existante reste disponible.

Merci à tous les utilisateurs pour leurs essais et leurs retours !

**Sillage by T-TAURI — based on Skiff and Felucca — GPL-3.0-only.**
