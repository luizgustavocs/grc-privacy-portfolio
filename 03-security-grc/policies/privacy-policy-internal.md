# Internal Privacy and Personal Data Protection Policy

> **Fictitious company, draft policy.** Drafted with AI assistance (see `01-privacy/ai-review-log.md`). Legal references must be verified before real use. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-15 |
| Owner | DPO / Encarregado |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.34, 5.31, 5.8; LGPD arts. 6, 37, 38, 39, 41, 46, 48; GDPR arts. 5, 24, 25, 28, 30, 32, 33, 35 |

## 1. Purpose

Set the rules that make VitaClin handle personal data lawfully, fairly and safely, as a **processor** for the patient data of its client clinics and as a **controller** for its own data (employees, candidates, leads, clinic users, website visitors).

## 2. Scope

All staff and contractors, all processing in the ROPA (`01-privacy/ropa-vitaclin.xlsx`), in Brazil and Spain.

## 3. Roles and responsibilities

| Role | Responsibility |
|---|---|
| DPO | Advises, keeps the ROPA, runs the request process, decides on notifications, reports to the CEO without conflict of interest |
| CISO | Technical and organisational security measures |
| CTO / Product | Privacy by design in features; asks the DPO before any new processing |
| Support lead | Handles requests and patient data in tickets under this policy |
| Marketing | Uses only the data and bases the LIA allows |
| All staff | Process personal data only for their job, report incidents and requests at once |

## 4. Policy statements

1. **Principles.** Process only for stated purposes, with the minimum data, accurate, kept no longer than needed, secure and transparent (LGPD art. 6; GDPR art. 5).
2. **Role first.** Before any new processing, decide whether VitaClin is processor or controller. As processor, use patient data **only on the clinic's documented instructions**; never for VitaClin's own purposes.
3. **Records.** Every processing activity must be in the ROPA before it starts, with purpose, basis, data, recipients, transfers and retention. The DPO reviews the ROPA every 6 months.
4. **Legal basis.** Choose and record the basis. Legitimate interest needs a written balancing test (LIA) and is never used for health data. Consent is specific, separate and withdrawable.
5. **Privacy by design.** Product features that use personal data need a privacy review at project intake. A **DPIA** is required for large-scale or sensitive processing, vulnerable people (including children), new technology such as recording or AI, or transfers. No such feature goes live without it.
6. **Children.** Do not record or profile minors until the guardian flow is built and tested; never use their data for marketing.
7. **Marketing.** Patient data is **never** used for VitaClin marketing. Business contact data follows the LIA, with an opt-out in every message.
8. **Processors and suppliers.** No supplier may handle personal data without a signed data processing agreement with a breach notice to VitaClin within **24 hours**, a sub-processor list and a deletion duty. The supplier is tiered and assessed (`03-security-grc/tprm/`).
9. **International transfers.** No new transfer or new region without the DPO's written decision on the transfer tool.
10. **Data subject requests.** Requests are handled under `01-privacy/dsar-procedure.md`. A request about patient data is forwarded to the clinic within **2 business days**.
11. **Security.** Apply the access control, retention and incident policies. Do not put personal data in chat, tickets or test environments unless the policy allows it. Test data must be synthetic or masked.
12. **Incidents.** Report any suspected breach to the CISO at once. The DPO decides on notification, which must meet the ANPD, AEPD and clinic deadlines set in the incident plan.
13. **Training.** All staff complete privacy training at onboarding and yearly; support staff get role-based training on handling patient data.

## 5. Exceptions

Written request to the DPO. Exceptions to the "patient data only on instruction" rule, to the DPIA duty or to the supplier DPA rule are not allowed.

## 6. Non-compliance

See the Information Security Policy. Using patient data for a personal or marketing purpose is a serious breach and may be reported to the authority and the clinic.

## 7. Related documents

`01-privacy/` (ROPA, DPIA, LIA, request procedure, legal notes), `02-incident/`, `access-control-policy.md`, `retention-disposal-policy.md`, `iso27001-gap-analysis.xlsx` (5.34), risks R-05, R-06, R-10 and R-11.

## 8. Version history

| Version | Date | Change | Author | Approved by |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | First draft (AI-assisted), for approval | Luiz Gustavo Costa e Silva | Pending |
