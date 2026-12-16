"""Build a static GRC dashboard (one HTML file) from the portfolio's own data.

Inputs (all in this repository):
  * 03-security-grc/iso27001-gap-analysis.xlsx   control status and maturity
  * 03-security-grc/risk-register.xlsx           inherent and residual risk
  * 03-security-grc/audit-cycle/audit-workpapers.xlsx   audit findings
  * 03-security-grc/tprm/tprm-register.xlsx      supplier tiers and assessments
  * 01-privacy/ropa-vitaclin.xlsx and ripd-dpia-*.md    DPIA coverage
  * evidence JSON written by 04-grc-engineering/evidence-collector (--json)

Output: dashboard.html (no external requests, no JavaScript libraries).

Usage:
  pip install -r requirements.txt
  python build_dashboard.py [--evidence evidence.json] [--as-of YYYY-MM-DD] [--out dashboard.html]

Excel formulas written by openpyxl have no stored result, so every score is
recomputed here from the input columns.
"""
import argparse
import datetime as dt
import glob
import html
import json
import os
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# Targets and thresholds. They are the author's choices for the exercise.
TARGET_MATURITY = 3          # "defined" on the 0 to 5 scale
EVIDENCE_MAX_AGE_DAYS = 35   # a monthly run plus a few days of slack
HIGH_SCORE = 15              # same scale as the risk register
RISK_APPETITE = "No residual High risk is accepted"


def esc(x):
    return html.escape(str(x), quote=True)


def rows(path, sheet, min_row=2):
    ws = openpyxl.load_workbook(path, data_only=False)[sheet]
    return [r for r in ws.iter_rows(min_row=min_row, values_only=True) if r[0]]


def as_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


def level(score):
    return "High" if score >= 15 else "Medium" if score >= 8 else "Low"


# ------------------------------------------------------------------ data
def load(evidence_path, as_of):
    d = {"as_of": as_of}
    gap = rows(ROOT / "03-security-grc/iso27001-gap-analysis.xlsx", "Gap analysis")
    d["controls"] = gap
    d["status_counts"] = {s: sum(1 for r in gap if r[3] == s) for s in
                          ("Implemented", "Partially implemented", "Not implemented", "Not applicable")}
    scored = [r for r in gap if r[4] is not None]
    d["avg_maturity"] = sum(r[4] for r in scored) / len(scored)
    d["theme_maturity"] = {}
    for theme in ("Organizational", "People", "Physical", "Technological"):
        vals = [r[4] for r in gap if r[2] == theme and r[4] is not None]
        d["theme_maturity"][theme] = (sum(vals) / len(vals) if vals else None, len(vals),
                                      sum(1 for r in gap if r[2] == theme))

    risks = []
    for r in rows(ROOT / "03-security-grc/risk-register.xlsx", "Risk register"):
        inh, res = r[6] * r[7], r[14] * r[15]
        risks.append({"id": r[0], "name": r[2], "inh": inh, "res": res, "due": as_date(r[13]), "status": r[18]})
    d["risks"] = risks

    findings = []
    for r in rows(ROOT / "03-security-grc/audit-cycle/audit-workpapers.xlsx", "Findings"):
        findings.append({"id": r[0], "control": r[2], "rating": r[3], "risk": r[4], "owner": r[10],
                         "due": as_date(r[11]), "status": r[13]})
    d["findings"] = findings

    sup = []
    for r in rows(ROOT / "03-security-grc/tprm/tprm-register.xlsx", "Register"):
        score = r[5] + r[6] + r[7]
        sup.append({"id": r[0], "name": r[1], "tier": "Tier 1" if score >= 7 else "Tier 2" if score >= 5 else "Tier 3",
                    "dpa": r[10], "assessed": bool(r[13]), "status": r[15]})
    d["suppliers"] = sup

    ropa = rows(ROOT / "01-privacy/ropa-vitaclin.xlsx", "ROPA")
    d["ropa_n"] = len(ropa)
    d["dpia_required"] = sum(1 for r in ropa if r[17] == "Yes")
    d["dpia_done"] = len([p for p in glob.glob(str(ROOT / "01-privacy/ripd-dpia-*.md"))])
    policies = [p for p in glob.glob(str(ROOT / "03-security-grc/policies/*.md")) if not p.endswith("README.md")]
    d["policies_planned"] = 9
    d["policies_drafted"] = len(policies)
    # A policy counts as approved only if its status line says so.
    d["policies_done"] = sum(1 for p in policies
                             if "| Status | Approved" in Path(p).read_text(encoding="utf-8"))

    ev = None
    if evidence_path and Path(evidence_path).exists():
        ev = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    d["evidence"] = ev
    return d


