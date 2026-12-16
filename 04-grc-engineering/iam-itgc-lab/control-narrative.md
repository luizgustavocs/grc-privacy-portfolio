# Control narrative: joiner, mover and leaver access (lab)

> **Fictitious company and data.** Written for the lab, not approved.

| Item | Description |
|---|---|
| Objective | Only people who need access today have it, and it ends when the need ends |
| Scope | Every account in the identity provider, including service and external accounts |
| Owner | CTO (accountable for the control). CISO approves the review. HR owns the exit record |
| Frequency | Reconciliation daily (leavers and logins after exit); full review every quarter |
| Population | 100% of accounts, joined with the HR feed. No sampling: the data is in two systems and the run costs nothing extra |
| Acceptance criteria | Leaver disabled the same day (within 24 hours); mover's old roles removed within 5 working days; every account has a person or an active owner; no login after exit |
| Evidence | `review.json`, `exceptions.csv`, `remediation-report.md`, the signed review sheet and the removal log, kept 3 years |
| When the control fails | Follow section 3 |

## 1. The questions this control answers

1. **Who has access and should not?** AC-02, AC-03, AC-07 and AC-09 in the report.
2. **Why was it not removed within 24 hours?** In the scenario there is no trigger from the HR exit record to the identity provider: removal waits for a message that someone must remember to send. Fix the trigger, not only the account.
3. **How will unused accounts be found from now on?** AC-07 runs with every reconciliation (90 days without login). In a real realm it uses login events.
4. **Who approves and validates the control?** The CTO owns it and the CISO reviews the result and signs the quarterly sheet. The person who grants access does not review it (AC-04).
5. **What happens when it fails?** See section 3.

## 2. How completeness is checked

A clean result is worth nothing on an incomplete population. Before each run: compare the number of accounts in the export with the count shown by the identity provider, and list every other system that keeps its own accounts (database, cloud console, repositories). The lab covers only the identity provider. The same failure is shown in `../control-monitoring/`.

## 3. When the control fails

| Situation | Immediate action | Then |
|---|---|---|
| Leaver still enabled | Disable now, record the time | Check logins since the exit date; fix the HR trigger |
| Login after the exit date | Treat as a possible incident (incident plan); keep logs | DPO assesses whether patient data was reached and if a notice is due |
| Service account without owner | Assign an owner within 5 days or disable | Add owner to the request form; rotate its secret |
| Mover keeps admin rights | Remove them | Make role removal a required step of the change ticket |

## 4. Residual risk

The control trusts the HR feed. **External consultants and service accounts are not in it**, so they depend on a named owner and, for externals, an end date. That is the largest gap left: an owner can leave, or an end date can be extended without anyone looking. Mitigation: owners are checked against the HR feed on every run, and the quarterly review lists all non-personal accounts separately. Accounts in systems outside the identity provider are not covered at all.
