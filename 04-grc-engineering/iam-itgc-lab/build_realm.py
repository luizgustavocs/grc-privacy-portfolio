#!/usr/bin/env python3
"""Generate the lab data: two Keycloak realm files and two HR feeds.

BEFORE   realm/vitaclin-realm.json            seeded with the weaknesses of the audit findings
AFTER    realm/vitaclin-realm-remediated.json the same realm after the fixes, for the retest

All people are fictitious. Nobody here can log in: users have no password.
The OTP credentials are placeholders with a public example secret, enough for Keycloak to
show that a second factor is enrolled.
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
REALM = "vitaclin"

ROLES = {
    "developer": [], "release-approver": [], "prod-db-admin": [],
    "patient-data-reader": [], "patient-data-export": [],
    "support-agent": ["patient-data-reader"],      # composite
    "support-lead": ["support-agent"],             # composite of a composite
    "finance-requester": [], "finance-approver": [],
    "iam-admin": [], "access-reviewer": [], "internal-auditor": [],
}
GROUPS = {"Engineering": ["developer"], "Support": ["support-agent"],
          "Finance": [], "Security": []}

OTP = {"type": "otp",
       "secretData": json.dumps({"value": "JBSWY3DPEHPK3PXP"}),
       "credentialData": json.dumps({"subType": "totp", "digits": 6, "counter": 0,
                                      "period": 30, "algorithm": "HmacSHA1"})}


def u(name, dept, roles=(), groups=(), mfa=True, last="2026-12-12", kind="personal",
      owner=None, enabled=True, hr=None, ends=None, incident=None):
    return dict(username=name, dept=dept, roles=list(roles), groups=list(groups), mfa=mfa,
                last=last, kind=kind, owner=owner, enabled=enabled, hr=hr, ends=ends,
                incident=incident)


# hr = (status, department, exit_date, role_change_date); None means no HR record
BEFORE = [
    u("ana.souza", "Engineering", ["developer", "prod-db-admin"], ["Support"],
      hr=("active", "Support", "", "2026-09-01")),              # mover keeps old rights
    u("support-shared", "Support", [], ["Support"], mfa=False, kind="shared",
      last="2026-12-14"),                                       # shared account
    u("bruno.lima", "Engineering", ["developer"], [], enabled=True, last="2026-10-30",
      hr=("terminated", "Engineering", "2026-10-31", "")),      # leaver still enabled
    u("carla.dias", "Support", ["support-lead", "patient-data-export"], [], last="2026-12-11",
      hr=("active", "Support", "", "")),                        # SoD: support + export
    u("diego.ramos", "Contractors", ["developer", "prod-db-admin"], [], mfa=False,
      hr=("active", "Contractors", "", "")),                    # contractor, prod, no MFA
    u("eva.martins", "Engineering", ["developer", "release-approver"], [],
      hr=("active", "Engineering", "", "")),                    # SoD: build and approve
    u("felipe.nunes", "Finance", ["finance-requester", "finance-approver"], [],
      hr=("active", "Finance", "", "")),                        # SoD: request and approve
    u("gabi.costa", "Security", ["iam-admin", "access-reviewer"], [],
      hr=("active", "Security", "", "")),                       # SoD: grant and review
    u("helena.prado", "Security", ["access-reviewer"], [], hr=("active", "Security", "", "")),
    u("igor.alves", "Engineering", [], ["Engineering"], hr=("active", "Engineering", "", "")),
    u("julia.melo", "Support", [], ["Support"], hr=("active", "Support", "", "")),
    u("karen.rocha", "Finance", ["finance-approver"], [], hr=("active", "Finance", "", "")),
    u("leo.pinto", "Audit", ["internal-auditor"], [], hr=("active", "Audit", "", "")),
    u("marcos.teixeira", "Engineering", [], ["Engineering"],
      hr=("active", "Engineering", "", "")),
    u("adm-marcos", "Engineering", ["prod-db-admin"], [], kind="admin", owner="marcos.teixeira"),
    u("nina.farias", "Support", [], ["Support"], last="2026-07-01",
      hr=("active", "Support", "", "")),                        # dormant account
    u("otavio.reis", "Support", [], ["Support"], last="2026-11-14",
      hr=("terminated", "Support", "2026-11-10", "")),          # logged in after leaving
    u("svc-backup", "Engineering", [], [], mfa=False, kind="service", owner="marcos.teixeira",
      last="2026-12-15"),                                       # service account with an owner
    u("svc-reports", "Support", ["patient-data-export"], [], mfa=False, kind="service",
      last="2026-12-14"),                                       # service account, no owner
    u("ext-vitor", "Contractors", ["developer"], [], kind="external", last="2026-12-10"),
                                                                # consultant outside HR
]


def remediate(users):
    """Apply the fixes the audit report asked for, to show a retest."""
    out = []
    for x in users:
        x = dict(x)
        n = x["username"]
        if n == "support-shared":
            continue                                            # replaced by named accounts
        if n == "ana.souza":
            x["roles"] = []; x["dept"] = "Support"
        if n == "bruno.lima":
            x["enabled"] = False
        if n == "carla.dias":
            x["roles"] = ["support-lead"]
        if n == "diego.ramos":
            x["roles"] = ["developer"]; x["mfa"] = True
        if n == "eva.martins":
            x["roles"] = ["developer"]
        if n == "felipe.nunes":
            x["roles"] = ["finance-requester"]
        if n == "gabi.costa":
            x["roles"] = []                                     # admin rights move to adm-gabi
        if n == "nina.farias":
            x["enabled"] = False
        if n == "otavio.reis":
            x["enabled"] = False; x["incident"] = "INC-2026-004"    # fictitious reference
        if n == "svc-reports":
            x["owner"] = "carla.dias"
        if n == "ext-vitor":
            x["owner"] = "igor.alves"; x["ends"] = "2027-03-31"
        out.append(x)
    out.append(u("adm-gabi", "Security", ["iam-admin"], kind="admin", owner="gabi.costa"))
    out.append(u("rui.cardoso", "Support", [], ["Support"], hr=("active", "Support", "", "")))
    out.append(u("sofia.lopes", "Support", [], ["Support"], hr=("active", "Support", "", "")))
    return out


def realm_json(users, hardened):
    roles = []
    for name, comp in ROLES.items():
        r = {"name": name, "composite": bool(comp), "clientRole": False}
        if comp:
            r["composites"] = {"realm": comp}
        roles.append(r)
    groups = [{"name": g, "path": "/" + g, "realmRoles": rs} for g, rs in GROUPS.items()]
    out_users = []
    for x in users:
        attrs = {"department": [x["dept"]], "accountType": [x["kind"]], "lastLogin": [x["last"]]}
        for key, attr in (("owner", "owner"), ("ends", "contractEnd"), ("incident", "incidentRef")):
            if x[key]:
                attrs[attr] = [x[key]]
        usr = {"username": x["username"], "enabled": x["enabled"], "emailVerified": True,
               "attributes": attrs, "realmRoles": x["roles"],
               "groups": ["/" + g for g in x["groups"]], "requiredActions": []}
        if x["mfa"]:
            usr["credentials"] = [OTP]
        out_users.append(usr)
    return {
        "realm": REALM, "enabled": True, "displayName": "VitaClin (lab, fictitious)",
        "sslRequired": "external",
        "passwordPolicy": "length(14) and notUsername" if hardened else "length(8)",
        "bruteForceProtected": hardened,
        "ssoSessionIdleTimeout": 1800 if hardened else 7200,
        "roles": {"realm": roles}, "groups": groups, "users": out_users,
    }


def write_hr(users, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["person", "status", "department", "exit_date", "role_change_date"])
        for x in users:
            if x["hr"]:
                w.writerow([x["username"], *x["hr"]])


def main():
    after = remediate(BEFORE)
    for users, hardened, realm_name, hr_name in (
            (BEFORE, False, "vitaclin-realm.json", "hr-feed.csv"),
            (after, True, "vitaclin-realm-remediated.json", "hr-feed-remediated.csv")):
        (HERE / "realm" / realm_name).write_text(
            json.dumps(realm_json(users, hardened), indent=2) + "\n", encoding="utf-8")
        write_hr(users, HERE / "hr" / hr_name)
        print("wrote", realm_name, "and", hr_name, "-", len(users), "accounts")


if __name__ == "__main__":
    main()
