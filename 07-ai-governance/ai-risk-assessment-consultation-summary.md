# AI Risk Assessment: AI Summary of Recorded Telemedicine Consultations

> **Fictitious company, proposed feature.** VitaClin and this feature do not exist. Drafted with AI assistance; framework references must be verified (see `../01-privacy/ai-review-log.md`). Not approved by anyone.

| Item | Value |
|---|---|
| System | AI-assisted draft summary of a recorded telemedicine consultation (speech to text, then a language model writes a draft note) |
| Status | Proposed, not built |
| Date / version | 2026-12-15, v0.1 |
| Owners | CISO and DPO (with the Product lead) |
| Frameworks | NIST AI RMF 1.0 (Govern, Map, Measure, Manage); ISO/IEC 42001:2023 (clause 6.1.4 and Annex A) |
| Decision | **Do not launch yet. Pilot allowed only when conditions C1 to C8 are met.** |

## 1. What it does, and what it must not do

**Use:** after a recorded consultation (recording is opt-in, see `../01-privacy/ripd-dpia-telemedicine.md`), produce a **draft note** that the health professional reads, edits and saves in the record. **Assumption:** the model is a third-party service, so it becomes a new sub-processor of patient data.

**Out of scope, never allowed:** diagnosis, triage, treatment suggestions, anything shown to patients, decisions about people, training or tuning a model on clinic data, use for marketing or scoring. Any of these needs a new assessment and a new DPIA.

## 2. Risks

Scale: probability and impact 1 to 5; High 15 or more, Medium 8 to 14, Low 7 or less (same as the risk register).

| ID | Risk (harm) | P x I | Level | NIST trustworthy characteristic and AI RMF function | ISO/IEC 42001 | Treatment | Residual |
|---|---|---|---|---|---|---|---|
| A1 | The summary invents or omits a fact (medication, allergy, dose) and an error enters the medical record, harming the patient | 4 x 5 = 20 | High | Valid and reliable; Measure | Annex A.6 (life cycle, testing) | Professional must review and edit before saving; draft marked "AI-generated"; accuracy test before pilot (C3); error reporting; edit rate tracked | 2 x 4 = 8 Medium |
| A2 | The professional trusts the draft without reading it (automation bias) | 4 x 4 = 16 | High | Accountable and transparent; Manage | Annex A.9 (use of AI systems) | The save button works only after a review step; audit a sample of accepted notes each month; training for professionals | 3 x 3 = 9 Medium |
| A3 | Health data goes to the model provider: kept, used for training or moved to another country | 3 x 5 = 15 | High | Privacy-enhanced; Map and Manage | Annex A.7 (data) and A.10 (third parties) | Provider assessed as Tier 1 (`../03-security-grc/tprm/`); contract bars training, requires zero retention, region lock and breach notice within 24 hours; DPIA addendum | 2 x 4 = 8 Medium |
| A4 | Transcription is worse for some accents, languages, children's voices or speech impairments, so quality is unequal | 4 x 3 = 12 | Medium | Fair, with harmful bias managed; Measure | Annex A.5 (impact on people) and A.6 | Test by language, accent and age group; publish results to clinics; manual notes always available | 2 x 3 = 6 Low |
| A5 | Patients do not know AI processes their consultation | 3 x 4 = 12 | Medium | Accountable and transparent; Govern | Annex A.8 (information for interested parties) | Separate notice and consent for AI processing; refusing changes nothing in the care | 1 x 4 = 4 Low |
| A6 | The feature drifts into other uses (diagnosis hints, marketing, model training) | 3 x 5 = 15 | High | Accountable and transparent; Govern | Clause 6.1.4 and Annex A.2 | Purpose fixed in the contract and in code; a new use needs a new assessment and DPO sign-off | 1 x 5 = 5 Low |
| A7 | The feature is later classed as medical device software or a high-risk AI system, with extra legal duties | 3 x 4 = 12 | Medium | Safe; Map | Annex A.5 and clause 4.1 | Keep it an administrative draft; get a written legal classification before launch (C7) | 2 x 3 = 6 Low |

## 3. Conditions before a pilot

| # | Condition | Owner |
|---|---|---|
| C1 | DPIA addendum for AI processing, with the DPO's opinion | DPO |
| C2 | Model provider assessed as Tier 1 and contract signed (no training, zero retention, region lock, 24-hour breach notice) | CISO |
| C3 | Accuracy test on a set of synthetic consultations reviewed by a clinician; pass mark set with the clinician beforehand, with no uncorrected error in medication, allergy or dose | Product |
| C4 | Test results by language, accent and age group | Product |
| C5 | Separate patient notice and consent; refusal path works | DPO |
| C6 | The review step is enforced in the product and tested | CTO |
| C7 | Written legal view on classification (Brazilian medical-software rules, EU medical device and AI Act rules) | DPO and Legal |
| C8 | Kill switch and an AI incident route in the incident plan | CISO |

## 4. Monitoring

Track monthly: edit rate of drafts, errors reported, share of notes accepted without edits (a warning sign for A2), complaints, and provider incidents. Review this assessment after 6 months, on any model change and after any incident. Treat a wrong note found in a record as an incident.

## 5. Mapping to the frameworks

| NIST AI RMF function | What this assessment does | ISO/IEC 42001 |
|---|---|---|
| Govern | Owners, policy limits (section 1), accountability for review | Clauses 5 (leadership) and Annex A.2, A.3 |
| Map | Context, intended use, harms, third parties (sections 1 and 2) | Clause 6.1.4 impact assessment, Annex A.5 |
| Measure | Accuracy and bias tests, monitoring metrics (C3, C4, section 4) | Clause 9 and Annex A.6 |
| Manage | Treatments, conditions, kill switch, incidents (C1 to C8) | Clauses 8 and 10, Annex A.9 and A.10 |

## 6. Limits

- The feature is not built, so nothing was tested. Scores are the author's judgement.
- VitaClin has no AI management system. This is a single assessment, not ISO/IEC 42001 compliance.
- ISO/IEC 42001 is paywalled. Public sources confirm clause 6.1.4 (AI system impact assessment) and that Annex A has A.2 (policies), A.5 (impact assessment), A.6 (life cycle), A.8 (interested parties) and A.10 (suppliers and customers). The objectives behind A.3, A.4, A.7 and A.9 were not confirmed, so those labels stay unverified (log item 13).
- The seven NIST AI RMF 1.0 characteristics used in section 2 were checked. NIST has said a revision is in progress, so check which version applies.

## 7. Legal context checked on 2026-12-16 (public sources, not the primary texts)

This is input for condition C7, not a classification. It needs a lawyer's written view.

| Topic | What the sources say | Effect on this feature |
|---|---|---|
| Brazil, medical software | ANVISA RDC 657/2022 regulates software with a medical purpose as a medical device (SaMD). It leaves out software used only for administrative and financial management of a health service | A draft clinical note is neither clearly administrative nor clearly a medical purpose, so the answer depends on the intended purpose. Not decided |
| EU, AI Act | AI that is a medical device needing a notified body is high-risk. Obligations for that group apply from 2 August 2028 under the political agreement of May 2026 on the Digital Omnibus (adoption not confirmed) | Applies only if the feature is classed as a medical device. Not decided |
| Brazil, AI law | Bill PL 2338/2023 passed the Senate in December 2024 and was still in the Chamber of Deputies with no plenary vote in the latest report found (August 2026) | No general AI law is assumed to be in force; re-check before any launch |
