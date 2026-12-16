# IAM and ITGC access review (lab, fictitious data)

Source: realm file vitaclin-realm-remediated.json. As of 2026-12-15. Realm `vitaclin`: 22 accounts, 19 enabled.

**Result: 0 of 9 checks failed, 0 exceptions.**

| Check | Control | Finding | Result | Exceptions |
|---|---|---|---|---|
| AC-01 Every account has a person or an accountable owner | 5.16 | F-01 | PASS | 0 |
| AC-02 Leavers are disabled on the exit date | 6.5 | F-02 | PASS | 0 |
| AC-03 Roles match the person's current department (movers) | 5.18 | F-01 | PASS | 0 |
| AC-04 No conflicting roles on one account (segregation of duties) | 5.3 | F-01 | PASS | 0 |
| AC-05 MFA for patient data and privileged access | 8.5 | F-03 | PASS | 0 |
| AC-06 Privileged roles only on separate admin accounts, and few of them | 8.2 | F-01 | PASS | 0 |
| AC-07 No enabled account is dormant | 5.18 | F-01 | PASS | 0 |
| AC-08 Realm settings meet the authentication standard | 8.5 | F-03 | PASS | 0 |
| AC-09 No login after the exit date without an incident record | 8.16 | F-02 | PASS | 0 |

## Exceptions

## Limits

- The accounts are fictitious and seeded with defects; this shows the method, not the state of a real company.
- `lastLogin` is a lab attribute. In a real realm use login events or the identity provider's report.
- Admin accounts are checked one by one; a person who holds a developer account and a separate admin account is not matched across the two (a real review should do that).
- Passing a check is not proof of effectiveness: an auditor still samples the evidence (see `itgc-test-plan.md`).
