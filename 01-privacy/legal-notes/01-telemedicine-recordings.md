# Legal Note 01: Can VitaClin offer recorded telemedicine consultations?

> **Portfolio exercise, not legal advice.** Fictitious company. Drafted with AI assistance; the author must review every citation (see [`../ai-review-log.md`](../ai-review-log.md)). Date: 2026-12-15.

## Question

VitaClin wants to let clinics record video consultations. Which legal basis applies, who decides, and how long may the recording be kept?

## Short answer

Yes, but only as an **opt-in feature**. The consultation itself rests on health protection. The **recording needs its own basis**, in practice **specific consent**, because care does not require it. VitaClin is the processor and the **clinic decides** the purpose and the retention. Default retention in the product: 30 days.

## Reasoning

1. **Roles.** The clinic is the controller of patient data; VitaClin is the processor (LGPD art. 5, VI and VII; GDPR art. 4). VitaClin may process only on the clinic's documented instructions (LGPD art. 39; GDPR art. 28(3)(a)).
2. **Basis for the consultation.** Health data is sensitive (LGPD art. 11; GDPR art. 9). The consultation falls under health protection by a health professional or service: LGPD art. 11, II, f; GDPR art. 9(2)(h), with professional secrecy (art. 9(3)).
3. **Basis for the recording.** The recording is not needed to give care. It serves the clinic's protection or training. A basis other than health protection is needed. Legitimate interest is not available for sensitive data in LGPD art. 11. The realistic basis is **consent**: LGPD art. 11, I (specific and highlighted) and GDPR art. 9(2)(a) (explicit). Consent is valid only if the patient can refuse **without losing care**.
4. **Retention.** Storage limitation applies (LGPD art. 6, III and art. 16; GDPR art. 5(1)(e)). If the clinic puts part of the content into the medical record, that part follows medical record retention law (Brazil: Lei 13.787/2018 art. 6, paper and digitised records may be eliminated only after a minimum of 20 years from the last entry, and not if another rule requires longer; Spain: Ley 41/2002 art. 17, at least 5 years from discharge of each care process, and regional rules may require more). The recording as a separate file has no such duty and should be deleted early.
5. **Professional rules.** Telemedicine in Brazil is also governed by the medical council rules (CFM Resolution 2.314/2022: art. 3 requires patient data and images in telemedicine records to be kept under the CFM and legal rules on custody, integrity and confidentiality, and consent may be given in writing or by recording the reading of the consent text; no rule on recording the consultation itself was found in the sources checked). The clinic must follow them; VitaClin should not promise compliance for the clinic.
6. **Impact assessment.** Sensitive data, large scale, vulnerable subjects and a new technology require a DPIA (LGPD art. 38; GDPR art. 35). See [`../ripd-dpia-telemedicine.md`](../ripd-dpia-telemedicine.md).

## Practical measures in the product and the contract

- Recording off by default; the patient clicks to agree after a clear notice; the refusal does not change the care.
- Default deletion after 30 days; longer only if the clinic instructs in writing.
- No use for marketing, product analytics or AI training; AI transcription needs a new DPIA.
- Clinic DPA states the roles, the instructions, the sub-processors and the notice deadline for incidents.

## Open points to verify

- Whether any CFM rule beyond art. 3 and the consent rules governs recording the consultation; read the resolution text.
- Exact retention duties for the medical record in each country and for each clinic type.
- Whether a Spanish clinic needs a regional rule on audio and video recording of patients.
