#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Prepare one release profile exactly as the upstream README describes, check it is the released input set, then add Analogizer.
#   prepare.sh <std|a3|fx|ana|std2|m32> <seed> <build dir>        (run from the repository root)
set -euo pipefail
P="$1"; SEED="$2"; B="$3"
TEMPLATE_REV=da3a021b1eaf742604d86d8dc9b33a6666263e6a
PIN=$P; case $P in std|a3) PIN=rel;; esac
extra=()
if [ "$P" = m32 ]; then
  # m32 was fitted with the older text of one shared file (README, "m32 only")
  cp experiments/M32-profile/fitted-source/u1_hiscore_n.sv experiments/U1-universal/rtl/u1_hiscore_n.sv
  extra=(--synth-set speedmux)
fi
mkdir -p "$B"
[ -d "$B/template" ] || git clone -q https://github.com/open-fpga/core-template.git "$B/template"
git -C "$B/template" checkout -q "$TEMPLATE_REV"
T="$PWD/$B/template/src/fpga"
python3 -B experiments/D2-pocket-top/gen_d2.py "$B/gen" --template "$T" --config rel --rel-profile "$P"
python3 -B experiments/D2-pocket-top/pocket/prepare_quartus_d2.py "$B/gen" "$B/seed$SEED" --template "$T" --seed "$SEED" \
    --microcode-pin "experiments/D2-pocket-top/reference/microcode_pin_${PIN}_public.json" "${extra[@]}"
python3 -B tools/verify_release_inputs.py --profile "$P" --project "$B/seed$SEED"
python3 -B analogizer/apply.py "$B/seed$SEED"
