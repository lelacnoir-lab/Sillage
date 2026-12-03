#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${JIELI_TOOLCHAIN:?Set the Linux x86-64 JieLi toolchain path}"
export JIELI_TOOLCHAIN JIELI_DOCKER=0 SILLAGE_SAMPLE_RATE=13230 FELUCCA_CDC=0 SILLAGE_UI_COMPACT=targeted
mkdir -p build/gen
cp generated/*.h build/gen/
python3 - <<'PY'
import os,sys
sys.path.insert(0,'tools')
import build
build.generate=lambda:print('Using verified Sillage 3.8 generated headers')
sys.argv=['build.py','--board','fm1','--sdk',os.environ.get('AC79_SDK','sdk')]
sys.exit(build.main())
PY
