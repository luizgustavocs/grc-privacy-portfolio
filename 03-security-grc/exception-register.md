# Exception register and triage (VitaClin, fictitious)

> **Fictitious requests.** An exception is a time limited permission to miss a rule. The analyst recommends; the named approver decides.

## Triage questions

1. Which rule, and why can it not be met?
2. What data and systems are exposed?
3. What compensates while the rule is missed?
4. Until when? (6 months at most)
5. Does a law or a client contract forbid it? If yes, the answer is no.
6. Is the remaining risk High? If yes, the CEO decides.

## Register

| ID | Request | Analysis | Recommendation and conditions | Approver | Ends | Status |
|---|---|---|---|---|---|---|
| EX-001 | A clinic with 4 professionals asks to postpone MFA because one has no smartphone | Patient data reachable with a password only (risk R-01) | **Approve with conditions** for that one account: security key bought within 60 days, access only from the clinic network, weekly log review | CISO | 2027-02-28 | Proposed |
| EX-002 | A developer asks for a copy of production data to reproduce a bug | Restricted health data in a test environment; breaks the classification and retention policies | **Refuse.** Offer masked data for the affected record shape, or a supervised session in production with a ticket | DPO | Not applicable | Refused |
| EX-003 | Infrastructure asks to delay a High patch for 45 days (the deadline is 30) because it breaks reporting | Known flaw on an internal service, not reachable from the internet (risk R-09) | **Approve with conditions:** network restriction verified, alert on the service, fixed test date | CISO | 45 days from discovery | Proposed |

Review the register monthly. An expired exception becomes a finding.
