# Internal Audit Plan: Information Security Controls (VitaClin, fictitious)

> **Simulation.** VitaClin does not exist. This plan, the results and the report show how an internal audit cycle works. All results are scenario assumptions written by the portfolio author.

## 1. Objective

Check whether 10 selected controls are well designed and work in practice, give management an honest view before the ISO/IEC 27001 certification audit, and agree actions with owners and dates.

## 2. Scope and period

- **Organisation:** VitaClin, health-tech SaaS (see `00-company/vitaclin-profile.md`).
- **Controls:** 10 controls of ISO/IEC 27002:2022 (Annex A of ISO/IEC 27001:2022).
- **Period tested:** 2026-09-01 to 2026-11-30.
- **Out of scope:** physical controls (inherited from the cloud provider), outsourced development, and the 73 other applicable controls.

## 3. Criteria

ISO/IEC 27001:2022 (clause 9.2 for internal audit), ISO/IEC 27002:2022 control guidance, LGPD, GDPR, the client's contract, and VitaClin's own procedures where they exist. The method follows the principles of ISO 19011: evidence-based approach, risk-based approach, integrity and confidentiality.

## 4. How the 10 controls were chosen

Risk-based: controls linked to the highest inherent risks in `risk-register.xlsx`, plus a mix of themes (organizational, people, technological). Where no control exists, a substitute test measures the effect on the risk.

| Test | Control | Why selected | Linked risks |
|---|---|---|---|
| T-01 | 5.18 Access rights | R-01 is among the highest risks; access review is absent in the gap analysis | R-01 |
| T-02 | 6.5 Responsibilities after termination or change of employment | Insider risk R-08; tests a control that exists on paper | R-08 |
| T-03 | 8.5 Secure authentication | Main cause of R-01; MFA is optional for clinic users | R-01 |
| T-04 | 8.13 Information backup | Ransomware and recovery (R-02, R-03); the gap analysis rated it Implemented before this audit | R-03, R-02 |
| T-05 | 8.15 Logging | Accountability for access to health records (R-01) | R-01 |
| T-06 | 8.8 Management of technical vulnerabilities | Evidence is partly automated in 06-devsecops; tests whether it works | R-09 |
| T-07 | 8.32 Change management | Pipeline control the evidence collector already checks | R-09 |
| T-08 | 5.20 Addressing information security within supplier agreements | Processor duty under LGPD art. 39 and GDPR art. 28 (R-04) | R-04 |
| T-09 | 5.24 Information security incident management planning and preparation | Breach notification deadlines (R-07) | R-07 |
| T-10 | 6.3 Information security awareness, education and training | Phishing leads to credential theft and ransomware | R-01, R-02, R-10 |

## 5. Method

1. **Test of design:** read the procedure or setting, interview the owner and decide if the control would prevent or detect the risk if it ran as written.
2. **Test of effectiveness:** inspect evidence for a sample from the population over the period tested, and record exceptions. Where no control exists, run a substitute test to measure the effect.
3. **Sampling:** simplified rule: population up to 10, test all; 11 to 50, test 8; 51 to 250, test 15; over 250, test 25. Automated exports are tested in full where possible.
4. **Conclusion per control:** design result and effectiveness result, then a finding with a rating when a criterion is not met.

**Rating scale:** Major nonconformity (control absent or failing in a way that exposes health data or a legal duty); Minor nonconformity (control exists but is incomplete or fails in some cases); Opportunity for improvement (no failure, a better way exists).

## 6. Follow-up cycle

Owner and due date for each finding. Retest after the due date with a new sample from the period after the fix. A finding is closed only when the retest passes. Major nonconformities are retested before any certification audit.

## 7. Independence and limits

In this exercise the same person wrote the gap analysis, the risk register and this audit. In a real organisation this is a self-review threat: the internal audit should be done by someone independent of the work audited. Sample sizes are simplified and are not a statistical sample. Evidence is simulated.

## 8. Deliverables

`audit-workpapers.xlsx` (plan, results, findings, retest), `audit-report.md` (conclusions for management).
