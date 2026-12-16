# Vendor Security and Privacy Assessment: Video Call Provider

> **Fictitious vendor.** "The provider" is an invented company. Answers and evidence are scenario assumptions and say nothing about any real supplier. Drafted with AI assistance; scores are the author's judgement.

**Vendor:** Video call provider (fictitious) | **Service:** video and optional recording for VitaClin telemedicine | **Data shared:** video, audio, session metadata (time, duration, IP address), recordings (health data, including children) | **Criticality:** high (Tier 1) | **Assessor:** Luiz Gustavo Costa e Silva | **Date:** 2026-12-15

References: ISO/IEC 27002 controls 5.19 to 5.23; LGPD arts. 39 and 46; GDPR art. 28. Linked records: ROPA row P-03, DPIA `01-privacy/ripd-dpia-telemedicine.md`, risks R-04, R-05 and R-06, audit finding F-07, register entry S-02.

## 1. Tiering

| Factor | Score (1 to 3) | Reason |
|---|---|---|
| Data sensitivity | 3 | Health data, voice and image, children included |
| Business dependency | 3 | Telemedicine cannot run without it; replacing it takes months |
| Access to systems | 2 | Receives media streams and writes recordings to VitaClin storage; no access to the database |
| **Total** | **8** | **Tier 1** (7 to 9): yearly full review |

## 2. Questionnaire and score

Score: 0 no or no evidence, 1 partial, 2 adequate and self-declared, 3 adequate with independent evidence. Weighted score = weight x score / 3.

| # | Area | Question | Answer | Evidence | Score | Weight | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | Certifications | ISO/IEC 27001, 27701 or SOC 2 report? Scope and validity? | ISO/IEC 27001 certificate valid to 2027-09 and SOC 2 Type II (period 2025-07 to 2026-06). No ISO/IEC 27701. The ISO scope covers live video but not the cloud recording add-on, which VitaClin will not use. | Certificate and report received (simulated) | 3 | 15 | 15.0 |
| 2 | Data location | Where is data stored and processed? Sub-processors? | Regional hosting in São Paulo and Frankfurt; routing is global by default; region lock needs a setting. Support staff in two other regions can see metadata. | Architecture sheet (simulated) | 2 | 8 | 5.3 |
| 3 | Encryption | In transit (TLS version) and at rest? Who manages the keys? | TLS 1.2 or higher and DTLS-SRTP in transit; AES-256 at rest with provider-managed keys; no customer-managed keys. | Security whitepaper (self-declared) | 2 | 14 | 9.3 |
| 4 | Access | MFA for staff, least privilege, access reviews? | MFA for all staff; quarterly review of privileged access. The SOC 2 report lists two exceptions in access reviews. | SOC 2 report | 2 | 12 | 8.0 |
| 5 | Vulnerabilities | Pentest frequency, patching deadlines, bug bounty? | Yearly external test; critical fixes within 14 days; public disclosure programme. | Executive summary only | 2 | 10 | 6.7 |
| 6 | Incidents | Notification deadline to clients; incidents in the last 24 months? | Notice within 72 hours. One incident in 24 months: a log bucket with session metadata, disclosed. | DPA clause; incident notice | 1 | 12 | 4.0 |
| 7 | Continuity | Backups, RPO and RTO, disaster recovery tests? | Multi-region; RTO 4 hours, RPO 15 minutes; yearly recovery test. | SOC 2 availability criterion | 3 | 8 | 8.0 |
| 8 | Privacy | DPA signed? Help with data subject requests? Deletion at contract end? | Standard DPA with the GDPR art. 28 content; help in 10 business days; deletion in 30 days, certificate on request. | Signed DPA | 2 | 10 | 6.7 |
| 9 | Transfers | International transfer mechanism? | EU standard contractual clauses only; no ANPD standard clauses for Brazil. | DPA annex | 1 | 6 | 2.0 |
| 10 | Subcontracting | List of sub-processors and notice of changes? | Public list of 9 sub-processors; 30 days' notice; right to object. | Public page | 3 | 5 | 5.0 |
| | **Total** | | | | | **100** | **70.0** |

**Rating: Medium risk** (65 to 79). The same numbers are in `tprm-register.xlsx`, sheet Scoring, calculated by formulas.

## 3. Gate checks

| Gate | Result |
|---|---|
| G1 DPA with the GDPR art. 28 and LGPD art. 39 content signed | Pass |
| G2 Encryption in transit | Pass |
| G3 Breach notice to VitaClin within 24 hours | **Fail** (72 hours). VitaClin must tell each clinic without undue delay, and the clinic has 72 hours from awareness to notify the AEPD. A 72-hour supplier notice would use all of it. |
| G4 Region lock to Brazil (and EU for Spanish clinics) | **Open**: must be switched on and tested |
| G5 Valid transfer mechanism for each data flow | **Open**: Brazil to provider has no ANPD clauses |

## 4. Risks for VitaClin and its clinics

| Risk | Description | Link |
|---|---|---|
| Late breach notice | The provider's 72-hour notice breaks VitaClin's own duty to the clinics | R-04, R-07 |
| Data outside the intended regions | Default routing and support access can move data outside Brazil and the EU | R-06 |
| Provider holds recordings longer than needed | A buffer copy could stay after delivery to VitaClin's storage | R-05 |
| Weak provider access control | Two SOC 2 exceptions on access reviews | R-04 |

## 5. Decision

**Approved with conditions.** The score (70.0) is Medium and two gates are open and one failed, but all three can be closed before go-live. VitaClin may configure and test the integration now, but must not launch recording or the Spanish pilot until C1 to C4 are closed.

| # | Condition | Owner | Due | Evidence that closes it |
|---|---|---|---|---|
| C1 | Add to the DPA a breach notice to VitaClin within 24 hours | DPO | Before go-live (target 2027-03-31) | Signed addendum |
| C2 | Switch on region lock (Brazil; EU for Spanish clinics) and block support access to content | CTO | Before go-live | Configuration export and a test |
| C3 | Fix the transfer mechanism: EU standard contractual clauses for processor to sub-processor transfers and ANPD standard clauses, or written confirmation that data stays in Brazil and the EU; record the decision in legal note 03 | DPO | Before the Spanish pilot | Signed clauses or confirmation |
| C4 | Get written confirmation that any recording buffer is deleted within 24 hours of delivery to VitaClin storage, and test it | CTO | Before go-live | Letter and test log |
| C5 | Review the two SOC 2 access-review exceptions and ask for a bridge letter covering the time since the report ended | CISO | 2027-02-28 | Letter and review note |
| C6 | Track the ISO certificate end date (2027-09) and ask for the new certificate | CISO | 2027-10-15 | New certificate on file |

## 6. Monitoring and review

- **Conditions check:** 2027-03-31.
- **Full review:** 2027-12-15, or earlier on a supplier incident, a change of sub-processors or a change in the service.
- **Watch:** supplier security notices, certificate dates and sub-processor changes. Keep results in the register (S-02).
- **Exit:** at the end of the contract, deletion of all data with a certificate and removal of access.

## 7. Limits

- Fictitious vendor; evidence is simulated.
- Most answers come from the vendor's own documents. Only the certification, the SOC 2 report and the continuity answer are independent (score 3).
- No technical test of the provider was done; only documents were reviewed.
- Scores are judgement and should be re-run after C1 to C4 are closed.
