# ENS and NIS2: do they apply to VitaClin?

> **Fictitious company, portfolio exercise, not legal advice.** Drafted with AI assistance on 2026-12-16 from public secondary sources (law firm notes, the European Commission pages, the Spanish BOE index). The primary texts were not read in full. Open points are listed at the end and in `../01-privacy/ai-review-log.md` (items 23 to 26).

| Item | Value |
|---|---|
| Question | Must VitaClin (Brazil, 60 employees, health SaaS, pilot with 3 clinics in Madrid) meet the Spanish National Security Scheme (ENS) or the NIS2 Directive? |
| Answer in one line | **Not directly today, on the facts we have. Probably indirectly, through large hospital clients, and the NIS2 position depends on two open legal questions.** |
| Status | Draft v0.1, not approved |
| Closes | Gap analysis 5.31 ("NIS2 applicability not assessed") as an assessment, not as a conclusion |

## 1. ENS (Real Decreto 311/2022)

| Question | Answer |
|---|---|
| Who is covered | The Spanish public sector, and, per secondary sources, private companies that provide services or solutions to public bodies for their administrative powers (confirm the exact article in the BOE) |
| The three pilot clinics | Private clinics in Madrid (the scenario says "small clinics"), so **ENS does not apply to them** |
| When it would reach VitaClin | If VitaClin sells to a **public** health body (for example a regional health service). The tender documents would then require ENS conformity, usually a category and a certificate for the service |
| What to do now | Nothing to certify. Keep the ISO/IEC 27001 plan: its controls cover most ENS measures, but ENS has its own categories and certification route. Map the gap before any public tender |

## 2. NIS2 (Directive (EU) 2022/2555)

| Question | Answer |
|---|---|
| Health sector | Annex I lists specific entity types (healthcare providers, EU reference laboratories, some manufacturers). **A SaaS vendor to clinics is not in the health list.** |
| Size | Health entities need at least medium size (50 or more employees, or more than 10 million euros turnover) to be in scope. The three pilot clinics are small, so they are **likely out of scope**. A large hospital client would be in scope |
| VitaClin as a digital provider | **Open question.** Annex I also covers cloud computing providers and ICT managed service providers. Whether a health SaaS counts as a cloud computing service is debated. If it does, VitaClin (60 employees, so at least medium) could be in scope, and a non-EU provider would need an EU representative. A lawyer must decide |
| Indirect effect | A hospital in scope must manage supply chain risk and will send its suppliers security clauses (incident notice, audits, minimum controls). This is the case the scenario already expects (a large client asking for ISO/IEC 27001) |
| Transposition status | Spain: the draft Law on Cybersecurity Coordination and Governance (Council of Ministers, January 2025) was still not enacted in the latest sources. Ireland: the National Cyber Security Bill 2026 was published in 2026 and the Commission referred Ireland to the EU Court of Justice in July 2026. Check the BOE and the Oireachtas site before relying on either |

## 3. What VitaClin should do

1. Add both rules to the legal requirements register with status "assessed, not applicable today, watch" (owner: DPO, review every 6 months and on any public tender or hospital contract).
2. Ask counsel one written question: is a health SaaS a "cloud computing service provider" under NIS2 article 6 and Annex I, and does the EU representative rule apply?
3. Use ISO/IEC 27001 as the common base. NIS2 article 21 measures (risk analysis, incident handling, business continuity, supply chain security, access control, MFA) overlap the existing plan: policies, TPRM, `continuity/` and the incident plan.
4. Align the incident plan with the NIS2 clock (early warning in 24 hours, notification in 72 hours, final report in one month) as a design target if a hospital contract asks for it. This is not a current duty.
5. Re-run this note when Spain or Ireland enact their laws.

## 4. Open points

- Exact scope of ENS article 2 for private suppliers.
- Whether a health SaaS is a cloud computing service under NIS2, and the EU representative duty (article 26).
- Current status of the Spanish and Irish laws, and the competent authority for health.
- Whether the Madrid clinics are really private and below the NIS2 medium threshold.
