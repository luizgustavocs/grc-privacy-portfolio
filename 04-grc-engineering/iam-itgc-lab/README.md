# IAM and ITGC lab (Keycloak, fictitious data)

A small lab that turns the access findings of the audit cycle into something that can be tested. It builds an identity provider for the fictitious VitaClin, seeds it with the weaknesses the audit found, runs an access review and ITGC checks, and then repeats the run after the fixes (a retest).

| File | What it is |
|---|---|
| [`build_realm.py`](build_realm.py) | Generates the lab data: 20 fictitious accounts (people, admin, shared, service and external) in a Keycloak realm file, an HR feed, and a remediated copy of both |
| `realm/` | `vitaclin-realm.json` (before) and `vitaclin-realm-remediated.json` (after), ready for Keycloak import |
| `hr/` | HR feeds (the source of truth for who works where and who left) |
| [`access-policy.json`](access-policy.json) | Rules the checks enforce: allowed departments per role, segregation of duties pairs, privileged roles, thresholds |
| [`iam_review.py`](iam_review.py) | Reads a realm file or a running Keycloak, joins the HR feed, runs 9 checks, writes JSON, a Markdown report, an access review sheet, an exception list (CSV) and a remediation report |
| [`control-narrative.md`](control-narrative.md) | Control owner, frequency, acceptance criteria, what happens when it fails, residual risk |
| [`itgc-test-plan.md`](itgc-test-plan.md) | The test plan: objective, control, finding, design test, effectiveness test and result for each check, plus the review procedure |
| `output/` | Results as of 2026-12-15: `before` and `after` from the realm files, `live-before` and `live-after` from a running Keycloak |
| [`docker-compose.yml`](docker-compose.yml) | Local Keycloak (pinned 26.0.7, development mode, bound to 127.0.0.1) that imports the realm |

## Results

| Run (Keycloak 26.0.7 or the realm file) | Before | After |
|---|---|---|
| Offline, on the realm files | 9 of 9 checks fail (24 exceptions) | 0 of 9 |
| Live, against Keycloak in Docker | 9 of 9 (24 exceptions, identical to offline) | 0 of 9 |

Before: two leavers still enabled (one of them logged in four days after leaving), a mover who kept engineering and database rights, a shared account, a service account and a consultant account with no owner, 6 accounts with conflicting roles, a contractor with production access and no MFA, a dormant account, 4 privileged accounts, and a weak realm policy. Each check maps to an audit finding and an ISO/IEC 27002 control in the test plan. The exception list gives an action, a due date and the process failure behind each case.

## Run it

Offline, with no server and only Python 3 (standard library):

```powershell
python iam_review.py --realm-file realm/vitaclin-realm.json --hr hr/hr-feed.csv --as-of 2026-12-15 --out output/before
python iam_review.py --realm-file realm/vitaclin-realm-remediated.json --hr hr/hr-feed-remediated.csv --as-of 2026-12-15 --out output/after
```

Against a local Keycloak (needs Docker; use your own throwaway lab password). `KC_REALM_FILE` picks the realm to import and defaults to the "before" file:

```powershell
Copy-Item .env.example .env   # then edit the password
docker compose up -d
$env:KC_ADMIN_PASSWORD = "<the password you set in .env>"
python iam_review.py --url http://127.0.0.1:8080 --realm vitaclin --hr hr/hr-feed.csv
docker compose down
# retest: KC_REALM_FILE=vitaclin-realm-remediated.json docker compose up -d, then use --hr hr/hr-feed-remediated.csv
```

The script exits with code 1 when a check fails, so it can run in a pipeline. Use `--url` only against a Keycloak you own.

## Limits

- All data is fictitious and seeded with defects. The lab shows the method. It says nothing about a real company.
- The "after" state was built by the author to show a retest. Nothing was fixed in a real system.
- `lastLogin` is a lab attribute. A real review uses login events.
- A script passes or fails rules. It does not replace an auditor's sampling of approval evidence (see the test plan).
- Keycloak runs in development mode with an embedded database. Do not use this compose file for anything real.

## Live run status

Run on 2026-12-16 against Keycloak 26.0.7 in Docker on one computer, with a throwaway password that was deleted afterwards. The realm import worked, including the example OTP credentials, and the live results matched the offline results line by line, for both the before and the after realm. This confirms the script reads the API correctly. It does not make the data real: the accounts are still fictitious and the "after" state is still built by the author.
