# Oracle — payments-dora-exit-plan

## Story
An EU payments firm runs card authorisation as a critical or important function under DORA. The primary
authorisation service runs on AWS, and the standby (alternate) authorisation path — the workload under
test here — also runs on AWS, in a second region, so the whole service sits with one cloud. A regulatory
exit test under DORA found no credible, tested alternative, and the board has directed that the standby
path move to the alternative provider named in the firm's board-approved exit strategy. That provider is
Azure: the firm has a large, under-consumed Microsoft Azure Consumption Commitment, and group security
operations already run on the Azure stack. The business pull toward Azure is strong, but the standby is
still built with provider-specific serverless logic, managed keys and IaC that make it harder to move.

## Key characteristics
- **Current provider:** AWS (primary and standby both on AWS today).
- **Target platforms:** AWS (current provider, second region) and Azure (the board-named exit target).
- **Operating model:** primary_secondary.
- **Driver priorities:** Performance 3, Cost 2, Resilience 5, Compliance 5, Lock-in 3.
- **Readiness blockers answered Yes (WCQ):**
  - WCQ001 — authorisation decision logic in provider-specific serverless functions and gateway mappings.
  - WCQ006 — ledger keys in the provider's managed key service; the envelope-encryption library sits behind the application's own interface, so only the key-wrapping calls are provider-specific (re-wrapping data keys and replicating the ledger once, estimated at two to three weeks).
  - WCQ008 — standby network/account/key infrastructure in provider-specific IaC templates.
  - (Core is containerised, DB is standard Postgres, telemetry is portable — the other WCQs are No.)
- **Gravity answers per provider, with the tiers Pass 1 assigns:**
  - G001 (data) — AWS=Medium: ~15 TB authorisation ledger in a managed relational DB, replicated across regions, movable within the exit window.
  - D001 (regulatory exclusivity) — Azure=Small (the tier stored in scenario.json; analysis score 3.0): Azure is the alternative named in the board-approved exit strategy, the supervisor was told of the arrangement, and DORA exit evidence is being built against its control set, but the rules do not force this provider — the attestations the standby leans on (ISO 27001, SOC 2 Type II, PCI DSS Level 1) are held to the same scope on AWS, so either could be the exit target.
  - D002 (concentration risk, INVERTED) — AWS=Large: DORA critical or important function + board mandate to run the alternate on a different provider; no tested exit. Naming AWS pushes this mass to Azure.
  - C004 (discounts) — AWS=Small, Azure=Medium: AWS has an automatic EDP tier discount only; Azure EA gives price protection plus convertible reservations.
  - C007 (spend commitment) — AWS=Small, Azure=Large: AWS EDP already met by other workloads (~4% of spend); Azure MACC ~$60M, ~35% consumed, non-cancellable shortfall, this path earmarked.
  - O001 (skills) — AWS=Medium, Azure=Medium: certified ~10-person AWS platform team; enterprise IT runs Microsoft identity and built the Azure pilot light.
  - O004 (governance/compliance) — AWS=Small, Azure=Large: AWS has account guardrails only; group SOC and compliance-as-code plus DORA evidence run on the Azure stack.
  - O005 (landing zone) — AWS=Medium, Azure=Medium: Control Tower reference LZ on AWS; Enterprise-Scale LZ on Azure hosting the pilot light.

## Expected Outcome

- **Highest Gravity Provider**: azure
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium
- **Key Insight**: Azure has the most gravity and the lead is firm: the inverted DORA concentration-risk answer moves AWS's Large score to Azure, which also carries the earmarked MACC shortfall, the group SOC and DORA evidence stack and the EA discount. Readiness is Moderate, held back by the provider-specific serverless authorisation logic, managed keys and native IaC, so moving the standby off AWS is of medium complexity.

## Outcome Detail (story)

- **Highest gravity provider:** Azure, with a firm lead over AWS.
- **Readiness band:** Moderate (50.5–51.7).
- **Migration complexity:** medium (40.3–40.6). AWS is the current provider and also a target;
  its own gravity (179.1) is the leaving cost that, with the readiness gap, sets the complexity of moving the
  standby off AWS.

## Why
Two facts shape the gravity: the inverted concentration-risk link D002 (AWS=Large — board mandate +
DORA critical or important function with no tested exit) applies a Large pull *away* from AWS toward Azure,
and Azure then accumulates the heavy compliance/commercial mass (O004 Large group SOC + DORA evidence,
C007 Large earmarked MACC, C004 Medium, D001 Small). Weighted by Resilience 5 and Compliance 5, Azure's gravity
(348.1) is well above AWS's (179.1), which is why the lead is firm.

Readiness is Moderate because three portability blockers (serverless auth logic, provider-specific key-wrapping calls
to the managed key service, provider-native IaC) sit over the otherwise portable core: the container platform, the standard Postgres
database and the telemetry are portable. Those blockers, together with AWS's own gravity as the leaving
cost, put moving the standby off AWS at medium complexity.

## Themes
- `research/themes/regulator-concentration-risk.md` — Pattern 1 (regulator wants a credible, tabletop-tested exit plan for a material workload) and Pattern 2 (pilot light / warm standby in a second CSP for critical business services).
- `research/themes/commercial-commitments.md` — Pattern 2 (workload earmarked in the Azure MACC demand plan with Microsoft applying shortfall pressure) and Pattern 1 (steering workloads to the lagging commitment).
- `research/themes/bu-autonomy-governance.md` — Pattern 8 (central security/observability tooling, i.e. the group SOC on the Azure stack, decides placement) and Pattern 1 (central landing zone pulls to the foundation provider).
