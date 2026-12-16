# Security and privacy governance (VitaClin, fictitious)

> **Fictitious, proposed, not approved.** Who decides, and who owns what.

## Security and Risk Committee

| Item | Description |
|---|---|
| Chair | CEO |
| Members | CTO, CISO, DPO, HR lead, Support lead |
| Frequency | Monthly; extra meeting for a High or Critical incident |
| Decides | Risk acceptance above the appetite, policy approval, exceptions that leave a High risk, budget |
| Standing agenda | Indicators (dashboard), risk register changes, audit findings and due dates, incidents, supplier decisions, awareness results |
| Record | Minutes with decisions, owners and dates (evidence for ISO/IEC 27001 clause 9.3) |

## Data and system owners

The owner decides who gets access, sets the classification level and signs the access review. The custodian runs the system.

| System or data | Owner | Custodian | Classification |
|---|---|---|---|
| Electronic health records | Product lead (for the clinics, who are controllers) | CTO | Restricted health data |
| Telemedicine recordings | Product lead | CTO | Restricted health data |
| Clinic user accounts and logs | CTO | Infrastructure lead | Confidential |
| Billing | Finance lead | Finance | Confidential |
| Employee data | HR lead | HR | Confidential |
| Marketing leads | Marketing lead | Marketing | Confidential |
| Source code and secrets | CTO | Engineering | Confidential |
| Website | Marketing lead | Engineering | Public |

## Three lines

1. **First line:** the teams that run the systems own their risks and controls.
2. **Second line:** CISO and DPO set the rules, challenge and report.
3. **Third line:** internal audit, independent of both. In a company this size it is outsourced or done by someone who did not build the control; the audit cycle in `audit-cycle/` declares that limitation.
