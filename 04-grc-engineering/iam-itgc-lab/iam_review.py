#!/usr/bin/env python3
"""IAM and ITGC access review for the VitaClin lab (fictitious data).

Reads a Keycloak realm (an export file, or a running server through the admin REST API),
joins it with an HR feed and the rules in access-policy.json, and writes:
  review.json            machine-readable results (feeds the dashboard idea in ../dashboard)
  review-report.md       checks, findings and the access review sheet
  access-review-sheet.csv   one row per account, with empty columns for the owner's decision

Only use --url against a Keycloak you own or are allowed to test. No credentials are stored:
the admin password is read from the KC_ADMIN_PASSWORD environment variable.

  python iam_review.py --realm-file realm/vitaclin-realm.json --hr hr/hr-feed.csv
  python iam_review.py --url http://127.0.0.1:8080 --realm vitaclin --hr hr/hr-feed.csv
Exit code 1 when any check fails, so it can run in a pipeline.
"""
import argparse
import csv
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
IGNORED_ROLES = {"offline_access", "uma_authorization"}

CHECKS = [  # id, title, ISO/IEC 27002:2022 control, related audit finding
    ("AC-01", "Every account has a person or an accountable owner", "5.16", "F-01"),
    ("AC-02", "Leavers are disabled on the exit date", "6.5", "F-02"),
    ("AC-03", "Roles match the person's current department (movers)", "5.18", "F-01"),
    ("AC-04", "No conflicting roles on one account (segregation of duties)", "5.3", "F-01"),
    ("AC-05", "MFA for patient data and privileged access", "8.5", "F-03"),
    ("AC-06", "Privileged roles only on separate admin accounts, and few of them", "8.2", "F-01"),
    ("AC-07", "No enabled account is dormant", "5.18", "F-01"),
    ("AC-08", "Realm settings meet the authentication standard", "8.5", "F-03"),
    ("AC-09", "No login after the exit date without an incident record", "8.16", "F-02"),
]

# What to do about an exception, why it usually happens, severity, and days to fix.
ACTIONS = {
    "AC-01": ("Name an accountable owner (and an end date for external accounts) or disable the account",
              "Accounts created outside the HR joiner process", "High", 5),
    "AC-02": ("Disable the account now and record the time",
              "The HR exit record does not trigger deprovisioning; removal depends on a manual message", "High", 1),
    "AC-03": ("Remove the roles of the previous job",
              "A role change adds new access but has no step that removes the old one", "High", 5),
    "AC-04": ("Remove one of the two roles, or record a time limited exception with a second reviewer",
              "No segregation of duties matrix checked at the time access is granted", "High", 10),
    "AC-05": ("Enrol a second factor or disable the account",
              "MFA is optional or enrolment is never checked", "High", 1),
    "AC-06": ("Move admin rights to a separate admin account and reduce the number",
              "Admin roles granted to the daily account for convenience", "Medium", 30),
    "AC-07": ("Disable the account and confirm with the manager",
              "No periodic review of unused accounts", "Medium", 10),
    "AC-08": ("Change the realm setting and record the change ticket",
              "Default settings never compared with a written standard", "Medium", 30),
    "AC-09": ("Treat as a possible incident: disable, keep the logs, review what was accessed",
              "Late removal plus no alert on logins by people who have left", "Critical", 0),
}


