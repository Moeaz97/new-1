# Enterprise network architecture design

**Coursework** · I designed a network connecting headquarters, regional offices and retail locations. The address plan and validation script below are portfolio reconstructions of that design brief. They have not been deployed.

```mermaid
flowchart TD
  HQ[Headquarters services] --- H[HQ gateway]
  H --- W[Managed WAN]
  W --- R[Regional gateway]
  W --- S[Store gateway]
  S --- P[Checkout]
  S --- E[Staff]
  S --- G[Guests]
```

## Addressing decision

Each site receives a /16 summary from private address space. The third octet represents a consistent function across sites. A store technician can recognize the guest subnet from the address alone. The tradeoff is unused address space at smaller sites.

| Site | Summary | Staff | Management |
|---|---|---|---|
| Headquarters | 10.10.0.0/16 | 10.10.10.0/24 | 10.10.99.0/24 |
| Regional office | 10.20.0.0/16 | 10.20.10.0/24 | 10.20.99.0/24 |
| Retail store | 10.30.0.0/16 | 10.30.10.0/24 | 10.30.99.0/24 |

The store also reserves 10.30.20.0/24 for checkout and 10.30.30.0/24 for guests. Route each site summary across the WAN. Enforce access rules at the gateways because separate subnets alone do not restrict traffic.

## Proposed acceptance tests

| Source | Destination | Expected outcome |
|---|---|---|
| Guest | Public website | Internet access through local gateway |
| Guest | HQ staff service | Block and log |
| Checkout | Approved payment service | Permit required encrypted traffic |
| Staff workstation | Management interface | Block |
| Authorized admin workstation | Assigned devices | Permit approved management protocols |

Collect gateway logs for each test. If the WAN fails, check local guest connectivity separately from HQ service availability. The diagram has a single WAN path. A second carrier would reduce outage exposure at the cost of another circuit.

## Reproduce the address check

Run `python network/check.py` from the repository root. The script reads [plan.csv](plan.csv), checks parent summaries, detects overlapping allocations and prints usable host capacity. It does not test gateway enforcement or availability.