# ------------------------------------------------------------------ KRIs
def kri_tiles(d):
    t, today = [], d["as_of"]
    open_risks = [r for r in d["risks"] if r["status"] != "Closed"]
    open_f = [f for f in d["findings"] if f["status"] != "Closed"]
    majors = [f for f in open_f if f["rating"] == "Major nonconformity"]

    def state(n, overdue=0):
        return "critical" if overdue else ("warning" if n else "good")

    res_high = sum(1 for r in d["risks"] if r["res"] >= HIGH_SCORE)
    t.append(("Residual High risks", res_high, f"of {len(d['risks'])} risks", "critical" if res_high else "good", RISK_APPETITE))
    over_m = sum(1 for f in majors if f["due"] and f["due"] < today)
    nxt = min((f["due"] for f in majors if f["due"]), default=None)
    t.append(("Open major nonconformities", len(majors), "audit findings", state(len(majors), over_m),
              f"Target 0. Next due {nxt}" if nxt else "Target 0"))
    over = sum(1 for f in open_f if f["due"] and f["due"] < today) + sum(1 for r in open_risks if r["due"] and r["due"] < today)
    t.append(("Overdue actions", over, "findings and risk actions", "critical" if over else "good", "Target 0, checked against the as-of date"))
    t1 = [s for s in d["suppliers"] if s["tier"] == "Tier 1"]
    t1n = [s for s in t1 if not s["assessed"]]
    t.append(("Tier 1 suppliers not assessed", len(t1n), f"of {len(t1)} Tier 1", state(len(t1n)), "Target 0. First reviews due 2027-03-31"))
    miss = d["dpia_required"] - d["dpia_done"]
    t.append(("DPIAs missing", max(miss, 0), f"of {d['dpia_required']} required", state(max(miss, 0)), "Target 0. Other required rows are marked in the ROPA"))
    ev = d["evidence"]
    if ev:
        fails, warns = ev["summary"].get("FAIL", 0), ev["summary"].get("WARN", 0)
        stt = "critical" if fails else ("warning" if warns else "good")
        t.append(("Failing automated checks", fails, f"{warns} warning(s), {sum(ev['summary'].values())} checks", stt, "Target 0 FAIL"))
        age = (today - as_date(ev["generated"])).days
        t.append(("Evidence age", age, "days since last run", "good" if age <= EVIDENCE_MAX_AGE_DAYS else "critical",
                  f"Target at most {EVIDENCE_MAX_AGE_DAYS} days"))
    return t


# ------------------------------------------------------------------ rendering
ICON = {
    "good": '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="var(--good)"/><path d="M4.5 8.3l2.3 2.3 4.7-4.9" fill="none" stroke="#0b0b0b" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "warning": '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1.5l7 12.5H1z" fill="var(--warning)" stroke="var(--warning)" stroke-width="1.5" stroke-linejoin="round"/><path d="M8 6v3.5M8 11.4v.2" stroke="#0b0b0b" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "critical": '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="var(--critical)"/><path d="M5.2 5.2l5.6 5.6M10.8 5.2l-5.6 5.6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>',
}
LABEL = {"good": "On target", "warning": "Watch", "critical": "Off target"}


def tile(name, value, unit, st, note):
    return (f'<div class="tile" role="group" aria-label="{esc(name)}: {value} {esc(unit)}, {LABEL[st]}">'
            f'<div class="tl">{esc(name)}</div><div class="tv">{value}</div><div class="tu">{esc(unit)}</div>'
            f'<div class="ts">{ICON[st]}<span>{LABEL[st]}</span></div><div class="tn">{esc(note)}</div></div>')


