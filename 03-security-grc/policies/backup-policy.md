# Backup and Restore Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-16 |
| Owner | Infrastructure lead |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 8.13, 8.14, 5.30 |

## Purpose and scope

Make sure data can be restored, and prove it. Scope: databases, file storage, configuration and infrastructure code.

## Policy statements

1. Backup frequency follows the recovery point of each service in the BIA; for health records, point in time recovery for an RPO of 15 minutes.
2. Backups are **encrypted**, kept in a second region and protected from deletion by the accounts that run production.
3. Backups are kept **35 days**, then expire (see the retention policy).
4. A failed backup raises an alert **within 1 hour** and is fixed within 1 working day.
5. A **restore test** runs every quarter, is timed against the RTO and is documented. The first is due by 2027-03-31 (audit finding F-04).
6. Restores of patient data follow the data location rules of legal note 03 and are logged.

## Exceptions

Written request with reason, risk and end date (at most 6 months), decided as in the Information Security Policy and recorded in [`../exception-register.md`](../exception-register.md).

## Non-compliance

As in the Information Security Policy.

## Related documents

`retention-disposal-policy.md`, `../continuity/bia-bcp-one-pager.md`, risks R-02 and R-03, audit finding F-04.
