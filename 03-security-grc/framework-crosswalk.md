# Framework crosswalk (indicative)

> Drafted with AI assistance from general knowledge of the frameworks. It is a study aid for navigating, **not an authoritative mapping**: verify against the official texts before using it (log item 27).

| NIST CSF 2.0 function | ISO/IEC 27001 and 27002:2022 | LGPD | PCI DSS 4.0 (requirement) | Where in this repository |
|---|---|---|---|---|
| Govern | Clauses 4 to 7, 9, 10; 5.1 to 5.4, 5.31, 5.36 | Arts. 6, 41, 46, 50 | 12 | `policies/`, `governance.md`, `executive-risk-report.md` |
| Identify | 5.7, 5.9, 5.12, 5.19 to 5.23; clause 6.1 | Arts. 37, 38 | 12 (risk and asset inventory parts) | `risk-register.xlsx`, `tprm/`, `../01-privacy/` |
| Protect | 5.15 to 5.18, 6.3, 8.2 to 8.5, 8.13, 8.24, 8.25 | Arts. 46, 47, 49 | 1 to 4, 6 to 9 | `policies/`, `awareness/`, `../04-grc-engineering/iam-itgc-lab/` |
| Detect | 8.15, 8.16 | Art. 46 | 10, 11 | `../04-grc-engineering/control-monitoring/` |
| Respond | 5.24 to 5.28, 6.8 | Art. 48 | 12.10 | `../02-incident/`, `policies/incident-response-policy.md` |
| Recover | 5.29, 5.30, 8.13, 8.14 | Arts. 46, 49 | 12.10 (recovery within incident response) | `continuity/` |

**PCI DSS scope:** VitaClin takes payments through an external gateway. If card data never touches VitaClin systems, its scope is small, but that has to be confirmed with the gateway and the acquirer; no assessment was done. **SOC 2** is not mapped: it is an attestation report on controls, asked mainly by customers in the United States, and nothing here would support one.
