#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the RndMnkIII.System32_Analogizer SD zip.
  package.py <upstream release zip> <dir with <profile>.rbf> <out dir>
Takes Game files, configuration files and JSONs from the upstream release; replaces the bitstreams. A profile without an .rbf
is left out together with the Game files that select it. std-n64.rbf, if present, is added as a seventh bitstream together
with the Chip32 loader (chip32/loader.asm), which boots it instead of std when analogizer.bin selects N64 pads."""
import datetime
import hashlib
import json
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # also under python3 -I
import notices  # noqa: E402

HERE = Path(__file__).resolve().parent.parent
UPSTREAM_SHA256 = "9695cac990d038940f12a9beb884fe8f47a4e78b35832cbce1b837a6b06ee247"
UP, CORE = "mmnbass.System32", "RndMnkIII.System32_Analogizer"
NAMES = {"std": "bitstream.rbf_r", "a3": "a3.rbf_r", "fx": "fx.rbf_r", "ana": "ana.rbf_r", "std2": "std2.rbf_r",
         "m32": "m32.rbf_r"}
REV = bytes(int(f"{b:08b}"[::-1], 2) for b in range(256))


def load(p):
    return json.loads(p.read_text())
# This core's own version (CHANGELOG.md). The release tag is an-<VERSION>.
VERSION = "0.6.0"


def save(p, d):
    p.write_text(json.dumps(d, indent=2) + "\n")


def main(zpath, rbfs, out):
    if hashlib.sha256(Path(zpath).read_bytes()).hexdigest() != UPSTREAM_SHA256:
        sys.exit("package.py: upstream release zip hash mismatch")
    stage = Path(out) / "stage"
    shutil.rmtree(stage, ignore_errors=True)
    zipfile.ZipFile(zpath).extractall(stage)
    (stage / "Cores" / UP).rename(stage / "Cores" / CORE)
    (stage / "Assets/segas32" / UP).rename(stage / "Assets/segas32" / CORE)
    core = stage / "Cores" / CORE

    c = load(core / "core.json")
    built = {p: Path(rbfs) / f"{p}.rbf" for p in NAMES if (Path(rbfs) / f"{p}.rbf").is_file()}
    if not built:
        sys.exit("package.py: no bitstreams")
    keep = set()
    entries = []
    for e in c["core"]["cores"]:
        prof = next(p for p, n in NAMES.items() if n == e["filename"])
        (core / e["filename"]).unlink()
        if prof in built:
            (core / e["filename"]).write_bytes(built[prof].read_bytes().translate(REV))
            keep.add(e["id"])
            entries.append(e)
    c["core"]["cores"] = entries
    n64 = Path(rbfs) / "std-n64.rbf"
    loader = n64.is_file() and "std" in built
    if loader:
        (core / "std_n64.rbf_r").write_bytes(n64.read_bytes().translate(REV))
        entries.append({"name": "std_n64", "id": 6, "filename": "std_n64.rbf_r"})
        c["core"]["framework"]["chip32_vm"] = "loader.bin"
        shutil.copy(HERE / "chip32/loader.bin", core / "loader.bin")
    m = c["core"]["metadata"]
    m.update(version=VERSION, platform_ids=["segas32", "analogizer"], shortname="System32_Analogizer", author="RndMnkIII",
             description="Sega System 32 with Analogizer. Based on mmnbass.System32.",
             url="https://github.com/RndMnkIII/openfpga-System32", date_release=datetime.date.today().isoformat())
    c["core"]["framework"]["hardware"]["cartridge_adapter"] = 0
    save(core / "core.json", c)

    dropped = []
    for g in sorted((stage / "Assets/segas32" / CORE).glob("*.json")):
        if load(g)["instance"]["core_select"]["id"] not in keep:
            dropped.append(g.stem)
            g.unlink()

    d = load(core / "data.json")
    if any(int(s["id"]) == 20 for s in d["data"]["data_slots"]):
        sys.exit("package.py: data slot 20 already in use upstream")
    d["data"]["data_slots"].append({"name": "Analogizer config", "id": 20, "required": False, "parameters": "0x1000000",
                                    "filename": "analogizer.bin", "extensions": ["bin"], "address": "0xF7000000"})
    save(core / "data.json", d)

    i = load(core / "interact.json")
    lst = lambda name, ident, addr, opts: {"name": name, "id": ident, "type": "list", "enabled": True, "persist": True,
                                           "address": addr, "defaultval": 0,
                                           "options": [{"value": v, "name": n} for v, n in opts]}
    i["interact"]["variables"] += [
        lst("SNAC override", 203, "0xF7000010", [(0, "analogizer.bin"), (23, "PSX multitap"), (24, "PSX multitap ana")]),
        lst("Analog YPbPr", 204, "0xF7000004", [(0, "240p"), (2, "480p (31 kHz)")])]
    save(core / "interact.json", i)

    shutil.copy(HERE / "author_icon.bin", core / "icon.bin")
    (core / "updaters.json").unlink(missing_ok=True)
    shutil.copy(HERE.parent / "analogizer/Analogizer.md", core / "Analogizer.md")
    notices.rewrite(core, stage / "Assets/segas32" / CORE, CORE, UP, m["version"], f"an-{m['version']}")
    name = f"{CORE}_{m['version']}.zip"
    with zipfile.ZipFile(Path(out) / name, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(stage.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(stage))
    note = f"Package {name}\nBitstreams: {', '.join(built)}\nMissing: {', '.join(set(NAMES) - set(built)) or 'none'}\n"
    note += "".join(f"  left out: {g}\n" for g in dropped)
    note += f"std N64 and Chip32 loader: {'yes' if loader else 'MISSING'}\n"
    (Path(out) / "PACKAGE.txt").write_text(note)
    print(note)


if __name__ == "__main__":
    main(*sys.argv[1:4])
