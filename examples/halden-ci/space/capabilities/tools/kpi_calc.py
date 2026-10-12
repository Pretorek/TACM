#!/usr/bin/env python3
"""Monthly KPI summary with process-behaviour (XmR) limits. Standard library only.

    python3 capabilities/tools/kpi_calc.py summary <department> <YYYY-MM> [--baseline 2026-04:2026-06]

Reads daily values from sources/data/<department>/*.csv (columns: date,metric,value)
and the metric definitions from knowledge/shared/metrics/<metric>.md (fields: title,
unit, better: higher|lower, departments). A metric defined for the department but
missing from the data is reported as "not measured". Limits come from the baseline months: centre = mean,
limits = mean ± 2.66 × average moving range. Signals: a point outside the limits, or
8 days in a row on one side of the centre.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tacm import ROOT, read_doc  # noqa: E402

DATA = ROOT / "sources" / "data"
METRICS = ROOT / "knowledge" / "shared" / "metrics"


def load(department: str) -> dict[str, list[tuple[str, float]]]:
    series: dict[str, list[tuple[str, float]]] = {}
    for f in sorted((DATA / department).glob("*.csv")):
        with f.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                series.setdefault(row["metric"], []).append((row["date"], float(row["value"])))
    return series


def months_between(spec: str) -> tuple[str, str]:
    start, end = spec.split(":")
    return start, end


def xmr_limits(values: list[float]) -> tuple[float, float, float]:
    centre = statistics.fmean(values)
    mr = statistics.fmean(abs(b - a) for a, b in zip(values, values[1:]))
    return centre, centre - 2.66 * mr, centre + 2.66 * mr


def longest_run(values: list[float], centre: float) -> tuple[int, str]:
    best, side_best, run, side = 0, "", 0, ""
    for v in values:
        s = "above" if v > centre else "below"
        run = run + 1 if s == side else 1
        side = s
        if run > best:
            best, side_best = run, side
    return best, side_best


def describe(metric: str) -> dict:
    path = METRICS / f"{metric}.md"
    if not path.exists():
        return {"title": metric, "unit": "", "better": "higher"}
    meta, _ = read_doc(path)
    return {"title": meta.get("title", metric), "unit": meta.get("unit", ""), "better": meta.get("better", "higher")}


def summary(department: str, month: str, baseline: str | None) -> str:
    series = load(department)
    if not series:
        return f"No data in sources/data/{department}/"
    all_months = sorted({d[:7] for s in series.values() for d, _ in s})
    if baseline:
        b_start, b_end = months_between(baseline)
    else:
        b_start, b_end = all_months[0], all_months[min(2, len(all_months) - 1)]
    lines = [
        f"### {department} · {month} (baseline {b_start}..{b_end})",
        "",
        "| Metric | Month mean | Baseline | Lower limit | Upper limit | Days outside | Longest run | Signal |",
        "|---|---|---|---|---|---|---|---|",
    ]
    defined = {}
    for path in sorted(METRICS.glob("*.md")):
        if path.name == "index.md":
            continue
        meta, _ = read_doc(path)
        if department in (meta.get("departments") or []):
            defined[path.stem] = []
    for metric, points in sorted({**defined, **series}.items()):
        info = describe(metric)
        base = [v for d, v in points if b_start <= d[:7] <= b_end]
        cur = [v for d, v in points if d[:7] == month]
        if len(base) < 2 or not cur:
            lines.append(f"| {info['title']} | no data | | | | | | ⚪ not measured |")
            continue
        centre, lcl, ucl = xmr_limits(base)
        outside = [v for v in cur if v < lcl or v > ucl]
        run, side = longest_run(cur, centre)
        mean = statistics.fmean(cur)
        higher_better = info["better"] == "higher"
        signal = "🟢 stable"
        if run >= 8:
            good = (side == "above") == higher_better
            signal = "🔵 shift (better)" if good else "🔴 shift (worse)"
        elif outside:
            bad = [v for v in outside if (v < lcl) == higher_better]
            n = len(bad) or len(outside)
            signal = f"🔴 {n} day(s) outside (worse)" if bad else f"🔵 {n} day(s) outside (better)"
        unit = f" {info['unit']}" if info["unit"] else ""
        lines.append(
            f"| {info['title']} | {mean:.2f}{unit} | {centre:.2f} | {lcl:.2f} | {ucl:.2f} | "
            f"{len(outside)} of {len(cur)} | {run} {side} | {signal} |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Monthly KPI summary with XmR limits")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("summary")
    p.add_argument("department")
    p.add_argument("month", help="YYYY-MM")
    p.add_argument("--baseline", help="YYYY-MM:YYYY-MM (default: first three months)")
    args = parser.parse_args()
    print(summary(args.department, args.month, args.baseline))
    return 0


if __name__ == "__main__":
    sys.exit(main())
