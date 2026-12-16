# Case: analytics SaaS. Decision memo

> **Fictitious.** Draft by the portfolio author, not approved. Evidence: [`evidence-pack.md`](evidence-pack.md). Scale: probability and impact 1 to 5; High 15 or more, Medium 8 to 14, Low 7 or less.

## 1. Where the evidence does not agree

| Claim | What contradicts it | What I would do |
|---|---|---|
| All data encrypted at rest (E1 Q1) | Two reporting databases unencrypted for a quarter (E2) | Trust the auditor over the questionnaire; ask for proof of the fix |
| Customer-managed keys (E1 Q1) | Not in the system description (E2) | Ask for the configuration and the report page; treat as unproven |
| Three sub-processors (E1 Q3) | Four on the website, one an AI service abroad (E4) | Require a written, current list and an objection right |
| Region chosen by the customer (E1 Q4) | Nightly copy runs in the default region (E3) | Ask where the copies are; require region lock for copies |

A questionnaire that is wrong on one point lowers my trust in the rest of it.

## 2. Finding is not risk

| Finding (what was observed) | Risk (what it can do to the business) |
|---|---|
| Reporting databases had no encryption for a quarter | Exposure of personal data from a copy, leading to sanctions under LGPD or GDPR, notice to data subjects and loss of clinic clients |
| Undeclared AI sub-processor | Personal data sent abroad with no transfer tool and possibly used by a model, breaking the contract with clinics |
| Liability capped at 3 months of fees | VitaClin pays most of the cost of an incident caused by the vendor |

## 3. The four options

| Option | When it fits |
|---|---|
| **Approve** | Evidence agrees, no open exception that matters, contract acceptable |
| **Approve with conditions** | Gaps can be covered by controls that VitaClin or the vendor can put in place before or shortly after signature |
| **Remediate first** | A gap touches the data in scope and must be fixed and shown before signature |
| **Escalate** | The risk is above the appetite, or the decision is not the analyst's to make (lawfulness, strategy) |

## 4. Recommendation for the request as made (website events, business contacts)

**Inherent risk:** probability 3, impact 3 = 9 (Medium). VitaClin is the controller of this data.
**Residual with conditions:** 2 x 3 = 6 (Low).

**Recommendation: Approve with conditions.**

1. SSO with MFA configured by VitaClin before any user is created (the report makes this the customer's duty).
2. Written sub-processor list, AI service switched off, and a right to object to changes with 30 days notice.
3. Written proof that the reporting databases are encrypted now.
4. Data processing agreement with a breach notice to VitaClin within 24 hours.
5. Liability: separate, higher cap for data protection breaches, or a written acceptance of the gap by the CEO.

## 5. The scope changes

Mid assessment, Marketing says it now wants to send **identified customer data from the product** to build audiences. "Customer data" turns out to mean two different things, and the answer differs.

### 5.1 Clinic users (name, email, role, usage). VitaClin is the controller

**Inherent risk:** 3 x 4 = 12 (Medium, near High). **Recommendation: Remediate first.** Signature waits for: encryption proof and key model, region lock for copies, sub-processor list fixed, the contract clauses above, and a new balancing test (`../../../01-privacy/lia-marketing-balancing-test.md`).

### 5.2 Patient app data

**Inherent risk:** 4 x 5 = 20 (High). **Recommendation: Escalate, with advice to refuse.**

This is not mainly a security question. For patient data VitaClin is the **processor**: it acts only on the clinic's instructions, and marketing for VitaClin is not one (privacy policy, statement 7; LIA scenario A). No control at the vendor makes this lawful. The CISO and the DPO decide; the analyst does not. Even with a perfect SOC 2 report the answer would be the same.

## 6. What I would tell the board

"We can start measuring our campaigns with this tool, on website and business contact data, once five conditions are met. We should not send patient information to it: it belongs to our clinics, we have no permission to use it for our marketing, and doing so could cost us those clients. Separately, the vendor's own answers did not match its audit report, so we are asking for proof rather than promises."

## 7. What would change the recommendation

A newer report with no encryption exception and customer-managed keys described; a signed list without the AI service; or, for clinic users only, the completed remediation. Nothing changes 5.2 short of a different legal relationship with the clinics, which is a business decision with its own assessment.

## 8. Limits

One fictitious case. No real report, questionnaire or contract was used. The vendor is a candidate, so it is not in the supplier register until approved.
