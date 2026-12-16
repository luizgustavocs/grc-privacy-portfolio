# Data Retention and Secure Disposal Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. Retention periods marked "confirm" must be checked against current law and the clinic's instruction before real use (see `01-privacy/ai-review-log.md`). It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-15 |
| Owner | DPO |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.33, 8.10, 7.14, 8.13; LGPD arts. 6 (III) and 15 to 16; GDPR art. 5(1)(e) |

## 1. Purpose

Keep personal and business data only as long as needed, delete it safely when the time ends, and be able to show that it was done. Closes gap analysis rows 5.33 and 8.10 and mitigates risks R-05 and R-10.

## 2. Scope

All data in the ROPA, in production, backups, logs, tickets, repositories, devices and suppliers' systems.

## 3. Roles and responsibilities

| Role | Responsibility |
|---|---|
| DPO | Owns the schedule, decides on legal holds, signs off exceptions |
| CTO | Builds and runs deletion jobs; keeps deletion logs |
| Infrastructure lead | Backups, storage and device wiping |
| HR | HR and recruitment records |
| Clinics (controllers) | Set the retention of patient data and instruct VitaClin in writing |

## 4. Retention schedule

For patient data VitaClin is a processor, so the **clinic decides**. The values below are the defaults VitaClin applies when the clinic gives no other written instruction.

| Data | ROPA row | Default retention | Basis or note | Disposal |
|---|---|---|---|---|
| Patient health record | P-01 | Clinic's instruction and medical record law (confirm per country) | Clinic is controller | Deletion with certificate on contract end |
| Appointment data and reminder logs | P-02 | Clinic's instruction; reminder logs 12 months | | Automatic deletion |
| Telemedicine recordings | P-03 | **30 days** | DPIA condition; longer only with the clinic's documented reason | Automatic deletion job and log |
| Telemedicine session metadata | P-03 | 12 months | Security and billing disputes | Automatic deletion |
| Billing records | P-04 | 5 years (confirm with the clinic's tax advisor) | Tax duty | Deletion |
| Clinic user accounts | P-05 | Account life | | Deletion at account closure |
| Access and audit logs | P-05, access policy | **12 months** (the law requires at least 6 months of access logs; confirm) | Security and traceability | Automatic expiry, protected from edits |
| Clinic contracts | P-06 | Contract term + 5 years (confirm) | Limitation period | Deletion or anonymisation |
| Marketing leads | P-07 | Until opt-out, or 24 months without interaction | LIA | Deletion; keep the minimum on a suppression list |
| Cookies | P-08 | Up to 13 months; consent record 24 months | | Automatic expiry |
| Employee records | P-09 | Per labour, tax and social security law (Legal to list) | | Deletion or anonymisation |
| Candidates | P-10 | 6 months after the process; 12 months in the talent pool with consent | | Deletion |
| Support tickets | P-11 | 24 months; screenshots showing patient data 30 days | | Deletion job |
| Rights requests and incident records | P-12 | 5 years after closing (confirm) | Proof of compliance | Deletion; identity documents deleted after checking |
| Backups | Backup policy (planned) | **35 days** rolling | Deleted data leaves backups within 35 days | Expiry of the backup set |

## 5. Policy statements

1. Each data category must have a retention period in the schedule. New processing needs a row before it starts.
2. Data must be deleted, anonymised or archived when its period ends. Deletion must be automatic where possible and logged.
3. **Clinic exit.** After a clinic ends its contract and confirms the export, VitaClin must delete its data within **30 days** (backups within a further 35 days) and give a deletion certificate.
4. **Legal hold.** The DPO may suspend deletion for a legal claim, an investigation or an incident. The hold is recorded, reviewed monthly and lifted when the reason ends.
5. **Disposal methods.** Data in storage: delete the data and destroy the per-clinic encryption key (cryptographic erase) where available. Devices: secure wipe following NIST SP 800-88 before reuse or disposal, with a wipe certificate kept. Paper: none expected; if any exists, shred.
6. **Suppliers.** Suppliers must delete or return data at the end of the contract and confirm it in writing (see the supplier assessment).
7. **Test data.** Do not copy production data to test environments; use synthetic or masked data.
8. **Evidence.** The CTO must report deletion job results every quarter to the DPO. The DPO tests a sample of deletions each year.

## 6. Exceptions

Written request to the DPO with the reason and an end date. A request that conflicts with a clinic's instruction or the law is refused.

## 7. Non-compliance

See the Information Security Policy. Keeping data without a schedule entry is a finding in the next audit.

## 8. Related documents

`privacy-policy-internal.md`, `access-control-policy.md`, `01-privacy/ropa-vitaclin.xlsx`, `01-privacy/ripd-dpia-telemedicine.md`, `01-privacy/dsar-procedure.md`, `iso27001-gap-analysis.xlsx` (5.33, 8.10, 7.14), risks R-05 and R-10.

## 9. Version history

| Version | Date | Change | Author | Approved by |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | First draft (AI-assisted), for approval | Luiz Gustavo Costa e Silva | Pending |