def table(headers, body, caption):
    th = "".join(f"<th>{esc(h)}</th>" for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body)
    return f'<details class="tv-view"><summary>Table view</summary><table><caption>{esc(caption)}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></details>'


def status_bar(d):
    sc = d["status_counts"]
    total = sum(sc.values())
    spec = [("Implemented", "good", "#0b0b0b"), ("Partially implemented", "warning", "#0b0b0b"),
            ("Not implemented", "critical", "#ffffff"), ("Not applicable", "na", "#ffffff")]
    segs, legend, body = [], [], []
    for name, key, ink in spec:
        n = sc[name]
        pct = 100 * n / total
        label = f"{pct:.0f}%" if pct >= 9 else ""
        tip = f"{name}: {n} of {total} controls ({pct:.0f}%)"
        segs.append(f'<div class="seg s-{key}" style="flex:{n} 0 0;color:{ink}" tabindex="0" data-tip="{esc(tip)}" aria-label="{esc(tip)}">{label}</div>')
        legend.append(f'<span class="lg"><i class="sw s-{key}"></i>{esc(name)}</span>')
        body.append([esc(name), n, f"{pct:.0f}%"])
    return (f'<div class="segbar" role="img" aria-label="Control status, {total} controls">{"".join(segs)}</div>'
            f'<div class="legend">{"".join(legend)}</div>' + table(["Status", "Controls", "Share"], body, "Control status"))


def maturity_bars(d):
    W, H, left, right, rowh = 560, 0, 150, 60, 40
    items = list(d["theme_maturity"].items())
    H = 24 + rowh * len(items) + 30
    x = lambda v: left + (W - left - right) * v / 5
    g = []
    for v in range(0, 6):
        g.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="14" y2="{14 + rowh * len(items)}" class="grid"/>'
                 f'<text x="{x(v):.1f}" y="{14 + rowh * len(items) + 16}" class="ax" text-anchor="middle">{v}</text>')
    bars, body = [], []
    for i, (theme, (avg, n, tot)) in enumerate(items):
        y = 14 + i * rowh + 8
        g.append(f'<text x="{left - 10}" y="{y + 12}" class="lab" text-anchor="end">{esc(theme)}</text>')
        if avg is None:
            g.append(f'<text x="{x(0) + 6}" y="{y + 12}" class="ax">Not applicable ({tot} controls excluded)</text>')
            body.append([esc(theme), "n/a", f"0 of {tot}"])
            continue
        w = max(x(avg) - x(0), 2)
        tip = f"{theme}: average maturity {avg:.1f} of 5, from {n} of {tot} controls"
        bars.append(f'<path d="M{x(0):.1f},{y} H{x(0) + w - 4:.1f} a4,4 0 0 1 4,4 V{y + 12} a4,4 0 0 1 -4,4 H{x(0):.1f} Z" class="bar" tabindex="0" data-tip="{esc(tip)}"/>'
                    f'<text x="{x(0) + w + 6:.1f}" y="{y + 12}" class="val">{avg:.1f}</text>')
        body.append([esc(theme), f"{avg:.1f}", f"{n} of {tot}"])
    tx = x(TARGET_MATURITY)
    ref = (f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="8" y2="{14 + rowh * len(items)}" class="ref"/>'
           f'<text x="{tx + 4:.1f}" y="8" class="ax">Target {TARGET_MATURITY}</text>')
    svg = (f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Average maturity by theme, target {TARGET_MATURITY}">'
           f'{"".join(g)}{ref}{"".join(bars)}</svg>')
    return svg + table(["Theme", "Average maturity (0 to 5)", "Controls scored"], body, "Maturity by theme")


