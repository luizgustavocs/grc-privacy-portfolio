# IAM and ITGC access review (lab, fictitious data)

Source: live Keycloak http://127.0.0.1:8080. As of 2026-12-15. Realm `vitaclin`: 20 accounts, 20 enabled.

**Result: 9 of 9 checks failed, 24 exceptions.**

| Check | Control | Finding | Result | Exceptions |
|---|---|---|---|---|
| AC-01 Every account has a person or an accountable owner | 5.16 | F-01 | FAIL | 3 |
| AC-02 Leavers are disabled on the exit date | 6.5 | F-02 | FAIL | 2 |
| AC-03 Roles match the person's current department (movers) | 5.18 | F-01 | FAIL | 2 |
| AC-04 No conflicting roles on one account (segregation of duties) | 5.3 | F-01 | FAIL | 6 |
| AC-05 MFA for patient data and privileged access | 8.5 | F-03 | FAIL | 2 |
| AC-06 Privileged roles only on separate admin accounts, and few of them | 8.2 | F-01 | FAIL | 4 |
| AC-07 No enabled account is dormant | 5.18 | F-01 | FAIL | 1 |
| AC-08 Realm settings meet the authentication standard | 8.5 | F-03 | FAIL | 3 |
| AC-09 No login after the exit date without an incident record | 8.16 | F-02 | FAIL | 1 |

## Exceptions

**AC-01 Every account has a person or an accountable owner**
- ext-vitor: external account without an active owner
- support-shared: shared account; cannot name who uses it
- svc-reports: service account without an active owner

**AC-02 Leavers are disabled on the exit date**
- bruno.lima: left on 2026-10-31, still enabled 45 days later
- otavio.reis: left on 2026-11-10, still enabled 35 days later

**AC-03 Roles match the person's current department (movers)**
- ana.souza: HR department Support but holds developer, prod-db-admin
- diego.ramos: HR department Contractors but holds prod-db-admin

**AC-04 No conflicting roles on one account (segregation of duties)**
- ana.souza: developer + prod-db-admin (No standing developer write access to production (policy 4.4.3))
- carla.dias: support-agent + patient-data-export (Support reads records but does not export them)
- diego.ramos: developer + prod-db-admin (No standing developer write access to production (policy 4.4.3))
- eva.martins: developer + release-approver (Nobody approves a release they built)
- felipe.nunes: finance-requester + finance-approver (Nobody approves a payment they requested)
- gabi.costa: iam-admin + access-reviewer (Nobody reviews the access they granted)

**AC-05 MFA for patient data and privileged access**
- diego.ramos: no OTP, holds prod-db-admin
- support-shared: no OTP, holds patient-data-reader

**AC-06 Privileged roles only on separate admin accounts, and few of them**
- ana.souza: holds prod-db-admin on a personal account
- diego.ramos: holds prod-db-admin on a personal account
- gabi.costa: holds iam-admin on a personal account
- 4 enabled accounts hold privileged roles (limit 3)

**AC-07 No enabled account is dormant**
- nina.farias: no login for 167 days

**AC-08 Realm settings meet the authentication standard**
- password policy 'length(8)': minimum length 8 (need 12)
- brute force protection is off
- idle session timeout 7200 s (limit 1800)

**AC-09 No login after the exit date without an incident record**
- otavio.reis: logged in on 2026-11-14, after leaving on 2026-11-10

## Limits

- The accounts are fictitious and seeded with defects; this shows the method, not the state of a real company.
- `lastLogin` is a lab attribute. In a real realm use login events or the identity provider's report.
- Admin accounts are checked one by one; a person who holds a developer account and a separate admin account is not matched across the two (a real review should do that).
- Passing a check is not proof of effectiveness: an auditor still samples the evidence (see `itgc-test-plan.md`).
