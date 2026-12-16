# Incident Response Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-16 |
| Owner | CISO with the DPO |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.24 to 5.28, 6.8; LGPD art. 48; GDPR arts. 33 and 34 |

## Purpose and scope

State the duties and deadlines. The steps are in the [incident response plan](../../02-incident/incident-response-plan.md). Scope: any event that affects the confidentiality, integrity or availability of information, including at suppliers.

## Policy statements

1. Anyone who suspects an incident reports it **within 1 hour** to the security channel. Reporting in good faith is never punished.
2. Every report is logged with the time VitaClin became aware of it, because legal clocks start there.
3. The incident manager classifies severity (Low, Medium, High, Critical) within 4 hours.
4. Evidence is preserved before systems are changed, with a chain of custody.
5. **Notification:** as processor, VitaClin tells the affected clinic **within 24 hours** of awareness. As controller, it follows the legal deadlines (3 business days under ANPD Resolution 15/2024; 72 hours under GDPR art. 33). The DPO decides and records the reasoning, including when no notice is sent.
6. Suppliers must notify VitaClin within 24 hours.
7. High and Critical incidents have a written lessons learned report within 10 working days, with owners and dates.
8. The plan is exercised at least once a year.

## Exceptions

Written request with reason, risk and end date (at most 6 months), decided as in the Information Security Policy and recorded in [`../exception-register.md`](../exception-register.md).

## Non-compliance

As in the Information Security Policy.

## Related documents

`../../02-incident/`, `../continuity/bia-bcp-one-pager.md`, risk R-07, audit finding F-08.
