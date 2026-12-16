#!/usr/bin/env python3
"""Generate fictitious data for the MFA monitoring exercise (4 weekly snapshots).

The exporter has a planted defect: it reads only the legacy directory. Admin accounts created
in the new cloud directory in the last quarter never reach the export.
"""
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data"
WEEKS = ["2026-11-16", "2026-11-23", "2026-11-30", "2026-12-07"]
LEGACY = [f"adm-legacy-{i:02d}" for i in range(1, 13)]          # 12 accounts, all with MFA
CLOUD = {  # account: first week in which MFA is on (None = never in the period)
    "adm-cloud-01": "2026-11-16", "adm-cloud-02": "2026-11-23", "adm-cloud-03": "2026-11-30",
    "adm-cloud-04": "2026-12-07", "adm-cloud-05": "2026-11-16", "adm-breakglass": None,
}


def write(name, header, rows):
    with open(DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    DATA.mkdir(exist_ok=True)
    for week in WEEKS:
        legacy = [(a, "legacy", "yes") for a in LEGACY]
        cloud = [(a, "cloud", "yes" if on and week >= on else "no") for a, on in CLOUD.items()]
        # what the flawed export delivers to the control owner
        write(f"export-{week}.csv", ["account", "directory", "mfa"], legacy)
        # what each directory itself reports: the independent source
        write(f"directory-{week}.csv", ["account", "directory", "mfa"], legacy + cloud)
    print("wrote", len(WEEKS) * 2, "files")


if __name__ == "__main__":
    main()
