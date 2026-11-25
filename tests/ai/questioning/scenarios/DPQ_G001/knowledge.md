# DPQ_G001: Data Hosted in One Provider

## Question
Does the workload require frequent access to data already hosted in a provider?

## Question Goal
Identifies data co-location dependencies driven by transfer costs and latency. Determines whether significant data volumes already resident in one provider create gravitational pull that makes placement elsewhere impractical or uneconomical.

## Scope
**Covers**: Large data volumes already stored in a specific provider (S3, Blob Storage, Cloud Storage, etc.), egress cost implications of accessing data cross-provider, latency impact of cross-provider data access patterns, data transfer bandwidth constraints, frequency and volume of data access from compute workloads, multi-region data distribution within a single provider, data lake and data warehouse co-location dependencies.
**Does not cover**: Data residency requirements mandated by regulation (DPQ_G002), service-level dependencies on a provider-specific service (DPQ_G003), tightly coupled interface dependencies (DPQ_G004), low-latency interface requirements (DPQ_G005), downstream data consumption patterns (DPQ_G006), storage protocol portability (WCQ003), database engine lock-in (WCQ002), commercial spend commitments (DPQ_C007).

## Severity Test

**This question measures**: how strong the gravitational pull toward a specific provider is due to data co-location — driven by data volume, access frequency, egress cost, and the depth of analytics/governance dependencies built around the data.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Massive data volumes (petabyte-scale), high-frequency access from analytics/ML workloads, or deep catalog/governance dependencies make operating away from the data's provider economically prohibitive or operationally impractical. | The answer names the provider AND ANY ONE of: (1) petabyte-scale data; (2) data warehouses or analytics platforms querying it continuously; (3) extensive catalog or governance configuration (table definitions, fine-grained access policies, lineage, classification) built on top of it. | several of these hold together; the data keeps growing quickly; writes never pause. | only one signal holds and the data can be frozen for cutover. |
| **Medium** | Significant data (tens to hundreds of TB) with multi-region replication, provider-specific storage tiering, or ETL pipelines tightly coupled to the provider's storage paths — moving is feasible but requires substantial coordination and rework. | The answer names the provider AND ANY ONE of: (1) data in the tens-to-hundreds-of-TB range; (2) replication across multiple regions; (3) lifecycle or tiering policies that would need rebuilding; (4) pipelines with hardcoded provider storage paths. | hundreds of TB; many regions or pipelines; much of the data archived. | tens of TB; one or two pipelines with parameterised paths. |
| **Small** | Modest data volumes (under ~10 TB) or infrequent access patterns where egress costs are manageable through free-tier programs and cross-cloud interconnects provide adequate bandwidth for ongoing access. | The answer names the provider AND ANY ONE of: (1) data volumes under roughly 10 TB; (2) low-frequency access (batch, periodic); (3) confirms the workload can tolerate cross-provider latency for its access patterns. Open table formats on their own do not establish this tier: the catalog and engine integrations stay provider-specific. | ongoing cross-provider reads (not a one-off move). | a one-off transfer of a small dataset. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### DPQ_G001-ORG-L1. Fabrikam Genomics Research Platform: petabyte-scale, continuously queried, governed data on AWS
**Synopsis**: Fabrikam's Genomics Research Platform keeps a ~4 PB, continuously analysed and deeply governed dataset in "AWS" object storage.

