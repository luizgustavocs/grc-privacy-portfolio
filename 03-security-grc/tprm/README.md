# Third-Party Risk Management (TPRM) for VitaClin (fictitious)

All suppliers and answers are fictitious and generic. They show the method, not the quality of any real supplier.

| File | What it is |
|---|---|
| [`tprm-register.xlsx`](tprm-register.xlsx) | Register of the 11 suppliers that process personal data, with tier, DPA status, region and next review; the weighted score of the video call provider; the method |
| [`vendor-assessment-video-provider.md`](vendor-assessment-video-provider.md) | Full assessment of the video call provider (Tier 1): questionnaire, evidence, score, gates, risks, decision and conditions |
| [`case-analytics-saas/`](case-analytics-saas/) | Judgement case: questionnaire and audit report that contradict each other, finding versus risk, four decision options, and a change of scope in the middle of the assessment |
| [`vendor-assessment-template.md`](vendor-assessment-template.md) | The blank questionnaire |

## Lifecycle

1. **Intake and tiering:** the business owner describes the service and the data; the CISO scores sensitivity, dependency and access and sets the tier.
2. **Due diligence:** the questionnaire in the template, with evidence requested by tier (Tier 1: independent report, security summary, sub-processor list; Tier 3: a signed DPA and a short check).
3. **Contract:** DPA checklist in [`../../01-privacy/templates/dpa-template.md`](../../01-privacy/templates/dpa-template.md); breach notice deadline, audit right, sub-processors, deletion.
4. **Decision:** approved, approved with conditions, or not approved, by the rules in the Method sheet. The score informs the decision; gates can block it.
5. **Monitoring:** review by tier, certificate dates, supplier incidents, changes of sub-processors.
6. **Exit:** return or deletion of data with a certificate, and access removal.

## Where this fits

- Control 5.19 to 5.23 of ISO/IEC 27002; audit finding F-07 (DPA gaps); risk R-04 in `../risk-register.xlsx`.
- Status: 1 of 11 suppliers assessed. The next ones by tier are the cloud provider and the identity provider (Tier 1), due 2027-03-31.
