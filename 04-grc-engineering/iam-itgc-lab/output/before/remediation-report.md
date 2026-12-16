# Remediation report (lab, fictitious data)

As of 2026-12-15. 24 exceptions, ordered by severity. Full list in `exceptions.csv`.

## Critical

| Exception | Action | Due | Process failure to fix |
|---|---|---|---|
| AC-09 otavio.reis: logged in on 2026-11-14, after leaving on 2026-11-10 | Treat as a possible incident: disable, keep the logs, review what was accessed | 2026-12-15 | Late removal plus no alert on logins by people who have left |

## High

| Exception | Action | Due | Process failure to fix |
|---|---|---|---|
| AC-01 ext-vitor: external account without an active owner | Name an accountable owner (and an end date for external accounts) or disable the account | 2026-12-20 | Accounts created outside the HR joiner process |
| AC-01 support-shared: shared account; cannot name who uses it | Name an accountable owner (and an end date for external accounts) or disable the account | 2026-12-20 | Accounts created outside the HR joiner process |
| AC-01 svc-reports: service account without an active owner | Name an accountable owner (and an end date for external accounts) or disable the account | 2026-12-20 | Accounts created outside the HR joiner process |
| AC-02 bruno.lima: left on 2026-10-31, still enabled 45 days later | Disable the account now and record the time | 2026-12-16 | The HR exit record does not trigger deprovisioning; removal depends on a manual message |
| AC-02 otavio.reis: left on 2026-11-10, still enabled 35 days later | Disable the account now and record the time | 2026-12-16 | The HR exit record does not trigger deprovisioning; removal depends on a manual message |
| AC-03 ana.souza: HR department Support but holds developer, prod-db-admin | Remove the roles of the previous job | 2026-12-20 | A role change adds new access but has no step that removes the old one |
| AC-03 diego.ramos: HR department Contractors but holds prod-db-admin | Remove the roles of the previous job | 2026-12-20 | A role change adds new access but has no step that removes the old one |
| AC-04 ana.souza: developer + prod-db-admin (No standing developer write access to production (policy 4.4.3)) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-04 carla.dias: support-agent + patient-data-export (Support reads records but does not export them) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-04 diego.ramos: developer + prod-db-admin (No standing developer write access to production (policy 4.4.3)) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-04 eva.martins: developer + release-approver (Nobody approves a release they built) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-04 felipe.nunes: finance-requester + finance-approver (Nobody approves a payment they requested) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-04 gabi.costa: iam-admin + access-reviewer (Nobody reviews the access they granted) | Remove one of the two roles, or record a time limited exception with a second reviewer | 2026-12-25 | No segregation of duties matrix checked at the time access is granted |
| AC-05 diego.ramos: no OTP, holds prod-db-admin | Enrol a second factor or disable the account | 2026-12-16 | MFA is optional or enrolment is never checked |
| AC-05 support-shared: no OTP, holds patient-data-reader | Enrol a second factor or disable the account | 2026-12-16 | MFA is optional or enrolment is never checked |

## Medium

| Exception | Action | Due | Process failure to fix |
|---|---|---|---|
| AC-06 4 enabled accounts hold privileged roles (limit 3) | Move admin rights to a separate admin account and reduce the number | 2027-01-14 | Admin roles granted to the daily account for convenience |
| AC-06 ana.souza: holds prod-db-admin on a personal account | Move admin rights to a separate admin account and reduce the number | 2027-01-14 | Admin roles granted to the daily account for convenience |
| AC-06 diego.ramos: holds prod-db-admin on a personal account | Move admin rights to a separate admin account and reduce the number | 2027-01-14 | Admin roles granted to the daily account for convenience |
| AC-06 gabi.costa: holds iam-admin on a personal account | Move admin rights to a separate admin account and reduce the number | 2027-01-14 | Admin roles granted to the daily account for convenience |
| AC-07 nina.farias: no login for 167 days | Disable the account and confirm with the manager | 2026-12-25 | No periodic review of unused accounts |
| AC-08 brute force protection is off | Change the realm setting and record the change ticket | 2027-01-14 | Default settings never compared with a written standard |
| AC-08 idle session timeout 7200 s (limit 1800) | Change the realm setting and record the change ticket | 2027-01-14 | Default settings never compared with a written standard |
| AC-08 password policy 'length(8)': minimum length 8 (need 12) | Change the realm setting and record the change ticket | 2027-01-14 | Default settings never compared with a written standard |
