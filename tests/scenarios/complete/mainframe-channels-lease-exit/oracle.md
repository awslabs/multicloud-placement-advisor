# Oracle: mainframe-channels-lease-exit

## Story
A bank's mobile and online banking API layer sits in front of a mainframe system of record, calling it synchronously for balances, eligibility and payment authorisation. The data-centre lease ends in 24 months, but the mainframe core and its ~380 TB of account data move to an adjacent colocation site and remain on-premises. AWS is the bank's regulator-notified cloud for digital channels and the digital-channels squad already runs there; GCP has offered migration credits to win the work. The channel API tier is evaluated against both clouds; its latency-pinned, system-of-record dependency on the core is what makes it hard to move away from on-premises.

## Key characteristics
- **Current platform:** on-premises (data centre exiting; mainframe core relocates to colocation and remains on-premises). The current provider is NOT one of the two targets. The latency-tolerant presentation front-ends already run on AWS; the workload evaluated here is the channel API tier that calls the core synchronously from beside it.
- **Target platforms:** AWS and GCP.
- **Driver priorities:** Performance 5, Resilience 5, Compliance 4, Cost 2, Lock-in avoidance 1.
- **Readiness blockers (answered Yes in scenario.json):**
  - WCQ004 — direct point-to-point IBM MQ / CICS integration, queue names and transaction codes hard-coded, no abstraction or broker facade.
  - WCQ005 — hard-coded IP addresses and on-premises DNS/AD, non-portable firewall and routing pinned to the data-centre/colo network.
  - WCQ009 — vendor transaction-gateway / COBOL adapter middleware with no source access, certified only for the on-premises stack.
- **Gravity answers per provider (analysis-stage tiers that gravity uses; Pass 1 matched these):**
  - On-premises — G001 Large (system-of-record account data, ~380 TB, continuous high-frequency access); G005 Large (synchronous core calls, p99 < 8 ms, in the critical path); G004 Medium (asynchronous IBM MQ / CICS coupling); O001 Large (~30-strong mainframe/MQ/Db2 team, key-person concentration, no cross-training).
  - AWS — D001 Medium (regulator outsourcing notification names AWS; evidence rebuild needed elsewhere); C004 Medium (migration funding + 1-year Savings Plans / convertible RIs); C007 Medium (~$8M/yr EDP, ~10 months left, moderate share, convertible RIs); O001 Medium (~12 certified engineers, native tooling, no key-person concentration); O005 Medium (Control Tower reference landing zone, standard hub-and-spoke, light guardrails).
  - GCP — C004 Medium (migration credits + automatic sustained-use discounts + unsigned 1-year CUDs; real but flexible, no contractual lock-in); C007 Small (no commitment, promotional credits only); O001 Small (two engineers, no production experience, needs a training programme).

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: high
- **Key Insight**: AWS has the most gravity among the targets and the lead is firm, from the regulator notification, commitment, skills and landing zone. Readiness is Moderate, held back by the point-to-point MQ, proprietary networking and no-source vendor middleware blockers, and the on-premises data and latency gravity around the mainframe core is large, so moving off on-premises is of high complexity.

## Outcome Detail (story)

- **Highest gravity provider:** AWS, with a firm lead over GCP — 157.6 against GCP's 30.7 — with D001, C004, C007 and O001 all stronger for AWS and GCP reaching only Medium on its best link, C004.
- **Readiness band:** Moderate (42.8–44.4). Three structural blockers — WCQ004 point-to-point MQ, WCQ005 proprietary networking, WCQ009 no-source vendor middleware — hold readiness down.
- **Migration complexity:** high (53.0–54.8). The current provider (on-premises) is not a target; its own gravity is far higher than AWS's and is the leaving cost that, with the readiness gap, makes moving off on-premises highly complex.

## Why
The on-premises data and latency gravity is what makes the channels hard to move. The mainframe is the single source of truth for every channel (G001 Large), and the channel APIs call it synchronously inside a hard sub-8 ms p99 budget on the critical path of every login and payment (G005 Large). Because the core stays on-premises at the colo, those two Large links plus the Medium MQ coupling (G004) and the Large on-premises skills base (O001) make on-premises gravity (431.3) far higher than AWS's gravity (157.6), even though AWS plainly beats GCP among the targets.

Among the targets, AWS's lead over GCP is wide and firm: the regulator outsourcing notification (D001), the migration funding and EDP commitment (C004, C007), the certified engineers (O001) and the Control Tower landing zone (O005) all sit on AWS, while GCP has only its migration credits (C004 Medium) and Small commitment and skills links. Readiness is Moderate because of the three portability blockers, and the leaving cost from the on-premises gravity puts moving off on-premises at high complexity.

## Themes
- `datacenter-exit.md` — P1 (deadline-driven exit with stranded on-prem liabilities), P3 (mainframe / system-of-record stays put; latency-sensitive dependents pinned near it), P6 (undocumented point-to-point integrations make lift-and-shift risky), P7 (skills are on-prem only).
- `isv-cots-lockin.md` — P6 (mainframe-adjacent ISV runtimes and vendor middleware the customer cannot modify, resold/BYOL per cloud).
