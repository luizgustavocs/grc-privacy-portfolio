# Password and Authentication Policy

> **Fictitious company, draft policy.** Drafted with AI assistance. It is not approved by anyone.

| Item | Value |
|---|---|
| Status | Draft, not approved |
| Version | 0.1 |
| Date | 2026-12-16 |
| Owner | CTO |
| Approver | CEO (pending) |
| Review | Every 12 months |
| Main controls | ISO/IEC 27002:2022 5.17, 8.5 |

## Purpose and scope

Rules for proving who a person or a service is. It details section 4.2 of the Access Control Policy. It applies to staff, contractors, clinic users and service accounts.

## Policy statements

1. **MFA is mandatory** wherever patient data or admin rights can be reached. Phishing resistant methods (security keys, passkeys) are required for administrators from 2027-09-30; other users may use an authenticator app. SMS is not accepted for administrators.
2. Passwords have **at least 14 characters** for staff and at least 12 for clinic users. Long passphrases are encouraged.
3. No forced periodic change and no composition rules. A password is changed when there is a sign of compromise. New passwords are checked against lists of breached and common passwords.
4. Staff use the company password manager. A password is never reused, shared, written down or sent in a message.
5. Accounts lock or slow down after repeated failures.
6. Sessions end after 30 minutes of inactivity and after 12 hours at most.
7. Resetting a password or a second factor requires proof of identity; support never asks for a password.
8. Service accounts use secrets kept in the vault and **rotated every 90 days**, since they cannot use a second factor.

The approach (length over complexity, no routine expiry, breached password screening) follows the direction of NIST SP 800-63B.

## Exceptions

Written request with reason, risk and end date (at most 6 months), decided as in the Information Security Policy and recorded in [`../exception-register.md`](../exception-register.md).

## Non-compliance

As in the Information Security Policy.

## Related documents

`access-control-policy.md`, `../../04-grc-engineering/iam-itgc-lab/` (check AC-08), risk R-01.
