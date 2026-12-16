# Access Control Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. It is written to close audit findings F-01, F-02, F-03 and F-05 and gap analysis rows 5.15 to 5.18, 8.2, 8.3 and 8.5. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-15 |
| Owner | CTO |
| Approver | CISO, then CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.15, 5.16, 5.17, 5.18, 6.5, 8.2, 8.3, 8.5, 8.15, 8.31 |

## 1. Purpose

Make sure only the right people, with the right rights, reach VitaClin systems and patient data, and that every access can be traced.

## 2. Scope

All VitaClin systems (web app, API, database, storage, cloud console, CI/CD, support tools, identity provider), for staff, contractors and clinic users.

## 3. Roles and responsibilities

| Role | Responsibility |
|---|---|
| CTO | Owns this policy; approves access to production; makes sure the technical controls exist |
| CISO | Runs the quarterly access review; reviews exceptions |
| System owners | Approve access to their systems and confirm it in the review |
| HR | Informs IT of joiners, movers and leavers on the day it is known |
| Line managers | Request access for their team and confirm it is still needed |
| Support lead | Makes sure support staff follow section 4.6 |

## 4. Policy statements

### 4.1 Accounts and identity

1. Every person must have a **named, personal account**. Shared accounts are not allowed. A technical account (a service) needs an owner and a documented purpose.
2. Access is granted by **role** and **least privilege**: only what the task needs. Requests are made by ticket and approved by the system owner.
3. Access to production and to health records needs approval from the CTO or a delegate.

### 4.2 Authentication

1. **MFA is mandatory for all staff, contractors and clinic users** who can reach patient data. No exception for convenience. Clinic users must be enrolled by **2027-03-31** (audit finding F-03); until then new accounts must have MFA from the start.
2. Staff must use the password manager. Passwords must not be shared, written down or sent in chat.
3. Service credentials and keys must be stored in a secrets vault, never in code or chat, scanned by the pipeline (secret scanning) and **rotated at least every 90 days**.

### 4.3 Joiners, movers and leavers

1. HR must tell IT of a start, a role change or an exit as soon as it is known.
2. **Access for a leaver must be removed on the last working day** (same day, before the end of the day), including SSO, cloud, repositories, support tools and devices. A mover must lose access that the new role does not need within **5 working days** (audit finding F-02).
3. IT records the date and time of each removal as evidence.

### 4.4 Privileged access

1. Administrator rights must be given only on a named admin account, separate from the daily account, with MFA.
2. Admin rights should be given **just in time** for a task and removed afterwards. Permanent admin rights are limited to the smallest group the CTO can justify.
3. Developers must not hold standing write access to production. Production changes go through the pipeline.
4. Database and cloud admin tools are limited by role and their sessions are logged.
5. A **break-glass** account exists for emergencies, is sealed, is logged and is reviewed after each use.

### 4.5 Access reviews

1. The CISO must run an **access review every quarter** for production, health records, cloud, repositories and support tools. System owners confirm or remove each account.
2. The review includes contractors, privileged lists, shared or orphan accounts and accounts unused for 90 days.
3. Evidence (the list, decisions, removal dates) is signed and kept for 3 years. The first review of all accounts with access to health records must be done **by 2027-03-31** (audit finding F-01).

### 4.6 Support access to patient data

1. Support staff may open patient data only with a **ticket that states the reason**, and only the minimum needed.
2. The application must **log record-level access**: user, patient record, time and ticket. Logs are kept at least **12 months**, are protected from edits and are reviewed monthly by the CISO (audit finding F-05).
3. Support staff must not copy patient data to chat, email or personal devices. Screenshots with patient data are redacted or deleted after 30 days.

### 4.7 Clinic users

Clinic administrators manage their own users. VitaClin must give them role templates (admin, professional, reception), force MFA, offer a user review report and lock inactive accounts after 90 days.

## 5. Exceptions

Exceptions follow the Information Security Policy: written request, risk, time limit of 6 months or less, decision by the CISO. An exception to MFA or to the leaver rule needs CEO approval.

## 6. Non-compliance

See the Information Security Policy. Sharing credentials or using access without a ticket reason is a serious breach.

## 7. Related documents

`information-security-policy.md`, `retention-disposal-policy.md`, `audit-cycle/audit-report.md` (findings F-01, F-02, F-03, F-05), `iso27001-gap-analysis.xlsx` (5.15 to 5.18, 8.2, 8.3, 8.5), risks R-01 and R-08 in `risk-register.xlsx`.

## 8. Version history

| Version | Date | Change | Author | Approved by |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | First draft (AI-assisted), for approval | Luiz Gustavo Costa e Silva | Pending |