**Matches when the answer shows**:
- the answer names the Genomics Research Platform (Fabrikam's research platform) or its primary sequencing dataset together with that platform.

**What the organisation knows**:
- The platform's primary sequencing dataset is approximately 4 petabytes and resident entirely in AWS object storage, growing by hundreds of terabytes per quarter as new cohorts are sequenced.
- AWS's managed data warehouse and query engine run continuous analytics against this dataset — thousands of scheduled and ad-hoc queries per day feed research dashboards and ML training jobs that read the raw data in place.
- Years of catalog and governance configuration sit on top of the data: tens of thousands of governed tables, lineage tracking, classification labels, and fine-grained row- and column-level access policies in AWS's native catalog, consumed by every downstream research team.

**Not a match**:
- a dataset or platform the answer does not name as the Genomics Research Platform — it is not unequivocally this platform.

**Why this tier**: petabyte-scale volume, continuous analytics/ML access, and deep non-portable catalog/governance all co-located in AWS (Large row).

## External Knowledge

### Large Constraints
#### DPQ_G001-L1. Petabyte-scale data volumes create economically prohibitive migration barriers
**Synopsis**: The workload's primary dataset on one provider is petabyte-scale, so transfer time, egress cost and ongoing growth make moving it prohibitive.

**Matches when the answer shows**:
- the workload's primary dataset held on one provider is petabyte-scale (or the answer gives a volume of that order).

**Not a match**:
- tens to hundreds of TB — Medium gate item 1.

**Why this tier**: at petabyte scale the transfer takes weeks (about 10–12 days per PB even at 10 Gbps), egress and cutover risk are large, and the data keeps growing during the move — operating away from the data is prohibitive; a rarely read archive that can be frozen is the weaker case.

**The agent should ask:**
- How large is the primary dataset today, and what is the monthly/annual growth rate?
- Is the data actively written to during business hours, or are there maintenance windows where writes can be frozen for cutover?
- Has the organisation estimated the total transfer duration at their available network bandwidth?
- Has the organisation costed the egress fees for a full data migration at current volumes?
- Are there physical transfer options available in the regions where the data resides?

---

#### DPQ_G001-L2. Analytics and data warehouse platforms penalise cross-provider data access, forcing co-location
**Synopsis**: Analytics or ML platforms query the data continuously on its provider, and cross-provider queries are slower, feature-limited and charged per query.

**Matches when the answer shows**:
- data warehouses, query engines, ML training or dashboards query the data frequently or continuously on the provider where it sits.

**Not a match**:
- occasional batch reads — Small gate item 2.
- a dependency on one provider-specific analytics service itself — DPQ_G003.
- consumers downstream that receive extracts — DPQ_G006.

**Why this tier**: the analytics layer follows the data, so moving the data means rebuilding the compute and analytics layer; access frequency creates pull even below petabyte scale.

**The agent should ask:**
- What analytics services currently query this data (data warehouse, query engines, ML training)?
- How do analytics workloads access the data — hourly batch, real-time streaming, ad-hoc queries?
- What is the typical query scan volume per day?
- Are there cross-cloud query capabilities already in use, and if so, what limitations have been encountered?
- Would the organisation accept degraded analytics performance during a transition period?

---

#### DPQ_G001-L3. Accumulated metadata, governance rules, and catalog configurations create migration scope beyond raw data
**Synopsis**: A provider-native data catalog and governance layer (tables, access policies, lineage, classification) is built on the data and has no portable equivalent.

**Matches when the answer shows**:
- the data is registered in a provider-native catalog with governance configured on it — e.g. governed tables, row- or column-level security, tag-based access control, lineage or classification.

**Not a match**:
- raw files in open table formats with no provider catalog or governance on top — the files move, but ask what catalog and permissions the data lake uses.

**Why this tier**: no standard catalog portability exists, so the whole governance layer must be rebuilt, which can take months and adds compliance risk.

**The agent should ask:**
- How many tables, schemas, and partitions are registered in the data catalog?
- What governance policies (row-level security, column masking, tag-based access control) are configured?
- How many teams or services consume data through the catalog?
- Is data lineage tracked, and how would lineage continuity be maintained during migration?
- What audit or compliance requirements exist around maintaining governance controls during transition?

---

### Medium Constraints
#### DPQ_G001-M1. Multi-region data replication within a provider multiplies migration coordination complexity
**Synopsis**: The workload's data is replicated across several regions of one provider, so each copy and its routing must be migrated and re-validated.

**Matches when the answer shows**:
- the data is replicated across multiple regions within the current provider (active-passive, active-active or read replicas), including region-aware routing.

**Not a match**:
- regions required by data-residency law — DPQ_G002.
- a single region with backups.

**Why this tier**: the concepts and tools exist; the per-region sequencing and consistency checks need significant coordination (adaptation, not a rebuild).

**The agent should ask:**
- How many regions is the data replicated to within the current provider?
- What is the replication topology (active-passive, active-active, read replicas)?
- Do applications route to specific regions based on user location or compliance rules?
- Can regions be migrated independently, or must all copies move together to maintain consistency?
- What is the current replication lag, and how does it affect cutover planning?

---

#### DPQ_G001-M2. Provider-specific storage lifecycle and tiering configurations create operational dependencies
**Synopsis**: The workload's data sits in provider-specific storage tiers and lifecycle rules, so archived data must be rehydrated and rules rebuilt to move.

**Matches when the answer shows**:
- a share of the data is in archive or cold tiers, OR lifecycle or automatic tiering rules manage it, and moving it would need rehydration or rebuilt rules.

**Not a match**:
- the storage API or lifecycle-rule syntax as a portability issue in itself — WCQ003.

**Why this tier**: tier concepts are analogous across providers, but rehydrating archived data at scale and recreating rules is non-trivial work.

**The agent should ask:**
- What percentage of the data is in archive or cold storage tiers?
- What lifecycle policies are configured, and how many rules exist?
- Has the organisation estimated the cost to rehydrate archived data for migration?
- How long would rehydration take for the archived data volume?
- Are intelligent tiering or auto-class features in use that would need equivalent configuration on the target?

---

#### DPQ_G001-M3. ETL/ELT pipelines embed provider-specific storage paths and service integrations
**Synopsis**: The workload's data pipelines embed provider-specific storage paths, connectors and credentials, so the integration layer must be rewritten.

**Matches when the answer shows**:
- ETL/ELT pipelines read or write the data through provider-specific storage paths, connectors, credentials or provider-native orchestration.

**Not a match**:
- pipelines whose storage paths are parameterised and run on open frameworks — less rework; ask how paths are configured.
- general service-integration patterns — WCQ004.

**Why this tier**: transformation logic is portable; connections, permissions and monitoring around it must be rebuilt for the target.

**The agent should ask:**
- How many ETL/ELT pipelines currently read from or write to the data store?
- Are pipelines built on provider-native services or open-source frameworks?
- How many unique storage path references exist across all pipeline code?
- What is the pipeline change management process — can paths be parameterised, or are they hardcoded?
- Are there pipeline dependencies that create ordering constraints on data migration?

---

### Small Constraints
#### DPQ_G001-S1. Egress cost for small-to-medium datasets is manageable through established programs
**Synopsis**: The data to move is under about 10 TB, so egress is a minor, budgetable cost, often waived for full departures.

**Matches when the answer shows**:
- the volume to transfer is under roughly 10 TB, whether moved once or read periodically.

**Not a match**:
- ongoing cross-provider reads in a multicloud design — free egress programs apply only to moving all data off a provider, so per-GB charges persist.
- a modest volume read continuously by analytics — DPQ_G001-L2.

**Why this tier**: egress at this volume is calculable, budgetable and increasingly waivable — an established path.

**The agent should ask:**
- What is the total data volume that would need to be transferred?
- Has the organisation investigated whether free egress programs apply to their situation?
- Is the migration a complete departure from the provider (qualifying for free egress programs) or a multicloud strategy where ongoing egress costs would persist?
- What is the egress budget tolerance relative to the overall migration budget?

---

#### DPQ_G001-S2. Cross-cloud dedicated interconnect services provide established bandwidth for ongoing multicloud data access
**Synopsis**: The workload needs ongoing cross-provider data access, which dedicated cross-cloud interconnects (up to 400 Gbps) can carry.

**Matches when the answer shows**:
- the workload will read data across providers on an ongoing basis AND its bandwidth or latency needs fit a dedicated interconnect, or the answer says cross-provider latency is acceptable.

**Not a match**:
- latency-critical interfaces between components — DPQ_G005.

**Why this tier**: interconnect products exist and follow standard provisioning; only the bandwidth fit must be checked.

**The agent should ask:**
- Does the workload require ongoing cross-provider data access, or is this a one-time migration?
- What sustained bandwidth does the workload's cross-provider access pattern require?
- Are dedicated interconnect services available in the regions where the workload operates?
- Has the organisation evaluated the cost of dedicated interconnect versus egress-over-internet for their access volume?
