# AI Review Log

This file records how AI was used to draft privacy documents in this repository and what a human must check. It exists because AI drafts are fast and often wrong in the details that matter to lawyers: article numbers, resolution numbers, deadlines and the current status of rules.

**Rule:** no document here is final until the author has checked each item below against the primary source (the law, the regulation, the authority's website) and written the result in the last two columns.

## Documents drafted with AI assistance (2026-12-15)

| Document | What the AI drafted | What the author must do |
|---|---|---|
| `ropa-vitaclin.xlsx` | The 12 rows, legal bases, retention periods | Check each basis and retention against current law |
| `ripd-dpia-telemedicine.md` | Structure, 8 risks, scores, measures, conditions | Review the scores, the conditions and the DPO opinion; adapt to a real clinic if used |
| `lia-marketing-balancing-test.md` | The three-scenario split and the balancing test | Check LGPD art. 10 and the Spanish LSSI rule |
| `dsar-procedure.md` | Workflow, internal deadlines, templates | Check art. 19 LGPD, art. 12 GDPR and the ANPD rules on deadlines |
| `lgpd-vs-gdpr.md` | The comparison table | Verify each article and the "to verify" items |
| `legal-notes/01` to `04` | Questions, reasoning and measures | Review the whole reasoning; they are not legal advice |
| `07-ai-governance/ai-risk-assessment-consultation-summary.md` | Risks, scores, conditions and the framework mapping | Review the scores and check the framework references |

## Items the AI flagged as uncertain (to verify against the primary source)

| # | Item | Where it appears | Why it is uncertain | Verified? | Result |
|---|---|---|---|---|---|
| 1 | ANPD Resolution 15/2024 sets 3 business days for incident notice | `lgpd-vs-gdpr.md`, note 03 | Resolution number and deadline written from memory | Checked | Confirmed: 3 business days from the controller's knowledge that the incident affected personal data, unless a specific law sets another deadline; 20 business days to complement; incident register kept 5 years. Sources disagree on whether the 3 days also bind the notice to data subjects: read art. 6 and 9 of the text. Doubled for small agents. Wording in the documents fixed. |
| 2 | ANPD Resolution 19/2024 on international transfers and standard clauses | `lgpd-vs-gdpr.md`, note 03 | Resolution number written from memory | Checked | Confirmed: Resolution CD/ANPD 19/2024 of 23 August 2024 approves the international transfer regulation and standard clauses (Annex II). 12 months to adopt them in contracts, so the deadline passed in August 2025. Wording fixed. |
| 3 | ANPD Resolution 18/2024 on the DPO | `lgpd-vs-gdpr.md` | Resolution number written from memory | Checked | Confirmed: Resolution CD/ANPD 18/2024 of 16 July 2024 on the DPO. No change needed. |
| 4 | ANPD Statement 1/2023 on legal bases for children's data | note 02 | Number and wording written from memory | Checked | Confirmed: Statement CD/ANPD 1/2023 of 22 May 2023. Arts. 7 and 11 bases may be used for children and adolescents if the best interest is respected. Wording fixed. |
| 5 | Current EU adequacy status for Brazil | note 03, risk R-06 | Not verified; the documents deliberately do not claim a status | Checked (wrong before) | The documents said to treat adequacy as unknown. The Commission adopted an adequacy decision for Brazil in January 2026 and the ANPD recognised the EU in return (numbers reported by secondary sources: Implementing Decision (EU) 2026/179 and Resolution CD/ANPD 32/2026; confirm them). Note 03, DPIA, ROPA P-01 and P-03, R-06 and the lgpd-vs-gdpr row updated, with SCCs kept as fallback. |
| 6 | LOPDGDD art. 7: age 14 in Spain | note 02, `lgpd-vs-gdpr.md` | Written from memory | Checked | Confirmed: LOPDGDD art. 7, age 14 for consent. No change needed. |
| 7 | LSSI art. 21 and 22 (commercial emails, cookies) | LIA, ROPA P-07 and P-08 | Written from memory; exceptions are subtle | Checked | Art. 21: commercial emails need prior request, except same company, similar products, contact data lawfully obtained, opt-out in every message. Art. 22.2: cookies need information and consent, technical cookies exempt (AEPD guide of 2019). LIA wording made more exact. Cookie guide may have been updated since: check. |
| 8 | Lei 13.787/2018 (20-year medical record retention) and Ley 41/2002 art. 17 (5 years) | note 01, ROPA | Written from memory; scope differs by record type | Checked | Brazil: Lei 13.787/2018 art. 6 allows elimination only after a minimum of 20 years from the last entry; it is not a duty to delete; longer if another rule requires. Spain: Ley 41/2002 art. 17, at least 5 years from discharge of each process; regions may require more. Note 01 fixed. |
| 9 | CFM Resolution 2.314/2022 on telemedicine and recording | note 01 | Content on recording not verified | Checked, open | The resolution exists (20 April 2022). Art. 3 on custody of data and images and the consent rules were found. No rule on recording the consultation was found, so the question stays open. Note 01 rewritten. |
| 10 | LGPD art. 52 fine cap (R$ 50 million per infraction) | `lgpd-vs-gdpr.md` | Written from the template; check the text | Checked | Confirmed by the ANPD FAQ: simple fine up to 2% of revenue in Brazil, capped at R$ 50 million per infraction. A bill to remove the phrase 'per infraction' was reported in 2021, not checked. |
| 11 | Marco Civil art. 15 (6 months of access logs) | ROPA P-05 | Written from memory | Checked | Confirmed: art. 15 requires application providers (legal entities acting professionally for economic ends) to keep access logs 6 months. VitaClin's 12 months is above the minimum. No change needed. |
| 12 | Tax and limitation periods ("5 years") in ROPA rows | `ropa-vitaclin.xlsx` | Marked "to be confirmed" in the file | Pending | |
| 13 | ISO/IEC 42001:2023 clause 6.1.4 and the Annex A objective numbers (A.2 to A.10) | `07-ai-governance/` | Numbering written from memory | Partly | Clause 6.1.4 confirmed. Annex A numbers A.2, A.5, A.6, A.8 and A.10 matched; A.3, A.4, A.7 and A.9 could not be checked (standard is paywalled). Limits section of the assessment updated. |
| 14 | NIST AI RMF 1.0 functions, and the seven trustworthy characteristics | `07-ai-governance/` | Written from memory; no subcategory IDs used on purpose | Checked | The seven characteristics match NIST. A revision of the AI RMF is in progress: check the current version. |
| 15 | Classification of the feature as medical device software (ANVISA) or high-risk AI (EU AI Act and MDR) | `07-ai-governance/` | Left open as condition C7; no conclusion drawn | Facts added, open | ANVISA RDC 657/2022 and the EU AI Act dates added as context in section 7 of the assessment. Classification is not decided and stays with condition C7. |
| 16 | Status of the Brazilian AI bill (PL 2338/2023) | not cited | Deliberately not cited because the status is unknown to the drafter | Checked | Status found: Senate approved in December 2024; in the Chamber of Deputies with no plenary vote in the latest report (August 2026). Added as context in section 7. |
| 17 | Irish consent age 16 (Data Protection Act 2018 s. 31) | note 04, note 02 | Added 2026-12-16 | Checked | Confirmed on the Irish Statute Book: s. 31 sets 16. The Act had a review clause, so check the current age |
| 18 | Irish marketing and cookie rules (S.I. 336/2011 regs. 13 and 5) | note 04, LIA | Added 2026-12-16 | Checked, open | Opt-in and soft opt-in confirmed by the DPC. The full list of soft opt-in conditions was not seen: read reg. 13(11) |
| 19 | Irish health data rules (Act s. 52 and 36, Health Research Regulations 2018) | note 04 | Added 2026-12-16 | Checked, open | Framework confirmed. The explicit consent rule may have been changed by the 2021 amendment: read S.I. 314/2018 as amended |
| 20 | Irish medical record retention | note 04 | Added 2026-12-16 | Open | HSE policy (effective 1 December 2025) exists and children's records run to the 25th birthday per secondary sources. Adult period not found. Written to say no general statutory period was found: verify |
| 21 | LOPDGDD art. 34, DPO duty for health centres | note 04 | Added 2026-12-16 | Checked (secondary) | Consultancy sources agree on health centres that must keep patient records. Not read in the BOE |
| 22 | Same adequacy decision applies to Ireland | note 04 | Inferred: adequacy is an EU-wide decision | Checked | Follows from item 5; confirm scope in the Official Journal |
| 23 | ENS (Real Decreto 311/2022) scope, including private suppliers to public bodies | `03-security-grc/ens-nis2-applicability.md` | Added 2026-12-16 | Checked, open | Public sector scope and the supplier duty confirmed only in outline. Exact article for private suppliers not read in the BOE |
| 24 | NIS2 health sector list, medium size threshold (50 employees or 10 million euros) | same | Added 2026-12-16 | Checked (secondary) | Confirmed by commentary. Not read in the directive |
| 25 | Whether a health SaaS is a cloud computing service under NIS2, and the EU representative rule (art. 26); NIS2 reporting clock 24 h, 72 h, one month (art. 23) | same | Written from memory, not found in the sources | Open | Left as a question for counsel; check articles 6, 23 and 26 |
| 26 | Status of NIS2 laws in Spain (draft law, January 2025) and Ireland (National Cyber Security Bill 2026) | same | Added 2026-12-16 | Checked (secondary) | Spain not enacted in the latest sources; Ireland bill published and Commission referral in July 2026. One source dated the Irish bill 11 December 2026 and a second was not found: check |
| 27 | Framework crosswalk: NIST CSF 2.0, ISO/IEC 27001 and 27002, LGPD articles, PCI DSS 4.0 requirement numbers; NIST SP 800-63B direction cited in the password policy | `03-security-grc/framework-crosswalk.md`, password policy | Written from memory | Open | Treat as indicative until checked against the official texts |

## How this check was done (2026-12-16)

Items 1 to 11 and 13 to 16 were checked by web search against public pages: government sites, the ANPD and AEPD, and law firm notes. **The primary texts were not read in full**, so "Checked" means the sources agree with the document, not that the author has read the law. Item 12 (tax and limitation periods) was not checked and stays pending. Item 5 shows the risk of working from memory: the document was out of date.

## How to update this log

1. Read the primary source, not a summary.
2. Write "Yes" in Verified? and the correct text in Result. If the AI was wrong, say what was wrong and fix the document.
3. Keep the wrong version out of the file, and keep this table as the record of the correction.
4. Add a row for every new AI-assisted draft.
