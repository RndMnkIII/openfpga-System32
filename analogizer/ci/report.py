#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Resource and timing report of one fit.  report.py <output_files dir> <profile>
Fails (exit 1) on negative slack in the PLL clocks or clk_74a, any analysis, any corner. Board I/O slack is listed only."""
import json
import re
import sys
from pathlib import Path

out, prof = Path(sys.argv[1]), sys.argv[2]
fit = (out / "ga2_d2.fit.summary").read_text()
sta = (out / "ga2_d2.sta.summary").read_text()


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
