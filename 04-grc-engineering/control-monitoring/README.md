# Control monitoring: MFA on privileged accounts (fictitious data)

**The lesson:** a flawless test on an incomplete population gives the board a false answer.

The weekly export says **100%** of admin accounts have MFA, four weeks in a row. It reads only the legacy directory. Six admin accounts created in the new cloud directory never appear in it. [`monitor.py`](monitor.py) compares the export with what each directory itself reports **before** it computes any percentage.

| File | What it is |
|---|---|
| [`build_data.py`](build_data.py) | Generates 4 weekly snapshots: the flawed export and the directory listings |
| [`monitor.py`](monitor.py) | Completeness check, then compliance; writes `output/monitoring.json` and `monitoring-report.md` |
| `data/`, `output/` | Input files and results |

```powershell
python build_data.py
python monitor.py
```

## Control design

| Item | Value |
|---|---|
| Control | Every privileged account has MFA enabled (ISO/IEC 27002 8.2 and 8.5) |
| Owner | CTO; the CISO reads the trend |
| Frequency | Weekly |
| Completeness check | Accounts in the export must equal the accounts listed by every directory that can grant admin rights |
| If completeness fails | The result is **NOT CONCLUSIVE**, never PASS. Fix the export, rerun, and review the weeks already reported as compliant |
| If an account has no MFA | Enrol or disable within 1 working day. A break-glass account needs a written exception and an alternative control (sealed credential, alert on use) |

## Limits

All data is made up and the defect is planted. The directory listing is assumed complete: in a real setup, also reconcile it with the list of directories themselves (who can create an admin, and where).