def risk_dumbbell(d):
    items = sorted(d["risks"], key=lambda r: (-r["inh"], r["id"]))
    W, left, right, rowh = 860, 320, 30, 26
    top = 26
    H = top + rowh * len(items) + 30
    x = lambda v: left + (W - left - right) * v / 25
    g = []
    for v in (0, 5, 10, 15, 20, 25):
        g.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top - 6}" y2="{top + rowh * len(items)}" class="grid"/>'
                 f'<text x="{x(v):.1f}" y="{top + rowh * len(items) + 16}" class="ax" text-anchor="middle">{v}</text>')
    marks, body = [], []
    for i, r in enumerate(items):
        y = top + i * rowh + rowh / 2
        g.append(f'<text x="{left - 10}" y="{y + 4:.1f}" class="lab" text-anchor="end">{esc(r["id"])} {esc(r["name"])}</text>')
        tip = f'{r["id"]} {r["name"]}: inherent {r["inh"]} ({level(r["inh"])}), residual {r["res"]} ({level(r["res"])})'
        marks.append(f'<g tabindex="0" data-tip="{esc(tip)}"><line x1="{x(r["res"]):.1f}" x2="{x(r["inh"]):.1f}" y1="{y}" y2="{y}" class="conn"/>'
                     f'<circle cx="{x(r["inh"]):.1f}" cy="{y}" r="5" class="before"/><circle cx="{x(r["res"]):.1f}" cy="{y}" r="5" class="after"/>'
                     f'<rect x="{x(min(r["res"], r["inh"])) - 8:.1f}" y="{y - rowh / 2}" width="{x(max(r["res"], r["inh"])) - x(min(r["res"], r["inh"])) + 16:.1f}" height="{rowh}" fill="transparent"/></g>')
        body.append([esc(r["id"]), esc(r["name"]), r["inh"], level(r["inh"]), r["res"], level(r["res"])])
    hx = x(HIGH_SCORE)
    ref = (f'<line x1="{hx:.1f}" x2="{hx:.1f}" y1="{top - 10}" y2="{top + rowh * len(items)}" class="ref"/>'
           f'<text x="{hx + 4:.1f}" y="{top - 12}" class="ax">High from {HIGH_SCORE}</text>')
    legend = '<div class="legend"><span class="lg"><svg width="14" height="14"><circle cx="7" cy="7" r="5" class="before"/></svg>Inherent</span><span class="lg"><svg width="14" height="14"><circle cx="7" cy="7" r="5" class="after"/></svg>Residual (after the action plan)</span></div>'
    svg = (f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Inherent and residual score for {len(items)} risks, High from {HIGH_SCORE}">'
           f'{"".join(g)}{ref}{"".join(marks)}</svg>')
    return svg + legend + table(["ID", "Risk area", "Inherent", "Level", "Residual", "Level"], body, "Risk scores")


def meters(d):
    sup = d["suppliers"]
    t1 = [s for s in sup if s["tier"] == "Tier 1"]
    items = [
        ("Controls assessed", len(d["controls"]), 93),
        ("Risks with an action plan and due date", sum(1 for r in d["risks"] if r["due"]), len(d["risks"])),
        ("Audit findings closed", sum(1 for f in d["findings"] if f["status"] == "Closed"), len(d["findings"])),
        ("Suppliers assessed", sum(1 for s in sup if s["assessed"]), len(sup)),
        ("Tier 1 suppliers assessed", sum(1 for s in t1 if s["assessed"]), len(t1)),
        ("DPIAs done for required processing", d["dpia_done"], d["dpia_required"]),
        ("Policies drafted", d["policies_drafted"], d["policies_planned"]),
        ("Policies approved", d["policies_done"], d["policies_planned"]),
    ]
    out, body = [], []
    for name, n, tot in items:
        pct = 0 if not tot else 100 * n / tot
        tip = f"{name}: {n} of {tot} ({pct:.0f}%)"
        out.append(f'<div class="mrow" tabindex="0" data-tip="{esc(tip)}"><div class="mname">{esc(name)}</div>'
                   f'<div class="mtrack"><div class="mfill" style="width:{pct:.1f}%"></div></div><div class="mfig">{n} of {tot}</div></div>')
        body.append([esc(name), n, tot, f"{pct:.0f}%"])
    return "".join(out) + table(["Measure", "Done", "Total", "Share"], body, "Programme delivery")


