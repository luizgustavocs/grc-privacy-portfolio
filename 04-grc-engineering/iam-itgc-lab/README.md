# IAM and ITGC lab (Keycloak, fictitious data)

A small lab that turns the access findings of the audit cycle into something that can be tested. It builds an identity provider for the fictitious VitaClin, seeds it with the weaknesses the audit found, runs an access review and ITGC checks, and then repeats the run after the fixes (a retest).

| File | What it is |
|---|---|
| [`build_realm.py`](build_realm.py) | Generates the lab data: 16 fictitious accounts in a Keycloak realm file, an HR feed, and a remediated copy of both |
| `realm/` | `vitaclin-realm.json` (before) and `vitaclin-realm-remediated.json` (after), ready for Keycloak import |
| `hr/` | HR feeds (the source of truth for who works where and who left) |
| [`access-policy.json`](access-policy.json) | Rules the checks enforce: allowed departments per role, segregation of duties pairs, privileged roles, thresholds |
| [`iam_review.py`](iam_review.py) | Reads a realm file or a running Keycloak, joins the HR feed, runs 8 checks, writes JSON, a Markdown report and an access review sheet (CSV) |
| [`itgc-test-plan.md`](itgc-test-plan.md) | The test plan: objective, control, finding, design test, effectiveness test and result for each check, plus the review procedure |
| `output/before/`, `output/after/` | Results of the two runs, as of 2026-12-15 |
| [`docker-compose.yml`](docker-compose.yml) | Local Keycloak (pinned 26.0.7, development mode, bound to 127.0.0.1) that imports the realm |

## Results (offline run on the realm files)

| | Before | After |
|---|---|---|
| Checks failed | 8 of 8 (20 exceptions) | 0 of 8 |

Before: a leaver still enabled 45 days after exit, a mover who kept engineering and database rights, a shared support account, 6 accounts with conflicting roles, a contractor with production access and no MFA, a dormant account, 4 privileged personal accounts, and a weak realm policy (8 character passwords, no lockout, 2 hour sessions). Each maps to a finding (F-01, F-02, F-03) and an ISO/IEC 27002 control in the test plan.

## Run it

Offline, with no server and only Python 3 (standard library):

```powershell
python iam_review.py --realm-file realm/vitaclin-realm.json --hr hr/hr-feed.csv --as-of 2026-12-15 --out output/before
python iam_review.py --realm-file realm/vitaclin-realm-remediated.json --hr hr/hr-feed-remediated.csv --as-of 2026-12-15 --out output/after
```

Against a local Keycloak (needs Docker; use your own throwaway lab password):

```powershell
Copy-Item .env.example .env   # then edit the password
docker compose up -d
$env:KC_ADMIN_PASSWORD = "<the password you set in .env>"
python iam_review.py --url http://127.0.0.1:8080 --realm vitaclin --hr hr/hr-feed.csv
docker compose down
```

The script exits with code 1 when a check fails, so it can run in a pipeline. Use `--url` only against a Keycloak you own.

## Limits

- All data is fictitious and seeded with defects. The lab shows the method. It says nothing about a real company.
- The "after" state was built by the author to show a retest. Nothing was fixed in a real system.
- The live mode (`--url`) was written from the Keycloak admin API documentation and its status is stated in the section below.
- `lastLogin` is a lab attribute. A real review uses login events.
- A script passes or fails rules. It does not replace an auditor's sampling of approval evidence (see the test plan).
- Keycloak runs in development mode with an embedded database. Do not use this compose file for anything real.

## Live run status

Not run yet. Only the offline mode has been executed.
