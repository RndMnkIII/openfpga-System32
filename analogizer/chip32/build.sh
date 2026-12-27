#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Reassemble loader.bin and check it.  build.sh [dir with the release's Game .json files]
# Uses ARM9/bass (devel) with Analogue's Chip32 architecture file (open-fpga/bass-chip32).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
git clone -q --depth 1 https://github.com/open-fpga/bass-chip32.git "$W/arch"
git clone -q --depth 1 -b devel https://github.com/ARM9/bass.git "$W/bass"
sed -i '1a #include <stdexcept>' "$W/bass/nall/arithmetic/natural.hpp"   # newer GCC
make -C "$W/bass/bass" -j"$(nproc)" >/dev/null
cp "$W/bass/bass/out/bass" "$W/arch/"
cp "$HERE/loader.asm" "$W/"
( cd "$W" && arch/bass loader.asm )
cp "$W/loader.bin" "$HERE/loader.bin"
if [ $# -ge 1 ]; then python3 -I "$HERE/test_loader.py" "$HERE/loader.bin" "$1"; fi
