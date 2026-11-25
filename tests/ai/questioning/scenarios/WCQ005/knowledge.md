# WCQ005: Proprietary Networking

## Question
Does the workload use networking approaches that are not based on industry-standard protocols or broadly supported patterns?

## Question Goal
Determines how severely network architecture constrains placement. Covers proprietary private connectivity, provider-specific global backbone dependencies, hard-coded IP schemes, and non-portable firewall rules. Networking anti-patterns are invisible until migration starts.

## Scope
**Covers**: Proprietary private connectivity services, provider-specific global network backbone dependencies, proprietary load balancer features, hard-coded IPs and subnet schemes, provider-specific peering and transit gateway topologies, proprietary DNS features, NAT gateway behavioural differences, firewall/security group portability, VPC/VNet configuration differences, network flow log format differences, cross-cloud interconnect patterns, provider-specific service mesh networking.
**Does not cover**: Compute (WCQ001), databases (WCQ002), storage (WCQ003), service integration patterns/message queues (WCQ004), application-level security/IAM (WCQ006), observability (WCQ007), deployment (WCQ008), source access (WCQ009), licensing (WCQ010).

## Severity Test

**This question measures**: How much the workload's network architecture must change to become portable across providers.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The networking layer uses proprietary constructs that have no equivalent on other providers — private endpoint topologies with provider-specific DNS zones, transit hub routing with provider-specific segmentation policies, firewall rule models with incompatible evaluation semantics (allow-only vs allow-and-deny), global-vs-regional VPC scope assumptions, dedicated interconnect at provider-specific facilities, or provider-native global load balancers/LB-embedded capabilities (authentication, appliance insertion, serverless targets, non-detachable WAF enforcement). | ANY ONE of: (1) the architecture assumes behaviour unique to one provider (e.g. a global VPC spanning regions, a single anycast global load balancer, LB-native authentication, transparent appliance insertion, functions as direct LB targets, a non-detachable LB-embedded WAF); OR (2) the answer names proprietary networking constructs with no equivalent elsewhere AND states their scale or role (e.g. dozens of private endpoints with provider-specific DNS zones, a transit hub with a declarative segmentation policy, the number of firewall rules relying on deny or priority semantics, dedicated interconnect circuits at provider facilities). Naming a firewall or security-group model on its own does not establish this tier — the answer must show reliance on its provider-specific semantics or scale. | dozens of private endpoints or DNS zones, many route tables or firewall rules, several interconnect circuits. | one or two such constructs on a non-critical path. |
| **Medium** | The networking uses provider-specific configuration that can be rebuilt on another provider using conceptually similar constructs — NAT gateways with different timeout/port behaviours, VPC peering topologies with different transitive connectivity, private DNS zones bound to virtual networks, third-party hosted connections, service mesh with a mix of standard and proprietary APIs, mTLS with non-exportable provider-managed certificates, or network flow log format/schema differences requiring field re-mapping and rebuilt queries in known tooling. | ALL of: (1) the answer describes networking that relies on provider-specific configuration or defaults (e.g., NAT timeout assumptions, peering count/scope, private DNS zone associations, managed certificates, flow log schema, third-party hosted connections); AND (2) it does not depend on capabilities unique to one provider. | many peerings near quota, hybrid DNS forwarding, many certificates or listeners. | a single NAT or DNS association with documented equivalents. |
| **Small** | The networking uses industry-standard protocols with only cosmetic provider differences — standard TLS cipher suite policies on load balancers, BYOIP with documented provisioning processes, Istio-based service mesh using standard CRDs, or subnet sizing adjustments for reserved-IP count differences. | ALL of: (1) the answer describes networking built on open standards (BGP, TLS, Istio CRDs, standard DNS, BYOIP); AND (2) migration requires configuration translation, not architectural redesign. Using a multi-provider IaC tool or Kubernetes network policies does not on its own establish this tier — resource types, rule semantics and provider-level controls still differ. | hard IP dependencies held by external systems; compliance-mandated cipher suites to verify. | defaults everywhere. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ005-ORG-L1. Contoso Enterprise Platform network: private-endpoint DNS and transit segmentation built on AWS
**Synopsis**: Contoso's Enterprise Platform network relies on "AWS" private endpoints with per-service DNS zones and a transit hub with a declarative segmentation policy.

