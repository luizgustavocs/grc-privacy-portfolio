# ITGC test plan: logical access (lab)

> **Fictitious company, lab data.** This plan shows how an IT general controls (ITGC) test of logical access is built and run. It reuses the audit method in `../../03-security-grc/audit-cycle/` and the rules in `../../03-security-grc/policies/access-control-policy.md`. The accounts are seeded with defects on purpose.

## Scope and method

- **Domain:** access to programs and data (the first of the usual ITGC domains; change management and operations are out of scope here).
- **Population:** all accounts in the identity provider (Keycloak realm `vitaclin`), joined with the HR feed.
- **Test types:** design (does the control exist and cover the risk?) and effectiveness (did it work?). The script tests effectiveness on 100% of the population, which is possible because the population is small and the data is in a system. A real audit also samples the evidence behind approvals, which a script cannot see.
- **Evidence kept:** `output/before/review.json`, `review-report.md` and `access-review-sheet.csv`, with the date and the source.

## Tests

| Test | Objective | ISO/IEC 27002:2022 | Audit finding | Design test (manual) | Effectiveness test (script check) | Result before | Result after |
|---|---|---|---|---|---|---|---|
| T1 | Every account belongs to a person or an accountable owner | 5.16 | F-01 | Policy 4.1 bans shared accounts and needs an owner for technical ones | AC-01: no HR record, no active owner, or external account without an end date | Fail (3) | Pass |
| T2 | Leavers lose access on the exit date | 6.5 | F-02 | Policy 4.3: removal the same day, evidence recorded | AC-02: HR status terminated but account enabled | Fail (2) | Pass |
| T3 | Movers keep only the roles of the new department | 5.18 | F-01 | Policy 4.3: 5 working days to remove rights the new role does not need | AC-03: role not allowed for the HR department | Fail (2) | Pass |
| T4 | No person holds conflicting roles | 5.3 | F-01 | Segregation of duties matrix in `access-policy.json`, owned by the CISO | AC-04: pairs from the matrix on one account | Fail (6) | Pass |
| T5 | MFA protects patient data and privileged access | 8.5 | F-03 | Policy 4.2: MFA for all staff and contractors | AC-05: no OTP credential on accounts in scope | Fail (2) | Pass |
| T6 | Admin rights are rare and separate | 8.2 | F-01 | Policy 4.4: separate admin account, smallest group | AC-06: privileged role on a personal account, or too many | Fail (4) | Pass |
| T7 | Unused accounts are removed | 5.18 | F-01 | Policy 4.5: review includes accounts unused for 90 days | AC-07: enabled account with no login for 90 days | Fail (1) | Pass |
| T8 | The identity provider enforces the standard | 8.5 | F-03 | Standard: length, lockout, session timeout | AC-08: realm settings against `access-policy.json` | Fail (3) | Pass |
| T9 | A person who has left cannot log in unnoticed | 8.16 | F-02 | Alert on logins of terminated people; incident record for any case | AC-09: last login later than the exit date, with no incident reference | Fail (1) | Pass |

"Result after" comes from `realm/vitaclin-realm-remediated.json`, a state **built by the author to show a retest**. It is not the result of fixing a real system.

## Access review procedure (quarterly, policy 4.5)

1. Run the script and export `access-review-sheet.csv`.
2. Send each owner (the line manager or system owner) the rows for their people, with the flags.
3. The owner writes keep or remove for every account, signs and dates it. No blank rows are accepted.
4. IT removes access and records the date and time of each removal.
5. Run the script again. The flags must be gone, or an exception is recorded with an end date.
6. The CISO signs the review and files the sheet, both reports and the removal log for 3 years.

## What this test cannot show

- Whether the owner read the sheet or just signed it. An auditor samples decisions and asks the owner why.
- Whether the HR feed is correct. The HR record is treated as the truth.
- Dormant accounts in a real system: use login events, not the lab attribute.
- Conflicts across several accounts of the same person.
- Access in systems other than the identity provider (database users, cloud console, repositories). Each needs its own population.
