# Should a digital bank go live?

**Academic risk assessment · Mohammed Al Azzawi**  
I applied the NIST Risk Management Framework to a fictional hybrid-cloud banking platform serving two million customers. The evidence comes from a classroom scenario. No bank systems were tested.

## Decision memo

**Hold production launch.** Allow restricted validation using synthetic accounts. Submit the evidence below to the authorizing official for a decision. If a critical gap remains open, recommend denying production authorization.

## Impact and risk

| FIPS 199 objective | Proposed impact | Basis |
|---|---|---|
| Confidentiality | High | Disclosure could expose customer identity and financial records. |
| Integrity | High | Unauthorized changes could redirect a payment or alter balances. |
| Availability | High | A prolonged outage would interrupt time-sensitive transactions. |

Overall impact is High using the highest of the three ratings. The [risk register](register.csv) separates these impact judgments from the likelihood of each event. The scenario supports a qualitative High rating for each risk. I would prioritize payment access because it exposes a direct path to unauthorized transactions.

## Evidence required before launch

| Risk | Proposed control and owner | Evidence to review | Acceptance criterion |
|---|---|---|---|
| R1 · Account takeover | Identity team · IA-8, customer authentication | MFA policy and API authentication test records | All protected customer routes require authentication and sensitive transactions require MFA. |
| R2 · Insider fraud | Access governance · AC-6 and AU-6 | Role matrix, privilege review and alert records | Support staff cannot approve payments. A sample exception reaches the reviewer. |
| R3 · Ransomware | Endpoint team · SI-2 and SI-3 | Patch inventory, endpoint coverage and restore record | Critical gaps closed, endpoint protection active and isolated recovery exercise passed. |

**Example decision:** If the identity team supplies an MFA policy but no evidence of enforcement, keep R1 open. Policy documents demonstrate intent. Request validation results before reassessing residual risk.

Review authentication failures, transaction anomalies and endpoint coverage monthly. Reassess after material architecture changes or incidents. These are proposed review criteria, with no claim of certification or authorization.

Frameworks used in the exercise include FIPS 199, NIST SP 800-37 Rev. 2 and NIST SP 800-53 Rev. 5.