**Matches when the answer shows**:
- the answer names the Enterprise Platform (Contoso's shared platform network).

**What the organisation knows**:
- Managed-service connectivity relies on AWS's proprietary private-endpoint model, with dozens of AWS-specific private DNS zones (one per managed service, using AWS-encoded subdomain conventions) that have no cross-provider equivalent.
- The topology is built around an AWS transit routing hub with provider-specific segmentation policies: a declarative policy document maps attachments to segments and governs cross-segment routing (isolating production from development) using AWS's route-propagation abstraction.
- A prior portability assessment flagged that the private-endpoint DNS resolution, endpoint configuration and the entire transit segmentation topology would need rebuilding from scratch on any other provider, because no portable representation of this routing intent exists.

**Not a match**:
- a network the answer does not name as the Enterprise Platform (e.g. "our cloud network") — it is not unequivocally this one.
- other Contoso workloads.

**Why this tier**: the private-endpoint DNS architecture and transit segmentation are provider-specific and need a networking redesign to move (Large row).

**The agent should ask:**
- For the Enterprise Platform, which networking constructs does it rely on — private endpoints and their DNS zones, a transit hub with segmentation, firewall rule semantics, load-balancer features, NAT or peering defaults, or only open standards?

## External Knowledge

### Large Constraints
#### WCQ005-L1. Private endpoint connectivity models are architecturally incompatible across providers
**Synopsis**: Managed services are reached via a provider's private-endpoint model, often with one provider-specific private DNS zone per service.

**Matches when the answer shows**:
- the workload reaches managed services (or publishes its own) through the provider's private-endpoint construct inside its virtual network, AND
- resolution depends on provider-specific private DNS zones or subdomain conventions.

**Not a match**:
- a few private DNS zone associations with no private-endpoint estate — WCQ005-M9.
- private endpoints with no stated DNS resolution dependency — not yet unequivocal; ask how they resolve and how many services use them.
- public endpoints restricted by IP allow lists.

**Why this tier**: no standard spans providers; DNS, endpoints, access control and routing are rebuilt for every service (Large row).

**The agent should ask:**
- How many managed services does the workload access via private endpoints?
- Are private DNS zones configured for service resolution?
- How many distinct private endpoint configurations exist across the environment?
- Does the workload publish services to other consumers via a private connectivity model?

---

#### WCQ005-L2. Transit hub routing topologies use fundamentally incompatible abstractions
**Synopsis**: Networks connect through a provider transit hub whose route-propagation and segmentation model (tables, labels, policies) has no portable form.

**Matches when the answer shows**:
- virtual networks, VPNs or interconnects attach to a provider-managed transit routing hub, AND
- segmentation is implemented in its model: multiple route tables or routing domains (e.g. isolating production from development), label-based propagation, or a declarative policy mapping attachments to segments.

**Not a match**:
- a simple hub with one route table and no segmentation — ask how many routing domains exist.
- non-transitive peering only — WCQ005-M8.

**Why this tier**: no portable representation of routing intent exists; the topology is redesigned from scratch (Large row).

**The agent should ask:**
- How many virtual networks connect through the transit hub?
- How many route tables or routing domains exist, and what segmentation logic do they implement?
- Is there a declarative network policy (e.g., a JSON policy document) governing segment membership and cross-segment routing?
- Does the transit hub integrate with SD-WAN appliances or dedicated interconnect circuits?

---

#### WCQ005-L3. Security group and firewall rule models are semantically incompatible
**Synopsis**: Firewall rules rely on one provider's evaluation semantics (allow-only vs allow-and-deny, priority order, group or tag targets, hierarchy).

**Matches when the answer shows**:
- the workload's firewall or security-group rules rely on provider-specific semantics: explicit deny rules, priority-ordered evaluation, group-reference or network-tag targeting, service tags, or hierarchical (organisation/folder/network) rules, AND
- each rule must be re-expressed in the target's model, not merely reformatted.

**Not a match**:
- "they're just firewall rules, they'll translate" — semantics differ, so the posture must be revalidated; ask rule count and whether deny or priority semantics are used.
- rules managed in a multi-provider IaC tool taken as portable — each provider needs different resource types and rule semantics.

**Why this tier**: one model cannot express the other; every rule is re-expressed and the posture revalidated (Large row).

**The agent should ask:**
- How many security group or firewall rules does the workload have?
- Do rules reference other security groups or use provider-specific tags as sources/destinations?
- Does the workload rely on explicit deny rules or priority-ordered evaluation?
- Are firewall rules managed at multiple levels (instance, subnet, network, organisation hierarchy)?
- What IaC tool manages the firewall rules, and how provider-specific are the definitions?

---

#### WCQ005-L4. Virtual network scope differs fundamentally — global vs regional
**Synopsis**: The design assumes one virtual network spanning regions with internal routing and global firewall rules, which only one provider offers.

**Matches when the answer shows**:
- instances in different regions communicate over internal IPs within a single virtual network with no peering or transit, OR
- firewall rules apply globally across regions (e.g. by tag), OR
- the reverse move: per-region networks would need consolidating into one global network.

**Not a match**:
- regional networks joined by explicit peering or a transit hub.

**Why this tier**: the network must be decomposed into per-region constructs with explicit connectivity (Large row).

**The agent should ask:**
- Does the workload's network architecture span multiple regions within a single virtual network?
- Do firewall rules assume global scope (applying to all instances matching a tag across all regions)?
- Would the workload need to communicate across regions via internal IPs without explicit peering constructs?

---

#### WCQ005-L5. Dedicated private interconnect requires physical infrastructure that is non-portable, with facility/carrier-dependent provisioning lead times
**Synopsis**: Dedicated interconnect circuits terminate at provider-specific facilities with fixed port speeds and provider-specific redundancy topologies.

**Matches when the answer shows**:
- the workload depends on dedicated private interconnect circuits (physical cross-connects at a provider's colocation points of presence), AND
- any of: fixed port speeds, an SLA-driven redundancy topology, port or bandwidth commitments, or a dependency on the circuit during migration.

**Not a match**:
- a third-party hosted connection (bought from a carrier, colocation operator or interconnect exchange), including through a multi-cloud fabric — WCQ005-M4.
- VPN over the internet only.
- planning to build the new circuit in parallel as a reason it is easy — parallel running is possible, but days-to-weeks of facility and carrier lead time plus cutover remain.

**Why this tier**: a facility serving one provider may not serve another; circuits and redundancy are re-engineered (Large row).

**The agent should ask:**
- Does the workload use dedicated private interconnect circuits?
- At which colocation facilities do the cross-connects terminate?
- What port speeds and redundancy topology are deployed?
- Are there contractual or financial commitments (port-hour billing, bandwidth packages) on the current circuits?
- How long could the workload tolerate operating without dedicated interconnect during a migration, accounting for facility and carrier coordination time?

---

#### WCQ005-L6. Load balancer architectural models are fundamentally different — global anycast vs regional with DNS overlay
**Synopsis**: Traffic enters through one global layer-7 load balancer on a single anycast IP, possibly with mesh-like features built into the LB.

**Matches when the answer shows**:
- the workload uses a single global layer-7 load balancer advertising one anycast IP from all edge locations, OR
- it relies on mesh-like features embedded in the load balancer (traffic mirroring, fault injection, retry policies, CORS) without a sidecar.

**Not a match**:
- regional load balancers behind DNS-based or CDN traffic steering — portable as a composition.

**Why this tier**: the global resource decomposes into regional LBs plus a global overlay, changing health checks, failover and IP management (Large row).

**The agent should ask:**
- Does the workload use a global load balancer with a single anycast IP?
- Does the load balancer configuration rely on service mesh-like features (traffic mirroring, fault injection, retry policies) embedded in the load balancer itself?
- Would the workload need to be restructured to use regional load balancers with a separate global traffic distribution layer?

---

#### WCQ005-L7. Provider-specific load balancer capabilities may have no like-for-like native equivalent
**Synopsis**: The workload relies on an LB capability unique in mechanism (native OIDC auth, GENEVE appliance insertion, function targets, private origins, LB extensions).

**Matches when the answer shows**:
- the workload relies on any of: load-balancer-native OIDC/OAuth2 authentication with no auth code in backends; transparent layer-3 appliance insertion (GENEVE) for inline inspection; serverless functions invoked directly as LB targets; global LB with private connectivity to origins; custom code in the LB request pipeline.

**Not a match**:
- serverless backends reached over a network endpoint — other providers support this.
- authentication implemented in the application, with the LB only terminating TLS.

**Why this tier**: removing the capability means redesign (e.g. building an auth layer from scratch), not configuration (Large row).

**The agent should ask:**
- Does the workload use the load balancer for transparent network appliance insertion (firewalls, IDS/IPS)?
- Does the load balancer perform user authentication directly?
- Are serverless functions registered as load balancer targets via direct invocation?
- Does the global load balancer connect to backends via private connectivity?
- Are custom code extensions running in the load balancer's processing pipeline?

---

#### WCQ005-L10. WAF-to-load-balancer integration depth varies, with one provider embedding WAF as a non-detachable native load balancer SKU tier
**Synopsis**: The WAF is a built-in, non-detachable tier of the load balancer itself, so it cannot be attached elsewhere without replacing the LB.

**Matches when the answer shows**:
- the web application firewall is a built-in tier of the load balancer resource (one integrated resource, not a separately attached service), AND
- the workload depends on that coupling (e.g. per-listener or per-path policies only expressible in the embedded model).

**Not a match**:
- a WAF attached as a separate service — rule translation only; the tier is about the non-detachable coupling, not rule content.

**Why this tier**: enforcement cannot move without replacing the load balancer (Large row).

**The agent should ask:**
- Is the WAF deployed as a built-in, non-detachable feature of the load balancer (a single integrated resource) or as a separately attached service?
- Are equivalent WAF controls available outside the current LB/WAF resource on the target provider?
- Does the workload depend on per-listener or per-path WAF policies that are only expressible within this embedded model?

---

### Medium Constraints
#### WCQ005-M1. Private connectivity overlay abstractions (virtual circuits, VLAN attachments, peering domains) differ per provider
**Synopsis**: Over standard BGP, the interconnect's logical overlays (virtual interfaces, VLAN attachments, peering domains) are provider-specific and must be rebuilt.

**Matches when the answer shows**:
- the interconnect carries provider-specific logical overlays: virtual interfaces scoped to network, public-service or transit access; VLAN attachments on cloud routers; peering domains; or virtual circuits, AND
- BGP configuration (ASNs, route filters, communities) runs over them.

**Not a match**:
- the physical circuit at a provider facility — WCQ005-L5.

**Why this tier**: BGP is standard; only the overlay is reconfigured (Medium row).

**The agent should ask:**
- How many virtual circuits, VLAN attachments, or peering domains are configured on the current interconnect?
- Are there separate overlays for private network access vs managed service access?
- How complex is the BGP configuration (multiple ASNs, route filtering, communities)?

---

#### WCQ005-M2. NAT gateway architectural models and timeout behaviours differ in ways that can silently break applications
**Synopsis**: Long-lived connections or port usage assume one provider's NAT model (idle timeout 4–20 min, SNAT port allocation, per-zone gateways).

**Matches when the answer shows**:
- the workload keeps long-lived TCP connections through NAT without application keepalives, OR depends on NAT timeout or port-allocation defaults, OR on per-zone NAT gateways with static public IP bindings.

**Not a match**:
- "NAT is a commodity" — timeouts and port allocation differ and drops are silent; ask about connection lifetimes and keepalives.

**Why this tier**: rebuildable with conceptually similar NAT, but behaviour must be tuned to avoid silent drops (Medium row).

**The agent should ask:**
- Does the workload maintain long-lived TCP connections through NAT?
- What are the current NAT gateway timeout settings, and do applications send keepalives?
- How many NAT gateways are deployed, and what IP allocation strategy is used?
- Is the workload sensitive to SNAT port exhaustion patterns?

---

#### WCQ005-M3. Cross-cloud interconnect services are emerging but coverage is asymmetric
**Synopsis**: The workload needs private provider-to-provider connectivity, which exists natively only for some provider pairs.

**Matches when the answer shows**:
- the workload needs private connectivity between two specific cloud providers, delivered by the providers themselves (a managed cross-cloud interconnect), by a third party (a carrier or interconnect exchange linking both clouds), or over the internet by VPN as a fallback.

**Not a match**:
- connectivity between on-premises and one cloud — WCQ005-L5 / -M4.

**Why this tier**: coverage, SLAs and timing vary by pair; VPN is the fallback (Medium row).

**The agent should ask:**
- Does the workload need private connectivity between two specific cloud providers?
- Has the organisation evaluated whether a native cross-cloud interconnect exists for that provider pair?
- Would the workload tolerate VPN-based cross-cloud connectivity if a native interconnect is unavailable?
- What latency and bandwidth requirements exist for cross-cloud traffic?

---

#### WCQ005-M4. Third-party hosted connections are semi-portable, especially through a multi-cloud fabric
**Synopsis**: Connectivity comes through a third-party hosted connection or virtual circuit (bought from a carrier, colocation operator or interconnect exchange), possibly via a multi-cloud fabric whose physical layer can be reused.

**Matches when the answer shows**:
- the workload connects through a third-party hosted connection or virtual circuit rather than its own dedicated port, AND
- the provider-side logical configuration is provider-specific (with the physical layer reusable if the third party is a multi-cloud fabric).

**Not a match**:
- a dedicated port at a provider facility — WCQ005-L5.

**Why this tier**: physical presence can be shared; only the logical layer is reconfigured (Medium row).

**The agent should ask:**
- Does the workload use a third-party hosted connection (from a carrier, colocation operator or interconnect exchange) or its own dedicated port?
- Is the third party supplying that connection a multi-cloud fabric that can also reach other cloud providers?
- Could the physical layer be reused while reconfiguring the provider-side logical layer?

---

#### WCQ005-M5. Service mesh lock-in depends on whether the control plane uses open standards or proprietary APIs
**Synopsis**: The workload uses a provider-managed service mesh whose control plane is proprietary or tied to one container service.

**Matches when the answer shows**:
- the workload uses a provider-managed service mesh whose configuration uses proprietary resource models (provider-defined mesh node, service and router objects) or container-service-specific constructs, OR mixes standard and proprietary APIs, OR the provider has announced end-of-support.

**Not a match**:
- a managed mesh using only standard Istio CRDs — WCQ005-S1.

**Why this tier**: the data plane is standard proxies; control-plane config must be re-expressed (Medium row).

**The agent should ask:**
- Does the workload use a provider-managed service mesh?
- Does the mesh control plane use standard Istio CRDs or a proprietary API?
- Is the mesh tightly coupled to a specific container orchestration service?
- Has the provider announced end-of-support for the current mesh offering?

---

#### WCQ005-M6. Mutual TLS and certificate management integration is provider-specific, though the underlying TLS is standard
**Synopsis**: Load balancers use provider-managed, non-exportable certificates or provider trust stores for mTLS, so certificates are re-provisioned to move.

**Matches when the answer shows**:
- load balancers use provider-managed TLS certificates whose private keys cannot be exported, OR mTLS trust stores managed by the provider's certificate service, OR provider-run private CAs with provider renewal automation.

**Not a match**:
- customer-owned exportable certificates — standard TLS (WCQ005-S3).

**Why this tier**: TLS is standard; certificates and trust stores are re-provisioned on the target (Medium row).

**The agent should ask:**
- Does the workload use provider-managed TLS certificates on load balancers?
- Are certificates exportable from the current provider (this may depend on certificate type or issuing service), or must they be re-provisioned?
- Does the workload use mTLS, and how is the trust store configured?
- How many certificates are deployed across how many load balancer listeners?
- Does the workload use private CAs, and what renewal automation is in place?

---

#### WCQ005-M7. Cloud-native service discovery registries use proprietary APIs, though DNS-based discovery offers partial portability
**Synopsis**: Services register and discover through a provider registry's API (custom attributes, auto-registration), beyond portable DNS lookups.

**Matches when the answer shows**:
- services are registered via a provider registry API with custom attributes or container auto-registration, OR discovery extends beyond one cluster through the provider's registry.

**Not a match**:
- DNS-only (SRV/A) lookups or in-cluster Kubernetes DNS — largely portable.

**Why this tier**: discovery is rebuildable; registration and attribute queries must change (Medium row).

**The agent should ask:**
- Does the workload use a provider-specific service discovery service or Kubernetes-native DNS?
- Does service discovery extend beyond a single cluster (cross-cluster, cross-environment)?
- Are services registered via API with custom attributes, or only via DNS?

---

#### WCQ005-M8. VPC/VNet peering semantics differ in quota, scope, and transitive connectivity
**Synopsis**: The design relies on one provider's peering semantics: quotas, transitive connected groups, or global peering scope.

**Matches when the answer shows**:
- the environment uses virtual-network peerings approaching the provider's quota, OR relies on transitive connectivity through peering without a transit hub, OR on peering scope tied to global vs regional networks.

**Not a match**:
- a global VPC with cross-region internal routing as the core design — WCQ005-L4.
- a transit hub with segmentation — WCQ005-L2.

**Why this tier**: peering is rebuildable, but transitive or global-scope designs need re-architecting (Medium row).

**The agent should ask:**
- How many peering connections does the workload environment use, and how close is that to the current provider's peering quota?
- Does the design rely on transitive connectivity through peering (without a transit hub)?
- Does cross-region communication flow through intra-VPC routing or through explicit cross-region peering?

---

#### WCQ005-M9. Private DNS zone and resolver architectures are provider-specific
**Synopsis**: Private DNS zones are bound to networks through provider association models, and hybrid DNS uses provider resolver endpoints and rules.

**Matches when the answer shows**:
- private DNS zones are associated with virtual networks through the provider's model (associations, links, bindings, views), OR hybrid DNS forwarding between on-premises and cloud uses the provider's resolver endpoints, forwarding rules or DNS policies.

**Not a match**:
- dozens of per-service private-endpoint DNS zones — WCQ005-L1.
- self-managed DNS servers.

**Why this tier**: associations and forwarding are rebuilt; no shared resolver format exists, but the constructs are conceptually similar (Medium row).

**The agent should ask:**
- How many private DNS zones exist, and what are they resolving?
- Does hybrid DNS forwarding (on-premises to cloud or cloud to on-premises) exist?
- What resolver endpoints, forwarding rules, or DNS policies are configured for hybrid resolution?

---

#### WCQ005-M10. SD-WAN integration depth varies from standard-protocol tunnels to deeply embedded hub-resident appliances
**Synopsis**: Branch connectivity runs through cloud-managed SD-WAN, from standard GRE/BGP tunnels to appliances resident inside the provider's transit hub.

**Matches when the answer shows**:
- branch sites connect through SD-WAN integrated with the provider, either as appliances in customer networks over standard tunnels or as hub-resident appliances run jointly by the provider and appliance vendor.

**Not a match**:
- plain site-to-site VPN with no SD-WAN integration.

**Why this tier**: appliances are extracted and redeployed and tunnels reconfigured; hub-resident appliances are the stronger case (Medium row).

**The agent should ask:**
- Does the workload environment use cloud-managed SD-WAN?
- Are SD-WAN appliances deployed inside the provider's transit hub or as standalone instances in virtual networks?
- How many branch sites connect through the SD-WAN integration, and what third-party CPE/NVA vendors are used?

---

### Small Constraints
#### WCQ005-S1. Provider-managed Istio-based service mesh configurations are largely portable when using standard CRDs
**Synopsis**: A managed Istio-based mesh using standard CRDs; traffic policies port, only lifecycle and operational integration differ.

**Matches when the answer shows**:
- the mesh's traffic policies are expressed in standard Istio CRDs (VirtualService, DestinationRule, Gateway) on a managed or self-managed Istio.

**Not a match**:
- provider-specific CRDs or annotations mixed into the mesh config — WCQ005-M5.

**Why this tier**: traffic configuration transfers with minimal adaptation (Small row).

**The agent should ask:**
- If using a managed Istio-based mesh, are all traffic policies expressed using standard Istio CRDs?
- Are there provider-specific CRDs or annotations mixed into the configuration?
- How much of the mesh operational workflow depends on provider-specific monitoring and identity integration?

---

#### WCQ005-S2. BYOIP and IP addressing scheme differences are manageable with standard processes
**Synopsis**: Customer-owned IP ranges and subnet plans move through documented BYOIP processes; only lead times and reserved-IP counts differ.

**Matches when the answer shows**:
- the workload uses customer-owned IP ranges (BYOIP) or subnet sizing that must account for reserved-IP differences or IPv6 assignment models.

**Not a match**:
- hard-coded IPs inside application logic held by many external systems — ask what depends on the addresses.

**Why this tier**: supported across providers with documented processes (Small row).

**The agent should ask:**
- Does the workload use customer-owned IP address ranges (BYOIP)?
- Are there hard IP address dependencies that external systems rely on?
- How much lead time can be accommodated for IP range provisioning on a target provider?

---

#### WCQ005-S3. TLS security policy translation across load balancers is straightforward
**Synopsis**: Load-balancer TLS policies use provider names for standard cipher suites and protocol versions; translation is documented.

**Matches when the answer shows**:
- load balancers use predefined or custom TLS security policies (cipher suites, minimum TLS version).

**Not a match**:
- provider-managed non-exportable certificates — WCQ005-M6.

**Why this tier**: mapping standard cryptographic constructs to the target's policies carries no architectural risk (Small row).

**The agent should ask:**
- Does the workload use custom TLS policies or default provider-recommended policies?
- Are there compliance requirements mandating specific cipher suites that must be verified on the target provider?