def findings_table(d):
    order = {"Major nonconformity": 0, "Minor nonconformity": 1, "Opportunity for improvement": 2}
    fs = sorted(d["findings"], key=lambda f: (order.get(f["rating"], 9), f["due"] or dt.date.max))
    head = "".join(f"<th>{h}</th>" for h in ("Finding", "Control", "Rating", "Owner", "Due", "Days left", "Status"))
    body = ""
    for f in fs:
        left = (f["due"] - d["as_of"]).days if f["due"] else ""
        st = "good" if f["status"] == "Closed" else ("critical" if f["due"] and f["due"] < d["as_of"] else "warning")
        body += (f"<tr><td>{esc(f['id'])}</td><td>{esc(f['control'])}</td><td>{esc(f['rating'])}</td><td>{esc(f['owner'])}</td>"
                 f"<td>{f['due']}</td><td class='num'>{left}</td><td>{ICON[st]} {esc(f['status'])}</td></tr>")
    return f'<table class="grid-table"><caption>Audit findings, most serious first</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def evidence_table(d):
    ev = d["evidence"]
    if not ev:
        return '<p class="muted">No evidence file found. Run the collector with --json and pass it with --evidence.</p>'
    icon = {"PASS": "good", "WARN": "warning", "FAIL": "critical"}
    body = "".join(f"<tr><td>{esc(r['check'])}</td><td>{ICON[icon[r['status']]]} {esc(r['status'])}</td><td>{esc(r['evidence'])}</td><td>{esc(r['control'])}</td></tr>"
                   for r in sorted(ev["results"], key=lambda r: ["FAIL", "WARN", "PASS"].index(r["status"])))
    return (f'<table class="grid-table"><caption>Automated checks on {esc(ev["target"])}</caption><thead><tr><th>Check</th><th>Status</th><th>Evidence</th><th>ISO/IEC 27002 control</th></tr></thead><tbody>{body}</tbody></table>')


