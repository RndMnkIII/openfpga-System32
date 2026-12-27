# SPDX-License-Identifier: GPL-3.0-or-later
"""Rewrites the upstream release's texts for RndMnkIII.System32_Analogizer. Used by package.py."""
import re
import sys

REPO = "https://github.com/RndMnkIII/openfpga-System32"
ORIG = "https://github.com/mmnbass/openfpga-System32"

HEADER = """RndMnkIII.System32_Analogizer: modified version of mmnbass.System32 {version} with Analogizer support.
Core by mmnbass; Analogizer integration by RndMnkIII. NOT YET TESTED ON HARDWARE: statements below about hardware
testing refer to the original core. Video outputs, SNAC pads and per-game limits: Analogizer.md in this core's folder.
Saves go to Saves/segas32/RndMnkIII.System32_Analogizer/. To keep your progress from the original core, COPY the files
from Saves/segas32/mmnbass.System32/. This core installs next to the original and does not replace it.

"""

NOTICE = """RndMnkIII.System32_Analogizer: third-party notices

The bitstreams of this package are a modified version of mmnbass.System32 {version}. Complete corresponding source:
{repo} (tag {tag}), GNU GPL version 3 or later (LICENSE.txt).

Added Analogizer files (analogizer/rtl in that repository):
  - Analogizer layer, SNAC readers, line doubler: GPL-3.0-or-later, by RndMnkIII and contributors to the Analogizer
    framework (https://github.com/RndMnkIII/Analogizer).
  - yc_out_legacy.sv: Y/C encoder, Copyright (C) 2022 Mike Simone, GPL-2.0-or-later.
  - vga_out_sw.v, sync_fix.v, clock_divider_fract.v: video and clock helpers from the MiSTer framework.
  - dualshock_controller.v: PSX pad reader, Copyright (c) 2003-2004 Katsumi Degawa. All rights reserved.
    "This program is freeware for non-commercial use." That restriction applies to this file.

The notices of the original package follow.
==============================================================================

"""


def sub(text, pattern, repl, what, flags=0):
    text, n = re.subn(pattern, repl, text, flags=flags)
    if not n:
        sys.exit(f"notices.py: {what} not found in the upstream text")
    return text


def rewrite(core, assets, core_name, up_name, version, tag):
    edit = lambda p, fn: p.write_text(fn(p.read_text(encoding="utf-8")), encoding="utf-8")
    paths = lambda t: sub(t, re.escape(f"Assets/segas32/{up_name}/"), f"Assets/segas32/{core_name}/", "Game file folder")

    def info(t):
        # the upgrade instructions describe the original core's folders
        t = re.sub(r"^Updating from .*?(?=^ROM files \(not included\))", "", t, flags=re.S | re.M)
        t = sub(t, re.escape(f"Source code (GPL-3.0) and credits: {ORIG}."),
                f"Source code (GPL-3.0): {REPO} (tag {tag}), based on {ORIG} (credits there).", "source line")
        return HEADER.format(version=version) + t

    def notices(t):
        t = sub(t, r"\A.*?(?=^=====)", "", "notices preamble", flags=re.S | re.M)
        return NOTICE.format(version=version, repo=REPO, tag=tag) + t

    edit(core / "info.txt", info)
    edit(core / "THIRD_PARTY_NOTICES.txt", notices)
    edit(assets.parent / "common/README.txt", lambda t: HEADER.format(version=version) + paths(t))
