# GRC dashboard (VitaClin, fictitious)

A single static HTML page with key risk indicators (KRIs) and performance indicators (KPIs), generated from the portfolio's own files. No external requests and no JavaScript libraries; it works offline and supports light and dark mode, keyboard focus and a table view under every chart.

```bash
pip install -r requirements.txt
python build_dashboard.py            # writes dashboard.html using sample-evidence.json
python build_dashboard.py --evidence my-evidence.json --as-of 2027-03-31
```

## Data sources

| Indicator | Source |
|---|---|
| Control status and maturity | `03-security-grc/iso27001-gap-analysis.xlsx` |
| Inherent and residual risk, due dates | `03-security-grc/risk-register.xlsx` |
| Audit findings and deadlines | `03-security-grc/audit-cycle/audit-workpapers.xlsx` |
| Supplier tiers and assessments | `03-security-grc/tprm/tprm-register.xlsx` |
| DPIA coverage | `01-privacy/ropa-vitaclin.xlsx` and `01-privacy/ripd-dpia-*.md` |
| Automated checks and evidence age | JSON from `04-grc-engineering/evidence-collector` (`--json`) |

## Indicators and targets

| Indicator | Type | Target | Status rule |
|---|---|---|---|
| Residual High risks | KRI | 0 (risk appetite) | Off target if above 0 |
| Open major nonconformities | KRI | 0 | Watch if open, Off target if overdue |
| Overdue actions | KRI | 0 | Off target if above 0 |
| Tier 1 suppliers not assessed | KRI | 0 | Watch if above 0 |
| DPIAs missing | KRI | 0 | Watch if above 0 |
| Failing automated checks | KRI | 0 FAIL | Off target on FAIL, Watch on WARN only |
| Evidence age | KRI | at most 35 days | Off target above the limit |
| Average maturity | KPI | 3 (defined) | Shown against the target line |
| Programme delivery (assessed, closed, approved) | KPI | 100% | Shown as done against total |

Targets and thresholds are the author's choices and sit at the top of `build_dashboard.py`.

## Important limits

- **The evidence file here is a sample.** `sample-evidence.json` is written by hand in the collector's format and is marked `"source": "sample"`. The dashboard shows a banner saying so. A real run of the collector writes `"source": "live"`.
- **The rest of the data is simulated** (fictitious company).
- Scores are recomputed from the spreadsheet input columns, because files written by a script have no stored formula results.
- **Not scheduled yet:** running the collector on a timer in GitHub Actions needs pinned action versions and a token with admin read access to the repository. Both must be set up and verified by the repository owner; no workflow was added.
