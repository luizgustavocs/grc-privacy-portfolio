# Data Subject Request (DSAR) Procedure

> **Fictitious scenario.** Drafted with AI assistance and to be reviewed by a lawyer or DPO before any real use (see [`ai-review-log.md`](ai-review-log.md)).

**Organisation:** VitaClin (fictitious) | **Version:** v1.0, 2026-12-15 | **Owner:** Data Protection Officer (Encarregado)

Legal reference: LGPD arts. 18 and 19; GDPR arts. 12 to 22. Check the current ANPD regulations and AEPD guidance before use.

## 1. Who answers: the two situations

VitaClin is **processor** for patient data and **controller** for its own data. The procedure differs.

| Situation | Examples | Who decides the answer | VitaClin's duty |
|---|---|---|---|
| **Patient data** (ROPA rows P-01 to P-04, P-11) | A patient asks for a copy of the record or a recording | The **clinic** (controller) | Forward the request to the clinic within **2 business days**, tell the patient it was forwarded, and help the clinic find, export or delete the data. Do not answer on substance without the clinic's instruction (LGPD art. 39; GDPR art. 28(3)(e)). |
| **VitaClin's own data** (ROPA rows P-05 to P-10, P-12) | An employee, a lead or a clinic user asks about their data | **VitaClin** (controller) | Run the full workflow in section 3. |

## 2. Rights covered

| Right | LGPD | GDPR |
|---|---|---|
| Confirmation and access | Art. 18, I and II | Art. 15 |
| Rectification | Art. 18, III | Art. 16 |
| Anonymisation, blocking or deletion of unnecessary data | Art. 18, IV | Art. 17 / 18 |
| Portability | Art. 18, V | Art. 20 |
| Deletion of data processed with consent | Art. 18, VI | Art. 17 |
| Information about sharing | Art. 18, VII | Art. 15(1)(c) |
| Information on refusing consent and its consequences | Art. 18, VIII | Art. 7 |
| Withdrawal of consent | Art. 18, IX | Art. 7(3) |
| Review of automated decisions | Art. 20 | Art. 22 |
| Objection | Art. 18, § 2 | Art. 21 |

## 3. Channels

- **Email:** privacy@vitaclin.example (fictitious).
- **Web form** on the privacy page, and an in-app option "My data".
- The channel is published in the privacy notice. A request received through any other channel (support, chat, sales) must be passed to the DPO the same day.
- Requests from a representative or a guardian need proof of authority.

## 4. Workflow (own data)

| Step | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Register the request (ticket number, date, channel, right invoked) and send a confirmation of receipt | Privacy team | Same day |
| 2 | Verify identity in a proportionate way: use what the person already provided; never ask for more data than needed; delete copies of identity documents after checking | Privacy team | Day 3 |
| 3 | Locate the data (use the ROPA to know which systems hold it) | System owners | Day 8 |
| 4 | Assess exceptions: legal retention (for example health record or tax rules), rights of others, legal claims. Record the reason. | DPO / legal | Day 11 |
| 5 | Execute and answer the person | Privacy team | **Brazil:** immediate simplified answer, or full declaration within 15 days (LGPD art. 19); internal target: day 15. **Spain / EU:** one month (GDPR art. 12(3)); internal target: day 25. A complex case may be extended by up to two more months in the EU if the person is told within the first month. |
| 6 | Tell processors and recipients when data is corrected or deleted (LGPD art. 18, § 6; GDPR art. 19) | Privacy team | Day 15 |
| 7 | Close and keep evidence (request, decision, answer) without keeping more data than needed | Privacy team | Day of the answer |

## 5. Rules for refusal and exceptions

- Refuse only with a written legal reason, and tell the person how to complain to the authority (ANPD in Brazil; AEPD in Spain).
- **Deletion of health data** can be refused or limited when the law requires keeping the record (for example medical record retention). The clinic decides. VitaClin never deletes a medical record on its own.
- **Recordings of telemedicine** (see `ripd-dpia-telemedicine.md`) are indexed by patient reference so they can be found, exported or deleted when the clinic instructs.
- Manifestly unfounded or excessive requests (GDPR art. 12(5)) may be refused or charged only after the DPO records the reason.

## 6. Response templates

Keep short, in plain language, in Portuguese or Spanish as needed.

- **Confirmation of receipt:** "We received your request on `<date>` (ticket `<n>`). We will answer by `<date>`."
- **Request for identity verification:** "To protect your data, please confirm `<one item already held>`. Do not send more documents than asked."
- **Answer (done):** what was done, which data and systems were covered, and the right to complain.
- **Partial or full refusal:** the legal reason in simple words, what can still be done, and how to complain to the authority.
- **Forwarded to the clinic (patient data):** "Your clinic decides this request. We sent it to `<clinic>` on `<date>`. Contact them for the answer."

## 7. Metrics

| Metric | Target |
|---|---|
| Requests per type and per month | Reported to management |
| Average response time | Under 15 days |
| Requests answered late | 0 |
| Requests forwarded to clinics within 2 business days | 100% |

Review the procedure yearly and after any complaint. Linked risk: R-10 in `03-security-grc/risk-register.xlsx`. Tested in the audit cycle as a follow-up (not yet in the sample).