CSS = """
.viz-root{color-scheme:light;--surface:#fff;--page:#f9f9f9;--ink:#191919;--ink2:#666;--grid:#e7e7e7;--axis:#c2c2c2;--accent:#257de0;--track:#cce3fd;--good:#0aac23;--warning:#fbb315;--critical:#dc3c3d;--na:#c2c2c2;--ring:rgba(11,11,11,.10)}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface:#191919;--page:#0b0b0b;--ink:#efefef;--ink2:#9c9c9c;--grid:#303030;--axis:#474747;--accent:#338ced;--track:#0e3d7e;--na:#474747;--ring:rgba(255,255,255,.10)}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface:#191919;--page:#0b0b0b;--ink:#efefef;--ink2:#9c9c9c;--grid:#303030;--axis:#474747;--accent:#338ced;--track:#0e3d7e;--na:#474747;--ring:rgba(255,255,255,.10)}
*{box-sizing:border-box}body{margin:0;background:var(--page,#f9f9f9)}
.viz-root{background:var(--page);color:var(--ink);font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;padding:24px;min-height:100vh}
.wrap{max-width:1120px;margin:0 auto}
header{display:flex;justify-content:space-between;gap:16px;align-items:flex-start;flex-wrap:wrap;margin-bottom:12px}
h1{font-size:22px;margin:0 0 4px;font-weight:600}h2{font-size:15px;margin:0 0 4px;font-weight:600}
.sub,.muted,.tl,.tu,.tn,.ax,.mname{color:var(--ink2)}
.banner{border:1px solid var(--ring);background:var(--surface);border-radius:8px;padding:10px 12px;margin:0 0 16px}
.banner b{font-weight:600}
button.theme{border:1px solid var(--axis);background:var(--surface);color:var(--ink);border-radius:6px;padding:6px 10px;font:inherit;cursor:pointer}
.hero{display:grid;grid-template-columns:minmax(220px,280px) 1fr;gap:16px;margin-bottom:16px}
@media (max-width:760px){.hero{grid-template-columns:1fr}}
.card{background:var(--surface);border:1px solid var(--ring);border-radius:12px;padding:16px}.hero>.card{align-self:start}
.herof{font-size:64px;line-height:1;font-weight:600;margin:6px 0}
.herof small{font-size:22px;color:var(--ink2);font-weight:400}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.tile{background:var(--surface);border:1px solid var(--ring);border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.tl{font-size:13px}.tv{font-size:34px;font-weight:600;line-height:1.1}.tu,.tn{font-size:12px}
.ts{display:flex;align-items:center;gap:6px;font-size:13px;margin-top:4px}
.ico{width:14px;height:14px;flex:none;vertical-align:-2px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:16px;margin-bottom:16px}
@media (max-width:520px){.grid2{grid-template-columns:1fr}}
.full{margin-bottom:16px}
.segbar{display:flex;gap:2px;height:28px;margin:12px 0 8px}
.seg{display:flex;align-items:center;padding-left:8px;border-radius:4px;font-size:12px;font-weight:600;min-width:0;overflow:visible;white-space:nowrap}
.s-good{background:var(--good)}.s-warning{background:var(--warning)}.s-critical{background:var(--critical)}.s-na{background:var(--na)}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12px;color:var(--ink2);margin:6px 0 8px}
.lg{display:inline-flex;align-items:center;gap:6px}.sw{width:12px;height:12px;border-radius:3px;display:inline-block}
svg.chart{width:100%;height:auto;display:block}
.grid{stroke:var(--grid);stroke-width:1}.ref{stroke:var(--ink2);stroke-width:1.5;stroke-dasharray:6 4}
.ax{font-size:11px;fill:var(--ink2)}.lab{font-size:12px;fill:var(--ink)}.val{font-size:12px;fill:var(--ink);font-weight:600}
.bar{fill:var(--accent)}.conn{stroke:var(--axis);stroke-width:2}
.before{fill:var(--surface);stroke:var(--ink2);stroke-width:2}.after{fill:var(--accent);stroke:var(--surface);stroke-width:2}
.mrow{display:grid;grid-template-columns:minmax(150px,1.2fr) 2fr 70px;gap:12px;align-items:center;padding:6px 0}
.mtrack{height:8px;border-radius:4px;background:var(--track);overflow:hidden}.mfill{height:100%;background:var(--accent);border-radius:4px}
.mfig{text-align:right;font-variant-numeric:tabular-nums}
details.tv-view{margin-top:8px;font-size:12px}details summary{cursor:pointer;color:var(--ink2)}
table{border-collapse:collapse;width:100%;font-size:13px}caption{text-align:left;color:var(--ink2);padding:6px 0;font-size:12px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--grid);vertical-align:top}th{font-weight:600}
td.num{text-align:right;font-variant-numeric:tabular-nums}
.grid-table{margin-top:4px}
#tip{position:fixed;z-index:9;pointer-events:none;background:var(--ink);color:var(--surface);border-radius:6px;padding:6px 8px;font-size:12px;max-width:320px;display:none}
[data-tip]:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
footer{color:var(--ink2);font-size:12px;margin-top:16px}
@media (forced-colors:active){.seg,.bar,.mtrack,.mfill,.tile,.card{forced-color-adjust:auto;border:1px solid CanvasText}}
@media print{.viz-root{background:#fff}button.theme{display:none}}
"""

JS = """
(function(){var tip=document.getElementById('tip');
function show(e){var t=e.currentTarget.getAttribute('data-tip');if(!t)return;tip.textContent=t;tip.style.display='block';move(e)}
function move(e){var x=(e.clientX||e.currentTarget.getBoundingClientRect().left)+12,y=(e.clientY||e.currentTarget.getBoundingClientRect().top)+12;
tip.style.left=Math.min(x,window.innerWidth-tip.offsetWidth-8)+'px';tip.style.top=Math.min(y,window.innerHeight-tip.offsetHeight-8)+'px'}
function hide(){tip.style.display='none'}
document.querySelectorAll('[data-tip]').forEach(function(el){el.addEventListener('mouseenter',show);el.addEventListener('mousemove',move);el.addEventListener('mouseleave',hide);el.addEventListener('focus',show);el.addEventListener('blur',hide)});
var b=document.getElementById('theme'),modes=['auto','light','dark'],i=0;
b.addEventListener('click',function(){i=(i+1)%3;var m=modes[i];if(m==='auto')document.documentElement.removeAttribute('data-theme');else document.documentElement.setAttribute('data-theme',m);b.textContent='Theme: '+m})})();
"""


