# Legal Note 03: Moving data between Brazil and Spain (Madrid pilot)

> **Portfolio exercise, not legal advice.** Fictitious company. Drafted with AI assistance; the author must review every citation and check the current status of adequacy and clauses (see [`../ai-review-log.md`](../ai-review-log.md)). Date: 2026-12-15.

## Question

Three Madrid clinics will use VitaClin. Their patient data is processed in Brazil (São Paulo) and backed up in an EU region. What does GDPR require, and what does LGPD add?

## Short answer

Spanish clinics are the controllers and VitaClin (Brazil) is the **processor**. Sending EU patient data to a processor in Brazil is a **transfer to a third country** (GDPR chapter V). Since January 2026 an **adequacy decision** covers Brazil (art. 45; checked on 2026-12-16 in public sources; confirm the decision number, scope and conditions in the Official Journal). If the processing is inside its scope, the transfer needs no further chapter V tool. If the scope is unclear, or a flow falls outside it (for example an onward transfer by a sub-processor), fall back on the **EU standard contractual clauses**, module 2 (controller to processor), plus a **transfer impact assessment** and supplementary measures. The EU backup region is not a transfer by itself, but the access that VitaClin staff in Brazil have to it is.

## Reasoning

1. **GDPR scope.** The Spanish clinics are established in the EU, so GDPR applies to their processing (art. 3(1)). VitaClin is bound through the clinic contract (art. 28) and the transfer clauses.
2. **Transfer tool.** Arts. 44 to 49: adequacy decision (art. 45) or appropriate safeguards such as SCCs (art. 46(2)(c)). Where adequacy does not cover a flow, sign the SCCs (Commission Decision 2021/914), module 2, and document a transfer impact assessment (Schrems II). Per public sources, the European Commission adopted an adequacy decision for Brazil in January 2026 (checked on 2026-12-16 in public sources; confirm the decision number, scope and conditions in the Official Journal). The article 28 contract with each clinic is still needed.
3. **Art. 28 contract.** The clinic DPA must contain the art. 28(3) content (see `templates/dpa-template.md`): instructions, confidentiality, security, sub-processors, assistance, breach notice, return and deletion, audit.
4. **Health data.** Art. 9 applies. The EU rules for health data in Spain also include national law (LOPDGDD and the patient autonomy law Ley 41/2002); the clinic is responsible, but VitaClin must support them.
5. **Representative.** If VitaClin targets EU clinics directly, GDPR art. 3(2) and art. 27 (EU representative) may apply to VitaClin. Decide and document (risk R-06).
6. **Sub-processors.** The video provider and cloud provider must be authorised by each clinic and bound by the same duties (art. 28(2) and (4)); transfers further down need their own tool.
7. **LGPD side.** VitaClin as controller of its own data (employees, leads, clinic users) transferring to another country uses LGPD arts. 33 to 36 and the ANPD regulation on international transfers and standard clauses (Resolution CD/ANPD 19/2024 of 23 August 2024, which approves the transfer regulation and the standard clauses). Patient data of Brazilian clinics stays in Brazil unless a clinic instructs otherwise.
8. **Incidents.** A breach affecting Spanish patients triggers VitaClin's duty to tell the clinic without undue delay (art. 33(2)); the clinic notifies the AEPD within 72 hours (art. 33(1)). The ANPD rules (3 business days from the controller's knowledge that the incident affected personal data, Resolution CD/ANPD 15/2024; a specific law may set a different deadline) run in parallel for Brazilian data.

## Practical measures

- Article 28 contract signed with each Spanish clinic, with the annexes (data, security, sub-processors) filled. SCCs module 2 stay as the fallback if adequacy does not cover a flow.
- Transfer impact assessment: document Brazil's legal regime on public authority access and the technical measures (encryption with keys held in the EU region, access controls).
- Keep Spanish data in the EU region where possible; restrict Brazilian staff access to what support needs, with a ticket reason.
- Decide the EU representative question; write the decision in the legal requirements register.
- Update the privacy notice for Spanish users and the ROPA (rows P-01 and P-03).

## Open points to verify

- For a second EU market (Ireland), the same route applies; see note 04.
- Number, scope and conditions of the EU adequacy decision for Brazil (January 2026) and of the ANPD's reciprocal recognition of the EU; read both in the primary text.
- Current SCC wording and the AEPD's expectations for impact assessments.
- Whether the Spanish clinics are in a regime that needs ENS compliance for public health customers.