# ---------- loading ----------
def load_realm_file(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    roles = {r["name"]: r.get("composites", {}).get("realm", []) for r in d["roles"]["realm"]}
    group_roles = {g["path"]: g.get("realmRoles", []) for g in d.get("groups", [])}

    def expand(names):
        seen, stack = set(), list(names)
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            stack.extend(roles.get(n, []))
        return seen - IGNORED_ROLES

    users = []
    for x in d["users"]:
        direct = set(x.get("realmRoles", []))
        via_groups = {r for g in x.get("groups", []) for r in group_roles.get(g, [])}
        users.append(norm(x, direct, via_groups, expand(direct | via_groups)))
    return d, users


def api(base, token, path):
    req = urllib.request.Request(base + path, headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def load_live(base, realm):
    pw = os.environ.get("KC_ADMIN_PASSWORD")
    if not pw:
        sys.exit("Set KC_ADMIN_PASSWORD in the environment (it is never written to disk).")
    body = urllib.parse.urlencode({"grant_type": "password", "client_id": "admin-cli",
                                   "username": os.environ.get("KC_ADMIN_USER", "admin"),
                                   "password": pw}).encode()
    with urllib.request.urlopen(base + "/realms/master/protocol/openid-connect/token",
                                body, timeout=15) as r:
        token = json.load(r)["access_token"]
    base_admin = "/admin/realms/" + realm
    d = api(base, token, base_admin)
    users = []
    for x in api(base, token, base_admin + "/users?max=1000&briefRepresentation=false"):
        uid = x["id"]
        direct = {r["name"] for r in api(base, token, f"{base_admin}/users/{uid}/role-mappings/realm")}
        eff = {r["name"] for r in api(base, token, f"{base_admin}/users/{uid}/role-mappings/realm/composite")}
        x["groups"] = [g["path"] for g in api(base, token, f"{base_admin}/users/{uid}/groups")]
        x["credentials"] = api(base, token, f"{base_admin}/users/{uid}/credentials")
        users.append(norm(x, direct, set(), eff - IGNORED_ROLES))
    return d, users


def norm(x, direct, via_groups, effective):
    a = x.get("attributes", {}) or {}

    def one(k, default=""):
        v = a.get(k, default)
        return v[0] if isinstance(v, list) and v else (v if not isinstance(v, list) else default)

    return {"username": x["username"], "enabled": x.get("enabled", True),
            "department": one("department"), "kind": one("accountType", "personal"),
            "owner": one("owner"), "last_login": one("lastLogin"),
            "contract_end": one("contractEnd"), "incident_ref": one("incidentRef"),
            "direct_roles": sorted(direct), "group_roles": sorted(via_groups),
            "roles": sorted(effective), "groups": x.get("groups", []),
            "mfa": any(c.get("type") == "otp" for c in x.get("credentials", []))}


def load_hr(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {r["person"]: r for r in csv.DictReader(f)}


# ---------- checks ----------
def run_checks(realm, users, hr, pol, today):
    res = {c[0]: [] for c in CHECKS}
    patient = set(pol["patient_data_roles"])
    priv = set(pol["privileged_roles"])
    mfa_scope = patient | priv
    for u in users:
        n, roles = u["username"], set(u["roles"])
        kind = u["kind"]
        # personal and admin accounts map to an HR person; service and external ones to an owner
        person = hr.get(u["owner"] or n) if kind in ("personal", "admin") else None
        if u["enabled"]:
            if kind in ("service", "external"):
                sponsor = hr.get(u["owner"])
                if not sponsor or sponsor["status"] == "terminated":
                    res["AC-01"].append(f"{n}: {kind} account without an active owner")
                elif kind == "external" and (not u["contract_end"] or date.fromisoformat(u["contract_end"]) < today):
                    res["AC-01"].append(f"{n}: external account without a valid contract end date")
            elif not person:
                what = "shared account" if kind == "shared" else "no HR record"
                res["AC-01"].append(f"{n}: {what}; cannot name who uses it")
        own = hr.get(n)
        if own and own["status"] == "terminated" and u["last_login"] > own["exit_date"] and not u["incident_ref"]:
            res["AC-09"].append(f"{n}: logged in on {u['last_login']}, after leaving on {own['exit_date']}")
        if person and person["status"] == "terminated" and u["enabled"]:
            late = (today - date.fromisoformat(person["exit_date"])).days
            if late > pol["leaver_max_days_enabled"]:
                res["AC-02"].append(f"{n}: left on {person['exit_date']}, still enabled {late} days later")
        if person and u["enabled"] and person["status"] != "terminated":
            allowed_bad = [r for r in sorted(roles)
                           if r in pol["role_departments"]
                           and person["department"] not in pol["role_departments"][r]]
            if allowed_bad:
                res["AC-03"].append(f"{n}: HR department {person['department']} but holds "
                                    + ", ".join(allowed_bad))
        if u["enabled"]:
            for a, b, why in pol["sod_conflicts"]:
                if a in roles and b in roles:
                    res["AC-04"].append(f"{n}: {a} + {b} ({why})")
            # service accounts cannot use OTP: they need secret rotation instead (see the narrative)
            if kind != "service" and roles & mfa_scope and not u["mfa"]:
                res["AC-05"].append(f"{n}: no OTP, holds " + ", ".join(sorted(roles & mfa_scope)))
            if roles & priv and u["kind"] != "admin":
                res["AC-06"].append(f"{n}: holds " + ", ".join(sorted(roles & priv))
                                    + f" on a {u['kind']} account")
            if u["last_login"]:
                idle = (today - date.fromisoformat(u["last_login"])).days
                if idle > pol["dormant_days"]:
                    res["AC-07"].append(f"{n}: no login for {idle} days")
    n_priv = sum(1 for u in users if u["enabled"] and set(u["roles"]) & priv)
    if n_priv > pol["max_privileged_accounts"]:
        res["AC-06"].append(f"{n_priv} enabled accounts hold privileged roles (limit {pol['max_privileged_accounts']})")
    pwd = realm.get("passwordPolicy", "") or ""
    length = 0
    if "length(" in pwd:
        length = int(pwd.split("length(")[1].split(")")[0])
    if length < pol["min_password_length"]:
        res["AC-08"].append(f"password policy '{pwd or 'none'}': minimum length {length} (need {pol['min_password_length']})")
    if not realm.get("bruteForceProtected"):
        res["AC-08"].append("brute force protection is off")
    if realm.get("sslRequired") not in ("external", "all"):
        res["AC-08"].append("TLS is not required for external requests")
    if realm.get("ssoSessionIdleTimeout", 1800) > pol["max_idle_session_seconds"]:
        res["AC-08"].append(f"idle session timeout {realm.get('ssoSessionIdleTimeout')} s (limit {pol['max_idle_session_seconds']})")
    return res


# ---------- output ----------
def write_exceptions(out_dir, today, res):
    """One row per exception, with the action, the likely process failure and a due date."""
    rows = []
    for cid, items in res.items():
        action, cause, severity, days = ACTIONS[cid]
        for it in items:
            account = it.split(":")[0] if ":" in it else "(realm or population)"
            rows.append({"check": cid, "severity": severity, "account": account, "finding": it,
                         "action": action, "likely_process_failure": cause,
                         "due": (today + timedelta(days=days)).isoformat(), "status": "Open"})
    order = {"Critical": 0, "High": 1, "Medium": 2}
    rows.sort(key=lambda r: (order[r["severity"]], r["check"], r["account"]))
    fields = ["check", "severity", "account", "finding", "action", "likely_process_failure", "due", "status"]
    with open(out_dir / "exceptions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    L = ["# Remediation report (lab, fictitious data)", "",
         f"As of {today.isoformat()}. {len(rows)} exceptions, ordered by severity. "
         "Full list in `exceptions.csv`.", ""]
    if not rows:
        L += ["No open exceptions in this run. Keep the sheet and this report as evidence of the review.", ""]
    for sev in order:
        group = [r for r in rows if r["severity"] == sev]
        if group:
            L += [f"## {sev}", "", "| Exception | Action | Due | Process failure to fix |", "|---|---|---|---|"]
            L += [f"| {r['check']} {r['finding']} | {r['action']} | {r['due']} | {r['likely_process_failure']} |"
                  for r in group]
            L.append("")
    (out_dir / "remediation-report.md").write_text("\n".join(L), encoding="utf-8")



def write_outputs(out_dir, source, today, realm, users, hr, res):
    out_dir.mkdir(exist_ok=True)
    flags = {u["username"]: [] for u in users}
    for cid, items in res.items():
        for it in items:
            who = it.split(":")[0]
            if who in flags:
                flags[who].append(cid)
    checks = [{"id": c[0], "title": c[1], "iso_27002": c[2], "audit_finding": c[3],
               "result": "FAIL" if res[c[0]] else "PASS", "count": len(res[c[0]]),
               "details": res[c[0]]} for c in CHECKS]
    summary = {"accounts": len(users), "enabled": sum(u["enabled"] for u in users),
               "checks_failed": sum(c["result"] == "FAIL" for c in checks),
               "checks_total": len(checks), "exceptions": sum(c["count"] for c in checks)}
    (out_dir / "review.json").write_text(json.dumps(
        {"source": source, "as_of": today.isoformat(), "data": "fictitious lab data",
         "summary": summary, "checks": checks}, indent=2) + "\n", encoding="utf-8")

    with open(out_dir / "access-review-sheet.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["account", "enabled", "type", "department (HR)", "effective roles",
                    "MFA", "flags", "owner decision (keep/remove)", "reviewer", "date"])
        for u in users:
            p = hr.get(u["owner"] or u["username"], {})
            w.writerow([u["username"], u["enabled"], u["kind"], p.get("department", "no HR record"),
                        " ".join(u["roles"]), "yes" if u["mfa"] else "no",
                        " ".join(flags[u["username"]]), "", "", ""])

    L = ["# IAM and ITGC access review (lab, fictitious data)", "",
         f"Source: {source}. As of {today.isoformat()}. "
         f"Realm `{realm.get('realm')}`: {summary['accounts']} accounts, {summary['enabled']} enabled.", "",
         f"**Result: {summary['checks_failed']} of {summary['checks_total']} checks failed, "
         f"{summary['exceptions']} exceptions.**", "",
         "| Check | Control | Finding | Result | Exceptions |", "|---|---|---|---|---|"]
    for c in checks:
        L.append(f"| {c['id']} {c['title']} | {c['iso_27002']} | {c['audit_finding']} | {c['result']} | {c['count']} |")
    L += ["", "## Exceptions", ""]
    for c in checks:
        if c["details"]:
            L.append(f"**{c['id']} {c['title']}**")
            L += [f"- {d}" for d in c["details"]]
            L.append("")
    L += ["## Limits", "",
          "- The accounts are fictitious and seeded with defects; this shows the method, not the state of a real company.",
          "- `lastLogin` is a lab attribute. In a real realm use login events or the identity provider's report.",
          "- Admin accounts are checked one by one; a person who holds a developer account and a separate admin account is not matched across the two (a real review should do that).",
          "- Passing a check is not proof of effectiveness: an auditor still samples the evidence (see `itgc-test-plan.md`).", ""]
    (out_dir / "review-report.md").write_text("\n".join(L), encoding="utf-8")
    return summary, checks


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--realm-file", help="Keycloak realm export (JSON)")
    src.add_argument("--url", help="Keycloak base URL you own, e.g. http://127.0.0.1:8080")
    ap.add_argument("--realm", default="vitaclin")
    ap.add_argument("--hr", required=True, help="HR feed CSV")
    ap.add_argument("--policy", default=str(HERE / "access-policy.json"))
    ap.add_argument("--as-of", default=date.today().isoformat())
    ap.add_argument("--out", default=str(HERE / "output"))
    a = ap.parse_args()
    today = datetime.strptime(a.as_of, "%Y-%m-%d").date()
    pol = json.loads(Path(a.policy).read_text(encoding="utf-8"))
    if a.realm_file:
        realm, users = load_realm_file(a.realm_file)
        source = f"realm file {Path(a.realm_file).name}"
    else:
        realm, users = load_live(a.url.rstrip("/"), a.realm)
        source = f"live Keycloak {a.url}"
    hr = load_hr(a.hr)
    res = run_checks(realm, users, hr, pol, today)
    Path(a.out).mkdir(exist_ok=True)
    write_exceptions(Path(a.out), today, res)
    summary, checks = write_outputs(Path(a.out), source, today, realm, users, hr, res)
    for c in checks:
        print(f"{c['id']} {c['result']:4} {c['count']:2}  {c['title']}")
    print(f"{summary['checks_failed']} of {summary['checks_total']} checks failed")
    sys.exit(1 if summary["checks_failed"] else 0)


if __name__ == "__main__":
    main()
