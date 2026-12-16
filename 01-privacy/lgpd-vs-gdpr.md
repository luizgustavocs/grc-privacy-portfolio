# LGPD x GDPR: comparison

> Drafted with AI assistance on 2026-12-15 (see [`ai-review-log.md`](ai-review-log.md)). Every row cites the article. ANPD resolution numbers and deadlines marked "to verify" must be checked on the ANPD website before use.

| Topic | LGPD (Brazil) | GDPR (EU) | Practical impact for VitaClin |
|---|---|---|---|
| Territorial scope | Art. 3 | Art. 3 | VitaClin processes in Brazil, so LGPD applies. The Spanish clinics are in the EU, so GDPR applies to them and reaches VitaClin through the contract and the transfer clauses. |
| Legal bases | Art. 7 (10 bases) | Art. 6 (6 bases) | LGPD has an express health protection base (art. 7, VIII) and a credit protection base (art. 7, X); GDPR covers health care through art. 9(2)(h). Legitimate interest exists in both but needs a balancing test. |
| Sensitive data | Art. 11 | Art. 9 | Health data needs a base from art. 11 or art. 9. LGPD art. 11 has no legitimate interest base. Recording a consultation needs consent. |
| Children and adolescents | Art. 14 | Art. 8 | Brazil: best interest, guardian consent for children under 12. EU: age of consent 16 by default, 14 in Spain (LOPDGDD art. 7) and 16 in Ireland (Data Protection Act 2018 s. 31). See legal note 02. |
| Data subject rights | Art. 18 | Arts. 15 to 22 | The two lists of rights are close, so one procedure serves both. Differences are in the limits: for example, GDPR portability covers only data the person provided under consent or contract (art. 20). |
| Response deadline to data subjects | Art. 19: immediate simplified answer, or 15 days for a full declaration | Art. 12(3): 1 month, extendable by 2 months | Internal target 15 days for all requests (see `dsar-procedure.md`). |
| DPO / Encarregado | Art. 41 and ANPD Resolution 18/2024 | Arts. 37 to 39 | VitaClin names one DPO for both markets. EU rules require independence and no conflict of interest. |
| Record of processing | Art. 37 | Art. 30 | One ROPA covers both (`ropa-vitaclin.xlsx`). As processor, VitaClin also keeps a record for each clinic (GDPR art. 30(2)). |
| Impact assessment | Art. 38 (RIPD) | Art. 35 (DPIA) | The clinic is responsible; VitaClin helps. See `ripd-dpia-telemedicine.md`. |
| Security measures | Art. 46 | Art. 32 | Same duty: technical and organisational measures proportionate to the risk. Mapped to ISO/IEC 27002 in `03-security-grc/`. |
| Incident notification | Art. 48 and ANPD Resolution 15/2024 (3 business days from the controller's knowledge) | Arts. 33 and 34 (72 hours) | Processor must tell the controller without undue delay (GDPR art. 33(2)). The clinic notifies. See `02-incident/`. |
| International transfers | Arts. 33 to 36 and ANPD Resolution 19/2024 | Arts. 44 to 49 | Since January 2026 the EU has an adequacy decision for Brazil, so Spanish patient data processed in Brazil may need no extra tool inside its scope; keep the SCCs as fallback. See legal note 03. |
| Sanctions | Art. 52 (up to 2% of revenue in Brazil, capped at R$ 50 million per infraction) | Art. 83 (up to 4% of global turnover or 20 million euros) | Sanctions also reach clinics as controllers, which is why VitaClin's contract terms matter. |
| Supervisory authority | ANPD | National authorities (AEPD in Spain) | Two authorities may act in a cross-border incident. |
