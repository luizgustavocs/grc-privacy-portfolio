# Business Impact Analysis and Continuity Plan (one page)

> **Fictitious company, draft.** The recovery targets are **proposals by the author for the scenario**, not measured results and not approved. VitaClin does not exist and nothing here was tested. Date 2026-12-16, v0.1.

| Item | Value |
|---|---|
| Owner | CTO (CISO for tests) |
| Closes | Gap analysis 5.29, 5.30 and 8.14 (as a draft); audit finding F-04 (no RTO or RPO); risks R-03 and R-14 |
| Links | `../policies/information-security-policy.md`, `../../02-incident/incident-response-plan.md`, `../audit-cycle/audit-report.md` |

## 1. Business impact analysis

Clinics use VitaClin during the working day. A long outage stops appointments and access to records, so the first hours matter most. MTD is the longest outage the clinic can bear before serious harm. RTO is the recovery time we aim for. RPO is the most data we accept to lose.

| Service | Who is hurt, and how | Impact if down | MTD | RTO | RPO | Depends on |
|---|---|---|---|---|---|---|
| Electronic health record and scheduling | Clinics cannot see history or book patients; patient safety risk | Critical | 8 h | **4 h** | **15 min** | Database, file storage, cloud region, identity provider |
| Telemedicine session | Remote consultations fail | High | 24 h | 8 h | Not applicable (recordings: 24 h) | Video provider, platform |
| Exam file storage | Results unavailable | High | 24 h | 8 h | 4 h | File storage, cloud region |
| Billing and payments | Clinics cannot invoice | Medium | 72 h | 24 h | 4 h | Payment gateway |
| Support tools | Slower help | Medium | 72 h | 24 h | 24 h | Ticket tool |
| Email and SMS reminders | Missed appointments | Medium | 72 h | 24 h | 24 h | Messaging provider |
| Website and marketing | None for care | Low | 7 days | 72 h | 24 h | Hosting |

## 2. Recovery strategy

- **Today (from the gap analysis):** daily backups, replicated to the EU region, no restore test, no alert on a failed run, no failover to another region.
- **Target for the record service:** database backups with point-in-time recovery to meet a 15 minute RPO; restore into a second region from the backups (a cold restore, no standby, to keep cost low); infrastructure defined as code so a new environment starts in minutes.
- **Whether 4 hours is achievable is unknown** until the first restore test. The test result replaces this proposal.
- **Keep data law in mind:** a restore in the EU region for Spanish clinics and in Brazil for Brazilian clinics, with access limited as in legal note 03.
- **Suppliers:** each Tier 1 supplier's recovery commitment is checked in its assessment (`../tprm/`).

## 3. Plan

| Step | Who | How |
|---|---|---|
| Detect and declare | On-call engineer, then incident manager | Alert or clinic report; severity per the incident plan; declare "continuity event" when the RTO of a Critical service is at risk |
| Decide | Incident manager with CTO | Restore in place, or fail over to the second region |
| Recover | Technical lead | Follow the restore runbook, in the order of the table in section 1 |
| Communicate | Communication lead | Status page and a message to clinic admins at 30 minutes and then every 60 minutes; the DPO decides on any breach notice |
| Minimum security while degraded (5.29) | CISO | Keep access control and logging on; no shared admin accounts; no copy of patient data to personal devices; emergency access is logged and reviewed afterwards |
| Close | CISO | Lessons learned within 10 working days; update this page and the risk register |

## 4. Tests

| Test | Frequency | Pass condition | First due |
|---|---|---|---|
| Restore of the database and files into a clean environment, timed | Every quarter (audit finding F-04) | Meets the RTO and RPO of the record service, evidence saved | 2027-03-31 |
| Alert on failed backup runs | Continuous | Failed run alerts within 1 hour | 2027-03-31 |
| Tabletop exercise (a regional outage during clinic hours) | Yearly | Decisions and calls follow this page; gaps logged | 2027-06-30 |

## 5. Limits

The numbers are proposals, there is no cost estimate, no restore has ever been run, and clinic contracts (SLA) were not read. People and office loss are out of scope for a company that works from the cloud.
