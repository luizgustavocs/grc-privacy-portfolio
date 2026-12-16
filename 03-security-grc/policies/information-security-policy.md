# Information Security Policy

> **Fictitious company, draft policy.** VitaClin does not exist. Drafted with AI assistance and written to answer the gaps in the gap analysis (control 5.1) and the audit report. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-15 |
| Owner | CISO |
| Approver | CEO (pending) |
| Review | Every 12 months, and after a major change or incident |
| Main controls | ISO/IEC 27002:2022 5.1, 5.2, 5.4, 5.35, 5.36; ISO/IEC 27001 clauses 5.2, 6.1, 9.2, 9.3 |

## 1. Purpose

Protect the confidentiality, integrity and availability of the information VitaClin handles, above all the health data of patients held for client clinics, and meet the law (LGPD, GDPR) and the contracts with clinics and hospitals.

## 2. Scope

All employees, contractors and suppliers with access to VitaClin information or systems, in Brazil and Spain. All systems, data and devices used for VitaClin business, including remote work. VitaClin is a processor for patient data and a controller for its own data (see `00-company/vitaclin-profile.md`).

## 3. Roles and responsibilities

| Role | Responsibility |
|---|---|
| CEO | Approves this policy, provides budget, chairs the management review every quarter, accepts residual risks above the appetite in writing |
| CISO | Owns the information security management system (ISMS), keeps the risk register and the gap analysis, runs the internal audit programme |
| DPO / Encarregado | Advises on privacy, owns the records of processing and the data subject request process, decides on breach notifications |
| CTO | Applies the policy in engineering, access and change control |
| Infrastructure lead | Operates cloud, backup, endpoint and network controls |
| HR | Screening, contracts, training records, joiner-mover-leaver steps |
| All staff | Follow the policy, finish training, report incidents at once |

## 4. Policy statements

1. **Security objectives.** The CISO must keep these measurable objectives and report them every quarter: no residual High risk in the register; all major audit nonconformities closed by their due date; average control maturity of at least 3 (defined) on the 0 to 5 scale; every Tier 1 supplier assessed yearly.
2. **Risk management.** VitaClin must assess risks with the method in `risk-register.xlsx` (ISO 31000 and ISO/IEC 27005), review the register every quarter and after any incident or major change, and record each acceptance. No residual High risk is accepted. A residual Medium risk needs written acceptance by its owner and the CEO.
3. **Policy framework.** This policy is the top level. Topic policies (access control, privacy, retention and disposal, acceptable use, backup) must be consistent with it. Staff must be able to find the current version of each policy.
4. **Information classification.** Information must be classified (public, internal, confidential, restricted health data) and handled by its level. Patient and health data is always restricted.
5. **Legal and contractual duties.** The DPO must keep a register of applicable laws and contract requirements (LGPD, GDPR, medical council rules, client contracts) with owners, and review it yearly.
6. **Incidents.** Every suspected incident must be reported at once to the CISO. Incidents are handled under the incident response plan (`02-incident/`).
7. **Suppliers.** Suppliers that handle personal data must be tiered, assessed and bound by a data processing agreement before use (`03-security-grc/tprm/`).
8. **Awareness.** All staff must complete security and privacy training at onboarding and every year; attendance is recorded.
9. **Assurance.** The CISO must run an internal audit at least yearly on a risk basis, and the CEO must review results, findings and objectives every quarter (ISO/IEC 27001 clauses 9.2 and 9.3).
10. **Continual improvement.** Each finding has an owner, a due date and a retest; closure needs evidence.

## 5. Exceptions

Exceptions need a written request to the CISO with the reason, the risk and a time limit of at most 6 months. The CISO decides, records it in the exception register and informs the CEO of any exception that leaves a High risk. No exception may breach the law or a client contract.

## 6. Non-compliance

Breaches may lead to disciplinary action under the HR procedure, to the end of a contract for suppliers, and to reporting to authorities where the law requires. Reporting a breach in good faith is never punished.

## 7. Related documents

`03-security-grc/risk-register.xlsx`, `iso27001-gap-analysis.xlsx`, `audit-cycle/`, `tprm/`, `policies/access-control-policy.md`, `policies/privacy-policy-internal.md`, `policies/retention-disposal-policy.md`, `02-incident/incident-response-plan.md`, `01-privacy/`.

## 8. Version history

| Version | Date | Change | Author | Approved by |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | First draft (AI-assisted), for approval | Luiz Gustavo Costa e Silva | Pending |
