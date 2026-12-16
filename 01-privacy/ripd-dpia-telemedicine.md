# Data Protection Impact Assessment (RIPD / DPIA): Telemedicine with Recorded Consultations

> **Fictitious scenario.** VitaClin and its clinics do not exist. This is a portfolio exercise. It was drafted with AI assistance and must be reviewed by a lawyer or DPO before any real use (see [`ai-review-log.md`](ai-review-log.md)). The DPO opinion in section 7 is simulated.

**Project:** VitaClin telemedicine with optional recording of consultations | **Controllers:** the client clinics (each clinic adopts this assessment for its own use) | **Processor:** VitaClin | **Sub-processors:** video call provider, cloud provider | **Version / date:** v1.0, 2026-12-15 | **Author:** Luiz Gustavo Costa e Silva | **DPO opinion:** see section 7

Legal reference: LGPD arts. 5, XVII and 38; GDPR art. 35 (and art. 28(3)(f) for the processor's help); ANPD and AEPD guidance on impact assessments (to be checked for the current text).

**Roles.** Under LGPD art. 38 and GDPR art. 35 the controller must assess the risk. VitaClin is the processor for patient data, so it prepares this assessment to help its clinics (GDPR art. 28(3)(f)). Each clinic must review it, add its own facts (for example its retention period) and sign it.

## 1. Why a DPIA is required

- [x] **Sensitive data (health, voice and image):** consultations contain health data.
- [x] **Large scale:** the platform serves about 400 clinics and 250,000 patients; telemedicine will be offered to all of them.
- [x] **Vulnerable data subjects (patients, children):** patients are in a weak position and children are included.
- [x] **New technology (recording):** video and audio recording is new for VitaClin.
- [ ] **Systematic monitoring:** no. Recording is per consultation and opt-in, not continuous monitoring.
- [x] **International transfer:** the video provider may process or support the service from outside Brazil and the EU (to be confirmed), and the Spanish pilot sends EU data to Brazil.

Result: five criteria apply. A DPIA is required before launch (the EU guidelines say two or more criteria usually mean a DPIA is required).

## 2. Description of the processing

| Item | Description |
|---|---|
| Purpose(s) | (1) Run a video consultation between professional and patient. (2) Optional recording, only when the clinic enables it and the patient agrees, for the clinic's legal protection or training of its team. No other purpose. |
| Legal basis (LGPD art. 7 or 11 / GDPR art. 6 and 9) | Consultation: health protection by a health professional or service, LGPD art. 11, II, f / GDPR art. 9(2)(h) with professional secrecy (art. 9(3)). Recording: it is not needed for care itself, so the clinic needs a separate basis: **specific, opt-in consent**, LGPD art. 11, I / GDPR art. 9(2)(a). Refusing the recording must not change the care. For minors, see note 02. |
| Data subjects | Patients (including children and adolescents), legal guardians who join the call, clinic professionals. |
| Personal data categories | Image, voice, name, contact, content of the consultation, session metadata (time, duration, IP address, device), the recording file. |
| Sensitive data | Yes: health, and possibly other sensitive facts said during the call (religion, sexual life). Voice and image are not biometric unless used to identify a person. |
| Sources of the data | The patient and the professional during the call. |
| Recipients and processors | Clinic (controller); VitaClin (processor); video call provider and cloud provider (sub-processors). No one else. Recordings are not shared with marketing, analytics or AI vendors. |
| International transfers and mechanism | Brazil to EU backup region for Spanish clinics. Spanish clinics (EU controllers) to VitaClin in Brazil: EU adequacy decision for Brazil (January 2026; scope to be confirmed), with EU standard contractual clauses (module 2) as the fallback. Video provider support from other countries: not allowed until a transfer mechanism and region lock are confirmed. See note 03. |
| Retention period and disposal | Recording: 30 days by default, then automatic deletion, unless the clinic instructs otherwise and documents the reason (for example when it incorporates part of the content into the medical record, which follows medical record law). Session metadata: 12 months. Deletion is verified and logged. |
| Systems and data flow (diagram link) | Patient and professional browsers connect through the video provider; the recording is written to per-clinic encrypted storage in the cloud provider's region (São Paulo for Brazilian clinics; EU backup for Spanish clinics). Diagram to be added in `00-company/`. |

## 3. Necessity and proportionality

| Principle (LGPD art. 6 / GDPR art. 5) | How it is met |
|---|---|
| Purpose limitation | Two stated purposes. Using recordings for marketing, product analytics or AI training is forbidden in the contract and blocked in the product. |
| Adequacy | Recording is offered only to clinics that ask for it, with the patient's consent. The default is no recording. |
| Necessity / data minimisation | A less intrusive option exists: telemedicine without recording. It is the default. Only audio and video of the consultation are captured; no background capture and no biometric analysis. |
| Free access and transparency | On-screen notice before the call starts and before recording starts; the privacy notice describes recording, retention and rights. Patients can ask for access or deletion (see `dsar-procedure.md`). |
| Data quality | The recording is an exact copy and is not edited. Clinical facts go to the medical record by the professional. |
| Security and prevention | Per-clinic encryption keys, role-based access, MFA, signed expiring links, access logs reviewed monthly, no public storage (see risks R1 and R8). |
| Non-discrimination | Recordings are not used to score, rank or profile patients. A patient who refuses recording receives the same care. |
| Accountability | ROPA row P-03, this DPIA, clinic contracts (DPA), audit evidence from the controls in `03-security-grc/`. |

## 4. Risk identification and assessment

Scale: probability and impact from 1 (low) to 5 (very high). Score = probability x impact. Level: High 15 or more, Medium 8 to 14, Low 7 or less (same scale as `03-security-grc/risk-register.xlsx`). Scores are the author's judgement for the scenario.

| ID | Risk to data subjects | Probability | Impact | Score | Level |
|---|---|---|---|---|---|
| R1 | Unauthorised access to recordings (stolen credentials, insider, support) | 3 | 5 | 15 | High |
| R2 | Recording kept longer than necessary | 4 | 4 | 16 | High |
| R3 | Transfer to the video provider's staff or sub-processors outside Brazil and the EU without safeguards | 3 | 4 | 12 | Medium |
| R4 | Patient or other people on the call are recorded without real awareness or free choice | 3 | 4 | 12 | Medium |
| R5 | Children and adolescents recorded without a guardian's valid consent or against their best interest | 3 | 5 | 15 | High |
| R6 | Recordings reused for other purposes (marketing, AI training, quality scoring) | 2 | 5 | 10 | Medium |
| R7 | Rights requests cannot be honoured because recordings are not indexed by patient | 3 | 3 | 9 | Medium |
| R8 | Mass leak of recordings through misconfigured storage | 3 | 5 | 15 | High |

## 5. Measures to mitigate the risks

| Risk | Measure (technical / organisational) | Owner | Residual score |
|---|---|---|---|
| R1 | Per-clinic encryption keys; access by role and by clinic; MFA for all users; support access only with a ticket reason; record-level access logs reviewed monthly (audit findings F-03 and F-05) | CTO | 2 x 5 = 10 (Medium) |
| R2 | Automatic deletion after 30 days by default; clinic must document any longer period; deletion log and certificate; retention rule in the retention policy | DPO | 2 x 3 = 6 (Low) |
| R3 | Region lock to Brazil (and EU for Spanish clinics); video provider DPA with transfer clauses and sub-processor list; no provider support access to content; yearly review | DPO | 1 x 4 = 4 (Low) |
| R4 | Notice at call start and again before recording; recording starts only after an explicit patient action; visible recording indicator; guardians and companions are told | Product | 1 x 4 = 4 (Low) |
| R5 | Recording of minors off by default; guardian identified and specific, prominent consent for children (LGPD art. 14, §1); best-interest check by the clinic; Spanish age rule for consent applied for Spanish clinics (see note 02) | Product / DPO | 1 x 5 = 5 (Low) |
| R6 | Purpose limitation in the DPA and in code (no export to marketing or AI services); a new DPIA is needed before AI transcription or analysis | DPO | 1 x 5 = 5 (Low) |
| R7 | Recordings indexed by pseudonymous patient reference; request tooling to find, export and delete; tested in the audit cycle | Support lead | 2 x 2 = 4 (Low) |
| R8 | Block public storage by policy; configuration baseline and posture review (R-12 in the risk register); alerts on bulk reads; tabletop exercise on this scenario (`02-incident/`) | Infra | 2 x 4 = 8 (Medium) |

## 6. Conclusion

- [x] **Residual risk acceptable with conditions:** processing may start only when all the conditions below are met.
- [ ] Residual risk high: adopt additional measures before starting.
- [ ] Residual risk high and cannot be reduced: prior consultation with the authority (GDPR art. 36).

**Conditions before launch:**

1. Recording is off by default and needs explicit patient opt-in; refusing has no effect on care.
2. Default deletion after 30 days works and is tested.
3. MFA is mandatory for every user of the module (closes audit finding F-03).
4. Record-level access logging works (closes audit finding F-05).
5. Per-clinic encryption keys and region lock are verified by the evidence collector or a manual test.
6. Video provider DPA signed with the notice clause and the sub-processor list.
7. For Spanish clinics: the adequacy decision's scope confirmed in writing by the DPO, or the EU standard contractual clauses signed with the transfer assessment documented.
8. Recording of minors stays off until the guardian flow is built and tested.
9. AI transcription or analysis is out of scope.

Two residual risks stay Medium (R1 and R8). The clinic, as controller, accepts them in writing after reading this assessment. No residual High risk remains, so prior consultation (GDPR art. 36) is not needed.

## 7. DPO / Encarregado opinion

> **Simulated.** Drafted by the portfolio author. A real DPO or lawyer must give and sign the opinion.

The assessment is proportionate. The main legal point is that recording needs its own basis (consent) because it is not necessary for care, and consent must be free: the patient must be able to refuse without losing care. The second point is the controller and processor split: the clinic decides retention and purpose, so VitaClin should not set longer retention than the clinic instructs. Review in 12 months, before adding any AI feature, before enabling recording of minors, and after any incident involving recordings.

Review date: 2027-12-15, or earlier on any of the triggers above.

## 8. Review

| Date | Change | Author |
|---|---|---|
| 2026-12-15 | First version (simulated, AI-assisted draft) | Luiz Gustavo Costa e Silva |
