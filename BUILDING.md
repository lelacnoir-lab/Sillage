# Building Sillage 3.9.1

The published binary is the exact maintainer-approved file, not a CI rebuild. USB identity FM-1_946391; displayed version Sillage 3.9.1. Firmware SHA-256: c79d4af9488776caedbfe8baee9fae48deafab9de9e4b00d123bc3aa175dc840.

On Linux x86-64 use the matching JieLi pi32v2 toolchain and AC79NN SDK V1.2.1. Set JIELI_TOOLCHAIN and AC79_SDK, then run bash recompiler-fm1.sh. The script uses verified generated headers, JIELI_DOCKER=0, SILLAGE_SAMPLE_RATE=13230, FELUCCA_CDC=0 and SILLAGE_UI_COMPACT=broad. Interrupt-reachable functions remain -Os. No memory guards were relaxed. The source asset preserves the exact compiled inputs and build-sillage-391-frame-vm.sh.

Image 581556/581564 bytes; main RAM 94124/94208; pool 351728/360448 with mandatory 8192-byte reserve; RAM code/undo 31452/32512. A new build must pass the same guards. Verify with python3 tools/verify_release_391.py. Publishing uses tools/publish391.py to verify and distribute the approved bytes without recompiling. Previous releases are preserved.
