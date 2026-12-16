#!/usr/bin/env python3
"""Continuous control monitoring: MFA on all privileged accounts.

Rule: check that the population is complete BEFORE computing compliance. If accounts are
missing from the export, the result is NOT CONCLUSIVE, whatever percentage the export shows.

    python monitor.py                 reads data/, writes output/monitoring-report.md
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
CONTROL = "Every privileged account has MFA enabled"


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {r["account"]: r for r in csv.DictReader(f)}


def pct(rows):
    return round(100 * sum(r["mfa"] == "yes" for r in rows) / len(rows), 1) if rows else 0.0


def main():
    weeks = []
    for export_file in sorted((HERE / "data").glob("export-*.csv")):
        week = export_file.stem.replace("export-", "")
        export = read(export_file)
        source = read(HERE / "data" / f"directory-{week}.csv")
        missing = sorted(set(source) - set(export))
        no_mfa = sorted(a for a, r in source.items() if r["mfa"] != "yes")
        weeks.append({"week": week, "exported": len(export), "population": len(source),
                      "reported_pct": pct(list(export.values())), "actual_pct": pct(list(source.values())),
                      "missing_from_export": missing, "without_mfa": no_mfa,
                      "result": "NOT CONCLUSIVE" if missing else ("PASS" if not no_mfa else "FAIL")})
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    (out / "monitoring.json").write_text(json.dumps({"control": CONTROL, "data": "fictitious",
                                                     "weeks": weeks}, indent=2) + "\n", encoding="utf-8")
    L = [f"# MFA monitoring (lab, fictitious data)", "", f"Control: {CONTROL}.", "",
         "| Week | Accounts in export | Accounts in the directories | Compliance reported by the export | Actual compliance | Result |",
         "|---|---|---|---|---|---|"]
    L += [f"| {w['week']} | {w['exported']} | {w['population']} | {w['reported_pct']}% | {w['actual_pct']}% | {w['result']} |"
          for w in weeks]
    last = weeks[-1]
    L += ["", "## Latest week", "",
          f"- Missing from the export: {', '.join(last['missing_from_export']) or 'none'}",
          f"- Privileged accounts without MFA: {', '.join(last['without_mfa']) or 'none'}", ""]
    (out / "monitoring-report.md").write_text("\n".join(L), encoding="utf-8")
    for w in weeks:
        print(w["week"], f"reported {w['reported_pct']}%  actual {w['actual_pct']}%  {w['result']}")


if __name__ == "__main__":
    main()
