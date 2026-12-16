# Internal Audit Report: Information Security Controls (VitaClin, fictitious)

> **Simulation.** VitaClin does not exist. Results, evidence and owners are scenario assumptions written for this portfolio. Report date: 2026-12-15. Period tested: 2026-09-01 to 2026-11-30.

## 1. Conclusion

Of the 10 controls tested, **1 is effective, 4 work with exceptions and 5 are not effective**. The audit found **4 major nonconformities, 5 minor nonconformities and 2 opportunities for improvement**. The four major nonconformities (access review, MFA for clinic users, record-level logging and incident management) would normally block certification and expose health data. They should be fixed first.

This is consistent with the gap analysis (average maturity 1.5) and confirms the highest risks in the risk register: R-01 (access to health records) and R-07 (incident notification).

## 2. Results by control

| Test | Control | Design | Sample | Exceptions | Effectiveness | Finding |
|---|---|---|---|---|---|---|
| T-01 | 5.18 Access rights | Not effective | 8 of 24 | 2 | Not effective | F-01 |
| T-02 | 6.5 Responsibilities after termination or change of employment | Partially effective | 9 of 9 | 5 | Exceptions noted | F-02 |
| T-03 | 8.5 Secure authentication | Partially effective | 85 of 2210 | 21 | Not effective | F-03 |
| T-04 | 8.13 Information backup | Partially effective | 15 of 91 | 1 | Exceptions noted | F-04 |
| T-05 | 8.15 Logging | Partially effective | 10 of 140 | 7 | Not effective | F-05 |
| T-06 | 8.8 Management of technical vulnerabilities | Partially effective | 8 of 14 | 2 | Exceptions noted | F-06 |
| T-07 | 8.32 Change management | Effective | 15 of 120 | 0 | Effective | OFI-01, OFI-02 |
| T-08 | 5.20 Addressing information security within supplier agreements | Partially effective | 8 of 11 | 5 | Exceptions noted | F-07 |
| T-09 | 5.24 Information security incident management planning and preparation | Not effective | 6 of 6 | 6 | Not effective | F-08 |
| T-10 | 6.3 Information security awareness, education and training | Partially effective | 15 of 60 | 15 | Not effective | F-09 |

Design: 1 effective, 7 partially effective, 2 not effective. Effectiveness: 1 effective, 4 with exceptions, 5 not effective.

## 3. Findings and action plan

| ID | Control | Rating | Condition | Recommendation | Owner and due date |
|---|---|---|---|---|---|
| F-01 | 5.18 | Major nonconformity | No access review exists. In a sample of 8 of 24 accounts with access to health records, one engineer who changed role still had access and one shared account was used by three people. | Approve the access control policy, run a first review of all 24 accounts now, then every quarter with signed evidence. Replace the shared account with named accounts. | CISO, 2027-03-31 |
| F-02 | 6.5 | Minor nonconformity | Access was removed late for 5 of 9 leavers (1 to 7 days after the exit date). No use after the exit date was found. | Add a same-day deadline and an owner to the checklist; trigger deprovisioning from the HR exit record. | HR, 2027-05-31 |
| F-03 | 8.5 | Major nonconformity | MFA is optional for clinic users: 6 of 25 sampled accounts use it. Two contractor accounts, one with production access, have no MFA. | Make MFA mandatory for all users with a rollout plan and support for clinics; enrol or remove the contractor accounts. | CTO, 2027-03-31 |
| F-04 | 8.13 | Minor nonconformity | No restore test is required and no RTO or RPO exists. One of 15 sampled backup runs failed without an alert. | Define RTO and RPO, alert on failed runs and run a documented restore test every quarter. | Infra, 2027-03-31 |
| F-05 | 8.15 | Major nonconformity | 7 of 10 sampled support accesses to patient records could not be traced to a named user and a record. | Log record-level access with user, time and reason; keep logs 12 months in a store that staff cannot edit. | CTO, 2027-03-31 |
| F-06 | 8.8 | Minor nonconformity | 2 of 8 sampled High findings stayed open 71 and 95 days. Hosts and cloud accounts are not scanned. | Set deadlines (Critical 7 days, High 30 days), assign owners and add host and cloud scans. | CTO, 2027-06-30 |
| F-07 | 5.20 | Minor nonconformity | No signed DPA for the CRM and analytics suppliers. 3 of 6 signed DPAs set no deadline to notify a breach. | Confirm which data each supplier holds, sign DPAs, add a notice clause (for example 48 hours) and make the DPA a step before onboarding. | DPO, 2027-06-30 |
| F-08 | 5.24 | Major nonconformity | The incident plan is a draft. None of 6 recorded security events was classified or assessed for notification. | Name roles, approve the plan, add a severity scale and run the tabletop exercise (02-incident). | CISO, 2027-02-28 |
| F-09 | 6.3 | Minor nonconformity | 6 of 15 sampled staff have no onboarding record and none has had training in the last 12 months. | Run a yearly programme with a phishing test and role-based content for support; keep attendance records. | CISO, 2027-06-30 |
| OFI-01 | 8.32 | Opportunity for improvement | Emergency changes and infrastructure changes outside the pipeline are not covered by a written rule. | Document the emergency path with an after-the-fact review within 2 working days. | CTO, 2027-06-30 |
| OFI-02 | 8.8, 8.32 | Opportunity for improvement | Evidence for these controls was collected by hand during the audit. | Run 04-grc-engineering/evidence-collector on a schedule (branch protection and Dependabot) and keep the reports as evidence. | CISO, 2027-06-30 |

Full detail (criteria, cause, effect, closure evidence) is in `audit-workpapers.xlsx`, sheet Findings.

## 4. What works well

- **Staff MFA:** 58 of 60 staff accounts are enrolled.
- **Change management:** 15 of 15 sampled deployments had an approved pull request and passing checks.
- **Pipeline:** the pipeline in `06-devsecops` blocks fixable High and Critical image vulnerabilities and signs images.
- **Video call provider:** its DPA is signed and covers the recordings.

## 5. Effect on the other documents

- **Gap analysis:** control 8.13 should move from "Implemented" (maturity 3) to "Partially implemented" (maturity 2), because of the unalerted failed run and the missing restore test. The gap analysis was updated.
- **Risk register:** no score changes yet. R-01 and R-07 stay High until the major findings are closed. Review scores after the retest.
- **Priorities:** fix F-08 (incident plan, due 2027-02-28) first, then F-01, F-03, F-04 and F-05 (due 2027-03-31).

## 6. Limits of this audit

- Simulated organisation and evidence; sample sizes simplified.
- One auditor, who also wrote the gap analysis and the risk register (self-review threat).
- Only 10 of 93 controls were tested. Untested controls carry the gap analysis rating, not an audit conclusion.
- Retest results are pending. No finding is closed.

## 7. Retest plan

Retests are planned two weeks after each due date (see the Retest sheet). Major nonconformities are due first, so the first retests fall in March and April 2027, before the certification audit stage 1.
