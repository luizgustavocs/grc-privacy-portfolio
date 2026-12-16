# Legal Note 04: Spain and Ireland, one GDPR and two sets of national rules

> **Portfolio exercise, not legal advice.** Fictitious company. Drafted with AI assistance and checked on 2026-12-16 against public pages (the Irish Statute Book, the Data Protection Commission, the HSE, the AEPD and law firm notes), not against the full primary texts. See [`../ai-review-log.md`](../ai-review-log.md), items 17 to 22.

## Question

VitaClin has a pilot with three clinics in Madrid. It is now looking at a possible second EU market, Ireland (no clients, no contract). Are the legal basis and the rules the same as in Spain, or only similar?

## Short answer

**The legal bases are the same and the national rules are similar.** Both countries apply the GDPR directly, so the article 6 bases, the article 9 conditions for health data, the data subject rights, the 72-hour breach notice to the authority, the DPIA and the processor rules do not change. The differences sit in the national laws that the GDPR leaves to each state, and in the sector rules. For VitaClin the points that change are the age for children's consent, medical record retention, the marketing and cookie rules, and the data protection officer duty.

## Comparison

| Topic | Spain | Ireland | Effect on VitaClin |
|---|---|---|---|
| National data protection law | LOPDGDD (Ley Orgánica 3/2018) | Data Protection Act 2018 | Cite the right law in each privacy notice |
| Authority | AEPD | Data Protection Commission (DPC) | Breach notices and DPIA consultations go to the authority of the clinic's country |
| Consent age for online services (GDPR art. 8) | 14 (LOPDGDD art. 7) | 16 (Data Protection Act 2018 s. 31) | Higher for Ireland. The age matters only where consent is the basis. Other bases do not use it |
| Health data basis | GDPR art. 9(2)(h) plus national health law (Ley 41/2002) | GDPR art. 9(2)(h) plus the Act's s. 52 (processing needs suitable and specific measures, and must be done by a person under a duty of confidentiality) | Same basis. The clinic is the controller. VitaClin's staff must be bound by confidentiality |
| Health research | LOPDGDD additional provisions | Health Research Regulations 2018 (S.I. 314/2018, amended in 2021) with extra consent rules | Not in scope. If VitaClin ever offers data for research, an Irish assessment is needed first |
| Medical record retention | Ley 41/2002 art. 17: at least 5 years from discharge; regions may require more | No general statutory period found. The HSE National Records Retention Policy sets periods for its own services, and for children the period runs to the 25th birthday | The retention schedule needs an Irish line set by each clinic's instruction and its own rules. Do not copy the Spanish figure |
| Marketing emails | LSSI art. 21: prior consent, exception for similar products to existing customers | S.I. 336/2011 reg. 13: opt-in, with a "soft opt-in" exception for existing customers (reg. 13(11)) | Very close. Scenario B in the LIA stays opt-in for both countries |
| Cookies | LSSI art. 22(2): information and consent, technical cookies exempt | S.I. 336/2011 reg. 5: prior consent | Same banner rule: no analytics before consent |
| Data protection officer | LOPDGDD art. 34 lists health centres that must keep patient records, so each Spanish clinic likely needs one | GDPR art. 37 only (public bodies, or large-scale regular monitoring or special category data) | VitaClin names one DPO for both. An Irish clinic's duty must be checked case by case |

## Same for both countries

- **International transfer from Brazil:** the Commission's adequacy decision covers the whole EU (see note 03), so the Irish case follows the same route. The contract with the clinic under GDPR art. 28 is still needed, and SCCs stay the fallback.
- **Roles:** the clinic is the controller and VitaClin the processor for patient data.
- **Incidents:** the processor tells the clinic without undue delay and the clinic notifies its authority within 72 hours (GDPR art. 33).
- **Rights requests:** the same GDPR deadlines (one month, extendable). Only the authority changes.

## Practical measures if Ireland goes ahead

1. Add Ireland to the legal requirements register with an owner and a review date.
2. Create Irish versions of the privacy notice for clinic users and website visitors (cite the Data Protection Act 2018 and S.I. 336/2011).
3. Set the children rule by country: 14 in Spain, 16 in Ireland. Recording of minors stays off in both until the guardian flow exists (note 02).
4. Ask each Irish clinic for its retention instruction in writing and add an Irish line to the retention schedule.
5. Confirm with an Irish lawyer whether each clinic needs a DPO. The question of an EU representative for VitaClin (GDPR art. 27, see note 03) is the same for both countries.
6. Update the ROPA rows P-01, P-03, P-07 and P-08 with the Irish references before the first contract.

## Open points to verify

- Exact wording of S.I. 336/2011 reg. 13(11): the sources checked did not list every condition of the soft opt-in.
- The adult retention figure in the HSE policy (not found in the sources checked) and whether a private clinic must follow it.
- Whether the 2021 amendment of the Health Research Regulations changed the explicit consent rule.
- The scope of LOPDGDD art. 34 for individual professionals and for pharmacies.
- Whether Irish rules on telemedicine or on the Medical Council add duties for recording consultations.