def render(d):
    ev = d["evidence"]
    src = ev.get("source", "unknown") if ev else "none"
    if src == "live":
        banner = f"<b>Evidence checks:</b> live run of the collector on {esc(ev['target'])} at {esc(ev['generated'])}."
    elif ev:
        banner = (f"<b>Evidence checks come from a sample file (source: {esc(src)}), not a real run.</b> "
                  "Run the collector with <code>--json</code> against a site and repository you are authorised to assess, and rebuild.")
    else:
        banner = "<b>No evidence file.</b> Automated check indicators are hidden."
    kris = "".join(tile(*k) for k in kri_tiles(d))
    n_open_inh = sum(1 for r in d["risks"] if r["inh"] >= HIGH_SCORE)
    n_open_res = sum(1 for r in d["risks"] if r["res"] >= HIGH_SCORE)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GRC dashboard: VitaClin (fictitious)</title><style>{CSS}</style></head>
<body><div class="viz-root"><div class="wrap">
<header><div><h1>GRC dashboard: VitaClin (fictitious)</h1>
<div class="sub">As of {d['as_of']}. Built by build_dashboard.py from the gap analysis, risk register, audit workpapers, TPRM register, ROPA and the collector's JSON.</div></div>
<button class="theme" id="theme" type="button">Theme: auto</button></header>
<div class="banner" role="note">Fictitious company and simulated data. {banner}</div>

<section class="hero"><div class="card"><h2>Average control maturity</h2>
<div class="herof">{d['avg_maturity']:.1f}<small> / 5</small></div>
<div class="muted">Across {sum(1 for c in d['controls'] if c[4] is not None)} applicable ISO/IEC 27002 controls. Target {TARGET_MATURITY} (defined).</div></div>
<div><h2>Key risk indicators</h2><div class="tiles">{kris}</div></div></section>

<section class="grid2">
<div class="card"><h2>Control status</h2><div class="muted">{len(d['controls'])} controls of ISO/IEC 27001 Annex A</div>{status_bar(d)}</div>
<div class="card"><h2>Maturity by theme</h2><div class="muted">Average of scored controls, 0 to 5</div>{maturity_bars(d)}</div>
</section>

<section class="card full"><h2>Risk scores: before and after the action plan</h2>
<div class="muted">{len(d['risks'])} risks. High inherent: {n_open_inh}. High residual: {n_open_res}. Appetite: {esc(RISK_APPETITE.lower())}.</div>{risk_dumbbell(d)}</section>

<section class="grid2">
<div class="card"><h2>Programme delivery</h2><div class="muted">Done against total</div>{meters(d)}</div>
<div class="card"><h2>Automated evidence checks</h2><div class="muted">Mapped to ISO/IEC 27002 controls</div>{evidence_table(d)}</div>
</section>

<section class="card full"><h2>Audit findings and deadlines</h2>{findings_table(d)}</section>

<footer>Scores are recomputed from the spreadsheet inputs. Targets and thresholds are the author's choices (see the top of build_dashboard.py). Status is never shown by colour alone: every status has an icon and a word.</footer>
</div></div><div id="tip" role="tooltip"></div><script>{JS}</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evidence", default=str(HERE / "sample-evidence.json"))
    ap.add_argument("--as-of", default=dt.date.today().isoformat())
    ap.add_argument("--out", default=str(HERE / "dashboard.html"))
    a = ap.parse_args()
    d = load(a.evidence, dt.date.fromisoformat(a.as_of))
    Path(a.out).write_text(render(d), encoding="utf-8")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
