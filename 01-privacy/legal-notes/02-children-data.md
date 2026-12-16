# Legal Note 02: Children and adolescents in the VitaClin telemedicine module

> **Portfolio exercise, not legal advice.** Fictitious company. Drafted with AI assistance; the author must review every citation (see [`../ai-review-log.md`](../ai-review-log.md)). Date: 2026-12-15.

## Question

Patients include children. What does the law require before VitaClin records or processes a child's consultation in Brazil and in Spain?

## Short answer

Treat children's data as the **highest-care category**. Brazil does not set one age of digital consent: LGPD art. 14 requires processing in the **child's best interest** and, for **children** (under 12), specific and highlighted consent from at least one parent or guardian where consent is the basis. The ANPD has stated that the other legal bases of arts. 7 and 11 can also be used if the best interest prevails. Spain sets 14 as the age from which a minor may consent in the information society (LOPDGDD art. 7); Ireland sets 16 (Data Protection Act 2018 s. 31), see note 04. For the telemedicine module, recording of minors stays **off** until a tested guardian flow exists.

## Reasoning

1. **Brazil.** LGPD art. 14: processing of children's and adolescents' data must be done in their best interest. Art. 14, §1: for children, consent by a parent or legal guardian. Art. 14, §6: information must be clear and adapted to the age. ECA defines a child as under 12 and an adolescent as 12 to 17. The ANPD's Statement CD/ANPD 1/2023 of 22 May 2023, which rejects the reading that only parental consent works and the reading that children's data is only for art. 11, allows arts. 7 and 11 bases if the best interest is respected.
2. **The care itself.** A medical consultation of a minor rests on health protection (LGPD art. 11, II, f; GDPR art. 9(2)(h)), with the guardian's participation as the law of capacity requires. Consent is not the basis for care.
3. **The recording.** It is optional and not needed for care, so consent is the basis. For a child under 12 in Brazil that means the guardian's specific and highlighted consent. For an adolescent, the clinic must check the best interest and involve the guardian. In Spain: from 14 the minor can consent for information society services (LOPDGDD art. 7); whether that covers consent to a **medical recording** is doubtful, so require the guardian until a lawyer confirms. GDPR art. 8 sets 16 by default.
4. **Transparency.** The notice must be written in a way a child or guardian can understand (LGPD art. 14, §6; GDPR art. 12(1)).
5. **Marketing.** Never target children (see [`../lia-marketing-balancing-test.md`](../lia-marketing-balancing-test.md)).
6. **Retention.** Same as adults: shortest necessary; the clinic decides medical record retention.

## Practical measures

- Identify the guardian on the call and record the consent separately, with the date and the version of the notice.
- Recording of minors disabled in the product until the guardian flow passes testing (condition 8 in the DPIA).
- Plain-language notice for guardians and a short version for adolescents.
- Do not use children's recordings for any other purpose.

## Open points to verify

- Current wording of the ANPD statement on legal bases for children's data.
- Whether Spanish law lets a 14-year-old consent to a recording of a medical act without a guardian.
- Medical council rules on minors' consultations by video.
