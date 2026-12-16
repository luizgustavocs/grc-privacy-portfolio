# Data Classification Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-16 |
| Owner | CISO with the DPO |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.12, 5.13, 5.14, 8.11, 8.12 |

## Purpose and scope

Give every piece of information a level that tells people how to handle it.

## Levels

| Level | Examples | Storage | Sharing | Disposal |
|---|---|---|---|---|
| Public | Website, published articles | Anywhere | Free | No special step |
| Internal | Procedures, team documents | Company tools | Staff and contractors with a need | Delete |
| Confidential | Contracts, source code, employee and lead data | Company tools, access by role | Need to know, contract with third parties | Secure delete |
| Restricted health data | Patient records, recordings, exam files | Production systems only, encrypted | Only for the clinic's instruction, with a ticket reason | Per retention policy, with a certificate |

## Policy statements

1. Each system and data store has a **named owner** who sets its level (see `../governance.md`). The highest level present decides how the whole store is handled.
2. Unlabelled information is treated as **Confidential**. Anything about a patient is Restricted.
3. Buckets, databases and exports carry their level as a tag or header.
4. Restricted data is not copied to test environments. Use synthetic or masked data.
5. The level is reviewed when the purpose or the content changes.

## Exceptions

Written request with reason, risk and end date (at most 6 months), decided as in the Information Security Policy and recorded in [`../exception-register.md`](../exception-register.md).

## Non-compliance

As in the Information Security Policy.

## Related documents

`privacy-policy-internal.md`, `retention-disposal-policy.md`, `../../01-privacy/ropa-vitaclin.xlsx`, risks R-05 and R-11.
