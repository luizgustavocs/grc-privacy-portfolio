# Case: analytics SaaS. Evidence received

> **Fictitious vendor ("Vendor A"), fictitious evidence.** Built to practise judgement on evidence that does not agree with itself. The questions are written for this exercise in the style of industry questionnaires (SIG, CAIQ); they are not copied from them.

## The request

Marketing asks to sign Vendor A **this week** to measure campaign results. Stated data: website events and business contact data of prospects.

## E1. Vendor questionnaire (self declared, dated 2026-11-20)

| # | Question | Vendor answer |
|---|---|---|
| Q1 | Is all customer data encrypted at rest? | "Yes. All data is encrypted at rest with customer-managed keys." |
| Q2 | Do staff access customer data with MFA? | "Yes, always." |
| Q3 | List the sub-processors. | Cloud provider, email service, support desk |
| Q4 | Where is data stored? | "In the region chosen by the customer." |
| Q5 | How fast do you notify a breach? | "Without undue delay." |

## E2. SOC 2 Type 2 report, period 2025-10-01 to 2026-09-30 (extract)

- Opinion: unqualified, with exceptions.
- **Exception 1:** two secondary databases used for reporting had no encryption at rest from April to June 2026. Fixed in July 2026. Management response: "No evidence of unauthorised access."
- **Exception 2:** one quarterly access review was done 6 weeks late.
- Complementary user entity controls: the customer must configure SSO and manage its own users.
- Customer-managed keys are **not** mentioned in the system description.

## E3. Architecture summary

Events are collected by a script on the customer site, stored in a primary database and copied every night to the reporting databases. The copy job runs in the vendor's default region.

## E4. Sub-processor list (from the vendor website, 2026-12-01)

Cloud provider, email service, support desk, and an **AI summarisation service in a third country**.

## E5. Contract terms offered

Liability capped at 3 months of fees, **with no separate cap for data protection breaches**. No audit right. Sub-processors may change with 10 days notice by website update.
