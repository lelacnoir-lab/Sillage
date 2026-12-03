# Building Sillage 3.8

The published binary is the exact maintainer-approved file, not a CI rebuild. Identity: FM-1_946380; internal version: Sillage 3.8.
Firmware SHA-256: 1b121d74d4b0916a69f4a4576b8e48ec870f1398113818c65ab48947b83ee112.

On Linux x86-64 use the matching JieLi pi32v2 toolchain and AC79 SDK. Set JIELI_TOOLCHAIN and AC79_SDK, then run bash recompiler-fm1.sh. The script uses verified generated headers, JIELI_DOCKER=0, SILLAGE_SAMPLE_RATE=13230, FELUCCA_CDC=0 and SILLAGE_UI_COMPACT=targeted. No memory limits or guards were relaxed. The release source archive preserves the exact compiled source inputs and includes build-sillage-38-vm.sh for the original build command.

Verify the approved firmware, matching source inputs and installer without rebuilding: python3 tools/verify_release_38.py. Sources are pinned in releases/v3.8.0/manifest.json (line endings normalized for Git verification). A rebuilt binary must be tested separately before replacing the approved firmware. Native/browser tests do not certify hardware CPU load.

Memory: app 580900/581564 bytes; main RAM 94124/94208; pool 351780/360448 with the required 8192-byte reserve intact; RAM code/undo 31436/32512. Heavy wavetable/effect combinations remain a known hardware load limit.
