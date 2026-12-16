# Privacy & GRC Portfolio

Hands-on privacy (LGPD / GDPR), governance, risk and compliance (GRC) and DevSecOps work by **Luiz Gustavo Costa e Silva**, a Brazilian lawyer (OAB) and software developer focused on data protection, information security governance and compliance automation.

All exercises use **VitaClin**, a **fictitious** health-tech company (see [`00-company/`](00-company/)). Real client work appears only in [`05-case-studies/`](05-case-studies/), anonymised and published with the client's authorisation. No real personal data is stored in this repository.

## Four projects, 30 seconds each

All data is fictitious. Numbers come from the files linked in each project.

### 1. Joiner, mover and leaver access ([`iam-itgc-lab`](04-grc-engineering/iam-itgc-lab/))

1. **Problem:** people who left or changed jobs still had access, and some accounts had no owner.
2. **Decision:** reconcile 100% of accounts against the HR feed, with a same day limit for leavers.
3. **Evidence:** 24 exceptions from 9 checks on a Keycloak realm, each with an action, a due date and the process failure behind it; 0 after the fixes.
4. **Trade-off:** monthly sampling was the alternative; the whole population costs nothing extra when both sources are data.
5. **Failure found:** service and consultant accounts are not in the HR system, and one person logged in after leaving.
6. **Improvement:** an accountable owner (and an end date for consultants) on every such account, and a check for logins after the exit date.
7. **Residual risk:** an owner can leave or an end date be extended unnoticed; systems outside the identity provider are not covered.

### 2. Third party decision with evidence that disagrees ([`case-analytics-saas`](03-security-grc/tprm/case-analytics-saas/))

1. **Problem:** a vendor's answers said one thing and its audit report another, with a signature wanted this week.
2. **Decision:** approve with conditions for website and business contact data.
3. **Evidence:** four contradictions between questionnaire, report, architecture and sub-processor list.
4. **Trade-off:** refusing outright versus conditions that can be met before users are created.
5. **Failure found:** mid assessment the request changed to customer data, including patient data.
6. **Improvement:** clinic user data becomes "remediate first"; patient data is escalated with advice to refuse, because VitaClin is only the processor. No vendor control makes it lawful.
7. **Residual risk:** the liability cap for data breaches stays a business decision.

### 3. A control that looked perfect ([`control-monitoring`](04-grc-engineering/control-monitoring/))

1. **Problem:** the report said 100% of admin accounts had MFA, four weeks in a row.
2. **Decision:** check that the population is complete before computing any percentage.
3. **Evidence:** 12 accounts in the export against 18 in the directories; real compliance 77.8% rising to 94.4%.
4. **Trade-off:** reporting "not conclusive" is uncomfortable, but a green number would be false.
5. **Failure found:** the export read only the legacy directory.
6. **Improvement:** completeness check as a gate, and a review of the weeks already reported.
7. **Residual risk:** a directory nobody listed would still be invisible.

### 4. A GRC programme from zero ([`03-security-grc`](03-security-grc/))

1. **Problem:** a health company needs ISO/IEC 27001 for a hospital contract and has no policies or risk register.
2. **Decision:** gap analysis first, then risks from the gaps, then a test of a sample of controls.
3. **Evidence:** 93 controls assessed, 15 risks in four categories, a 10 control audit cycle with findings, 9 draft policies, a report to the board.
4. **Trade-off:** a few short policies that answer findings, instead of long templates.
5. **Failure found:** the audit showed no access review, optional MFA and no restore test.
6. **Improvement:** each finding has an owner, a date and a policy or plan that answers it.
7. **Residual risk:** no policy is approved and nothing is implemented; the after state is a plan.

## Contents

| Folder | Deliverables | Frameworks |
|---|---|---|
| [`00-company/`](00-company/) | Profile and scope of the fictitious company | |
| [`01-privacy/`](01-privacy/) | Record of processing (ROPA), legitimate interest assessment (LIA), DPIA / RIPD, data subject request procedure, legal notes, privacy notice and data processing agreement templates, LGPD x GDPR comparison | LGPD, GDPR, ANPD and AEPD guidance |
| [`02-incident/`](02-incident/) | Incident response plan, ANPD notification template, tabletop exercise | NIST SP 800-61, LGPD art. 48, GDPR arts. 33 and 34 |
| [`03-security-grc/`](03-security-grc/) | Gap analysis and Statement of Applicability, risk register, audit cycle, 9 draft policies, third party risk, board report, governance, exception register, framework crosswalk, continuity, awareness, ENS and NIS2 note | ISO/IEC 27001, 27002, 27701, 31000, 27005, NIST CSF 2.0 |
| [`04-grc-engineering/`](04-grc-engineering/) | Python evidence collector mapping automated checks to ISO/IEC 27002 controls, a KPI and KRI dashboard, an IAM and ITGC access review lab on Keycloak, and a control monitoring exercise | Compliance as code |
| [`05-case-studies/`](05-case-studies/) | Anonymised real engagements | |
| [`06-devsecops/`](06-devsecops/) | Secure software supply chain lab: secret scanning, SAST, dependency and image scanning, SBOM, keyless image signing, each stage mapped to ISO/IEC 27002 controls | NIST SSDF, ISO/IEC 27002, OWASP |
| [`07-ai-governance/`](07-ai-governance/) | Risk assessment of a proposed AI feature for telemedicine, with treatments and launch conditions | NIST AI RMF, ISO/IEC 42001 |

## How this was built

The documents and scripts were drafted with AI assistance. [`01-privacy/ai-review-log.md`](01-privacy/ai-review-log.md) records what was checked against public sources and what is still open. Policies are not approved, recovery targets are proposals, and nothing here was implemented in a real company.

## Related work

- **Raio-X** ([github.com/luizgustavocs/regtech](https://github.com/luizgustavocs/regtech)): passive website security scanner that maps technical findings (OWASP Top 10) to LGPD impact.

## Contact

- LinkedIn: [linkedin.com/in/luizgustavocs](https://www.linkedin.com/in/luizgustavocs)
- GitHub: [github.com/luizgustavocs](https://github.com/luizgustavocs)
