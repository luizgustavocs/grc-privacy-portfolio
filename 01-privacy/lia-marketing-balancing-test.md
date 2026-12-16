# Legitimate Interest Assessment (LIA) / Balancing Test (Teste de Balanceamento): Marketing Use of App Data

> **Fictitious scenario.** Drafted with AI assistance and to be reviewed by a lawyer or DPO before any real use (see [`ai-review-log.md`](ai-review-log.md)).

**Controller:** VitaClin (fictitious), for its own marketing data only | **Processing:** marketing wants to use app data for campaigns | **Version / date:** v1.0, 2026-12-15 | **Author:** Luiz Gustavo Costa e Silva

Legal reference: LGPD arts. 7, IX, 10, 11 and 39; GDPR art. 6(1)(f), recital 47, art. 28(10); Spanish LSSI art. 21 (commercial emails).

## 0. First question: whose data is it?

Marketing's request mixes three different kinds of data. The answer changes for each one, so the assessment is split.

| Scenario | Data | VitaClin's role | Can legitimate interest be used? |
|---|---|---|---|
| A | Patient data from the app (appointments, specialty, exams, messages) that the clinics put in the platform | **Processor.** The clinic is the controller. | **No.** VitaClin may use it only on the clinic's documented instructions (LGPD art. 39; GDPR art. 28(3)(a)). Using it for VitaClin's own marketing makes VitaClin a controller for a new purpose without a basis, and GDPR art. 28(10) treats a processor that decides the purposes as a controller. |
| B | Business contacts of clinic professionals and prospects (name, business email, clinic) that VitaClin collected itself | **Controller** | **Yes, with safeguards** (Brazil). In Spain, commercial email also needs prior consent, except for similar products or services of the same company offered to its existing customers, with a free and simple opt-out in every message (LSSI art. 21(2)). Ireland is close: opt-in with a soft opt-in for existing customers (S.I. 336/2011 reg. 13), see note 04. See section 3. |
| C | Patients as direct targets of VitaClin campaigns (for example health content inside the patient app) | Would be **controller**, with the clinics' agreement | **No.** Sensitive health data cannot rest on legitimate interest (LGPD art. 11 has no such basis). Needs consent or another valid basis and a clinic agreement. |

This LIA covers scenario B. Scenarios A and C are refused (see the conclusion).

## 1. Purpose test: is the interest legitimate? (scenario B)

| Question | Answer |
|---|---|
| What is the interest (controller or third party)? | VitaClin's commercial interest in telling clinic professionals about its product and in keeping its customers informed. |
| Is it lawful, specific and real (not speculative)? | Yes. Direct promotion of one's own products to business contacts is a recognised legitimate interest (LGPD art. 10, I: support and promotion of the controller's activities). The campaigns are specific: product news, webinars and security notices for clinics. |
| What benefit does it bring to the controller and to data subjects? | VitaClin gets leads and retention. Clinics get relevant information about a tool they use or may use. |

## 2. Necessity test: is the processing necessary? (scenario B)

| Question | Answer |
|---|---|
| Is the processing necessary to achieve the purpose? | Yes. Business email and name are needed to send business news. |
| Is there a less intrusive way to achieve it? | Contextual content on the website and in the product's own notices needs no personal data, but does not reach prospects. Targeting by clinic size or specialty is less intrusive than tracking each person. |
| Is only the minimum data used (data minimisation)? | Yes: name, business email, clinic, role. No health data, no personal-life data, no purchased lists, no tracking pixels that build a profile of the person without notice. |

## 3. Balancing test: do the data subject's rights prevail? (scenario B)

| Question | Answer |
|---|---|
| Would data subjects reasonably expect this processing? | Yes for existing clinic customers and for people who left their contact on a VitaClin form. No for people whose contact came from a list they never saw. Such lists are not used. |
| Categories of data and vulnerability of data subjects (children, patients) | Ordinary business contact data of adults acting in a professional role. No patients and no children are in this group. |
| Possible impact on data subjects | Low: an unwanted email. Higher if the person is profiled or if the email reveals that they are in a medical practice. |
| Safeguards (transparency, easy opt-out, pseudonymisation, retention limit) | Privacy notice at collection. Unsubscribe link in every message, honoured at once. Suppression list kept with the minimum data. Contact deleted after 24 months without interaction. No sensitive data. Right to object explained (LGPD art. 18, §2; GDPR art. 21). For Spanish recipients: opt-in consent (LSSI art. 21) unless the similar-product exception clearly applies; legitimate interest alone is not enough there. |

## Conclusion

- [x] **Scenario B:** legitimate interest **can** be used in Brazil, with the safeguards above. For Spain, collect consent for commercial emails.
- [x] **Scenario A:** legitimate interest **cannot** be used and VitaClin **must not** use clinic patient data for its own marketing. Alternative: none for VitaClin; the clinic may run its own campaigns as controller, and VitaClin may only provide a tool on the clinic's instruction.
- [x] **Scenario C:** legitimate interest **cannot** be used. Alternative basis: **specific, separate, opt-in consent** (LGPD art. 7, I and art. 11, I), non-health generic content only, no targeting based on health data, and a written agreement with each clinic. For children and adolescents LGPD art. 14 applies.

**Decision for marketing:** go ahead with scenario B now. Do not start A. Treat C as a new project with a DPIA and clinic agreements.

**Linked records:** ROPA row P-07; risk R-11 in the risk register.

**Review date:** 2027-06-15, or when marketing adds a new data source or channel.
