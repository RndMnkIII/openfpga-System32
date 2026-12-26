#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Resource and timing report of one fit.  report.py <output_files dir> <profile>
Fails (exit 1) on negative slack in the PLL clocks or clk_74a, any analysis, any corner. Board I/O slack is listed only."""
import json
import re
import sys
from pathlib import Path

out, prof = Path(sys.argv[1]), sys.argv[2]


def read(name):
    p = out / name
    return p.read_text(errors="replace") if p.is_file() else ""


# Analogizer's share, by entity: from the fit report if the design fitted, else from synthesis
for rpt, title in (("ga2_d2.fit.rpt", "Fitter Resource Utilization by Entity"),
                   ("ga2_d2.map.rpt", "Analysis & Synthesis Resource Utilization by Entity")):
    lines = read(rpt).splitlines()
    at = [i for i, x in enumerate(lines) if x.startswith("; " + title)]
    if at:
        table = lines[at[-1]:]
        head = next(x for x in table if "Compilation Hierarchy Node" in x)
        cols = [c.strip() for c in head.split(";")[1:-1]]
        want = [i for i, c in enumerate(cols) if re.match(r"ALMs needed|Combinational ALUTs|Dedicated Logic|DSP Blocks", c)]
        print(f"### {prof}: Analogizer resources ({title.split()[0]})\n")
        print("| Entity | " + " | ".join(cols[i] for i in want) + " |")
        print("|---" * (len(want) + 1) + "|")
        for x in table:
            c = [v.strip() for v in x.split(";")[1:-1]]
            if len(c) == len(cols) and "analogizer" in c[0].lower():
                depth = len(x.split(";")[1]) - len(x.split(";")[1].lstrip())
                print("| " + "&nbsp;" * depth + c[0].split(":")[0].lstrip("|") + " | " + " | ".join(c[i] for i in want) + " |")
        print()
        break
fit, sta = read("ga2_d2.fit.summary"), read("ga2_d2.sta.summary")
if not sta:
    print(f"## {prof}: no timing report (the build stopped earlier)")
    sys.exit(1)


def use(key):
    m = re.search(rf"{re.escape(key)}\s*:\s*([\d,]+) / ([\d,]+)", fit)
    return (int(m[1].replace(",", "")), int(m[2].replace(",", ""))) if m else (0, 0)


res = {"ALM": use("Logic utilization (in ALMs)"), "M10K": use("Total RAM Blocks"), "DSP": use("Total DSP Blocks")}
rows = re.findall(r"Type\s*:\s*(.*?) '(.*?)'\s*\nSlack\s*:\s*(-?[\d.]+)", sta)
if not rows:
    sys.exit("report.py: no timing rows in sta.summary")
worst = {}
for kind, clk, slack in rows:
    k = (re.sub(r".*Model ", "", kind), clk)
    worst[k] = min(float(slack), worst.get(k, 1e9))
internal = lambda c: "PLL_OUTPUT_COUNTER" in c or c == "clk_74a"
bad = {k: v for k, v in worst.items() if v < 0 and internal(k[1])}
io = {k: v for k, v in worst.items() if v < 0 and not internal(k[1])}

md = [f"## {prof}: timing {'FAIL' if bad else 'OK'}", "", "| Resource | Used | Total | % |", "|---|---:|---:|---:|"]
md += [f"| {n} | {u} | {t} | {100 * u / t:.1f} |" for n, (u, t) in res.items() if t]
md += ["", "| Analysis | Clock | Worst slack (ns) |", "|---|---|---:|"]
for (kind, clk), v in sorted(worst.items(), key=lambda x: x[1])[:12]:
    md.append(f"| {kind} | `{clk.split('|')[-2] if '|' in clk else clk}` | {v:.3f} |")
if io:
    md += ["", f"Board I/O paths with negative slack (not gated, as upstream): {len(io)}"]
text = "\n".join(md) + "\n"
print(text)
(out / f"report_{prof}.md").write_text(text)
(out / f"status_{prof}.json").write_text(json.dumps({"profile": prof, "timing_ok": not bad, **{k: v[0] for k, v in res.items()}}))
sys.exit(1 if bad else 0)
