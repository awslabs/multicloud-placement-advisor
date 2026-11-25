# WCQ002: DB-Embedded Logic

## Question
Does the data layer use database-embedded business logic or database-specific features?

## Question Goal
Determines how severely database implementation choices constrain placement. Covers business logic embedded in stored procedures, vendor-specific consistency and replication models, proprietary SQL extensions, and database-level security models. The database layer is the single largest source of migration cost.

## Scope
**Covers**: Stored procedures, triggers, and functions in proprietary syntax, database-specific consistency models, proprietary replication mechanisms, vendor-specific partitioning/sharding, database-level security models embedding authorisation logic, vendor-specific functions and data types, proprietary indexing strategies, database extensions on managed platforms, vendor-specific JSON/document handling, proprietary full-text search, SQL dialect variations, connection pooling mechanisms.
**Does not cover**: Compute infrastructure (WCQ001), storage protocols/APIs (WCQ003), service integration patterns (WCQ004), networking (WCQ005), application-level security/IAM (WCQ006), observability (WCQ007), deployment tooling (WCQ008), source access (WCQ009), licensing (WCQ010), data gravity/data volume (Data Gravity section).

## Severity Test

**This question measures**: how deeply business logic and data access patterns are embedded in database-specific features, determining how much code and architecture must change to run on a different database platform.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | Business logic lives inside the database (stored procedures, triggers, proprietary query dialects) OR the data model is inseparable from the database's partitioning/consistency primitives (single-table design, tunable consistency levels, table interleaving). Migration requires rewriting the data layer and potentially re-architecting where logic executes. | ANY ONE of: (1) business logic runs inside the database engine (stored procedures, triggers, functions — e.g. in PL/SQL or T-SQL, or partition-scoped server-side scripts); (2) the data model is built on the database's proprietary partitioning or distribution primitives (e.g. single-table design with overloaded composite keys, immutable hierarchical partition keys, interleaved parent-child tables); (3) application code selects or depends on a proprietary consistency model (e.g. several tunable consistency levels chosen per operation, propagated session tokens); (4) the data access tier is written in a proprietary query language or document type system; OR (5) the workload depends on a database feature unique to one provider with no cross-platform equivalent. | many procedures or triggers enforce integrity, cascades or audit; many access patterns are encoded in the key structure; the target has no equivalent server-side execution model. | a few procedures in a portable dialect (e.g. PL/pgSQL) moving to the same engine; access is mostly by key. |
| **Medium** | The workload uses database-specific features that have functional equivalents elsewhere but require non-trivial rework — provider-managed replication with specific RPO/RTO assumptions, PostgreSQL extensions available only on some managed services, row-level security policies in engine-specific DDL, or built-in full-text search. Migration requires replacing specific features, not rewriting the data architecture. | ALL of: (1) the answer identifies specific managed-service features, extensions, replication behaviours, engine-specific security policies or built-in search the workload depends on; AND (2) the core data model and business logic reside in application code, not in the database engine. | several such features; the features sit on a critical path (tenant isolation, DR, search ranking). | one feature with a documented equivalent on the target. |
| **Small** | The workload uses standard SQL or a portable engine with only surface-level provider differences — function name variations, connection proxy configuration, or extension version discrepancies. Migration requires systematic query translation and configuration changes using documented procedures. | ALL of: (1) standard SQL through an ORM or a portable engine (e.g., "PostgreSQL via Hibernate"); AND (2) no stored procedures or triggers; AND (3) no dependency on provider-specific managed-service features beyond connection configuration. Naming a portable engine does not on its own establish this tier — managed-service features layered on it (extensions, compatibility layers, distributed sharding) may not be portable. | much raw engine-specific SQL is embedded in the application. | all access goes through an ORM. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ002-ORG-L1. Contoso Billing Ledger: in-database logic and a partition-coupled data model on AWS
**Synopsis**: Contoso's Billing Ledger runs its business logic as stored procedures and triggers on "AWS", with a single-table, partition-coupled schema.

**Matches when the answer shows**:
- the answer names the Billing Ledger workload (Contoso's invoicing and adjustments ledger).

**What the organisation knows**:
- The ledger's core business logic — invoice calculation, cascading adjustments and the audit trail — runs inside AWS's managed relational database as stored procedures and triggers in a proprietary procedural dialect, not in the application tier.
- The schema relies on AWS's proprietary single-table/partition-key design, with multiple entity types encoded into overloaded composite keys, so the data model is inseparable from AWS's distribution mechanism.
- A prior portability spike concluded that migrating would require rewriting every stored procedure and trigger as application-tier code and re-modelling the entire schema, because no other provider offers an equivalent server-side execution model or partitioning primitive.

**Not a match**:
- a ledger or billing system the answer does not name as the Billing Ledger (e.g. "our finance database") — it is not unequivocally this workload.
- other Contoso workloads.

**Why this tier**: in-database business logic plus a partition-coupled data model means a data-layer rewrite to move (Large row).

**The agent should ask:**
- For the Billing Ledger, where does its business logic and data model live — stored procedures and triggers in the database, a schema built on provider partition keys, managed-service features with logic in application code, standard SQL through an ORM, or something else?

## External Knowledge

### Large Constraints
#### WCQ002-L1. Stored procedures, triggers, and functions in proprietary or absent procedural models
**Synopsis**: Business logic runs as in-database procedural code (procedures, triggers, functions) whose execution model differs or is absent on other databases.

**Matches when the answer shows**:
- business logic, validation, cascading operations or audit trails run inside the database as stored procedures, triggers or functions, AND
- that code is in a proprietary dialect (e.g. PL/SQL, T-SQL, SQL PL) OR in a server-side model the target lacks or scopes differently (e.g. single-language, partition-scoped, time-bounded scripts; triggers disabled in distributed mode).

**Not a match**:
- logic only in the application tier with the database used for storage.

**Why this tier**: procedural code cannot be translated mechanically; moving means re-architecting where logic executes and how transactions and integrity are bounded (Large row).

**The agent should ask:**
- How many stored procedures, triggers, and functions does the workload use? What business logic do they implement (validation, audit, cascading, computation)?
- Does the workload rely on triggers for data integrity enforcement or event-driven side effects?
- Is procedural code in a proprietary dialect (PL/SQL, T-SQL, SQL PL) or a portable one (PL/pgSQL)?
- If the database is NoSQL, is server-side logic implemented through the database's native stored procedure model, or through a change-capture stream plus external compute pattern?

#### WCQ002-L2. Proprietary data modelling patterns tied to partition key and access pattern design
**Synopsis**: The data model is built on proprietary partitioning primitives (overloaded keys, immutable partition paths, interleaved rows) with no equivalent elsewhere.

**Matches when the answer shows**:
- the schema encodes several entity types and relationships into overloaded composite partition/sort keys (single-table design), OR
- an immutable partition key path chosen at creation, with hierarchical sub-partitioning, is central to the architecture, OR
- related rows are physically co-located through table interleaving on a primary-key hierarchy.

**Not a match**:
- a normalised relational schema that simply has a partitioned large table.
- key-value access with one entity type per table and no overloaded keys — ask how many access patterns the keys encode.

**Why this tier**: the data model is inseparable from the distribution mechanism; moving means a new data architecture (Large row).

**The agent should ask:**
- Does the workload use single-table design or composite key overloading to encode multiple entity types?
- Are partition keys immutable and central to the data architecture?
- Does the schema use table interleaving or physical co-location of related rows?
- How many access patterns are encoded in the key structure (overloaded secondary indexes, composite sort keys)?
- What would the data model look like as a normalised relational schema or as a document collection?

#### WCQ002-L3. Proprietary consistency models with multiple tunable levels
**Synopsis**: Application code is designed around one database's consistency model (tunable levels, session tokens, clock-based global ordering).

**Matches when the answer shows**:
- the application chooses consistency per operation from a set of levels (e.g. strong, bounded staleness, session, consistent prefix, eventual), OR
- it propagates consistency session tokens between tiers, OR
- it relies on globally synchronous external consistency for distributed transactions, or on per-request strong/eventual toggling across regions.

**Not a match**:
- default consistency used everywhere with no per-operation choice — ask which reads must be strong.
- read-replica lag tolerance with no consistency level in code — WCQ002-M1.

**Why this tier**: consistency assumptions run through every read path; changing the model means re-evaluating each one (Large row).

**The agent should ask:**
- Does the application explicitly select consistency levels per operation (e.g., strong reads for financial transactions, eventual for analytics)?
- Are session tokens or consistency session guarantees propagated between service tiers?
- Does the workload depend on consistency guarantees between specific regions (e.g., read-your-writes in a specific region)?
- What anomalies would the business tolerate if consistency were downgraded (stale reads, out-of-order visibility)?

#### WCQ002-L4. Proprietary query languages and SQL dialects for non-relational access
**Synopsis**: The data access tier is written in a SQL-like but proprietary query language whose semantics and functions do not carry over.

**Matches when the answer shows**:
- queries are written in a provider-specific dialect or SQL-like language for non-relational data (e.g. lacking DDL, JOINs or standard UPDATE/DELETE, or with proprietary struct, array, safe-cast or type-checking functions), AND
- a query layer (embedded or generated) depends on it. SQL-like syntax is not evidence of portability.

**Not a match**:
- standard SQL through an ORM — Small row.
- engine function-name differences in otherwise standard SQL — WCQ002-S1.
- a data access layer that already abstracts the dialect — ask whether queries are embedded or abstracted.

**Why this tier**: the data access tier must be rewritten, scaled by how many unsupported operations and query patterns the workload uses (Large row).

**The agent should ask:**
- What query language does the workload use? Is it standard SQL, or a provider-specific dialect?
- How many distinct query patterns exist in the codebase? Are they generated dynamically or defined statically?
- Does the application use provider-specific functions, operators, or type-checking constructs in queries?
- Does the workload depend on JOINs, aggregation, stored procedures, or DDL/UPDATE/DELETE semantics that the query language does not support?
- Is there a data access layer or ORM that abstracts the query dialect, or is SQL embedded directly?

#### WCQ002-L5. Proprietary NoSQL document models and type systems
**Synopsis**: Data access is built on one NoSQL database's document model and type system (typed wire format, set types, auto-indexing, RU cost model).

**Matches when the answer shows**:
- the application uses proprietary attribute types or wire-format type descriptors (e.g. string/number/binary sets with no JSON equivalent), expression-based filters, projections and conditions, OR
- it relies on a document model with automatic indexing of every property, request-based capacity units as the cost model or partition-scoped atomic transactions — automatic indexing is a hidden dependency, since every query path assumes an index.

**Not a match**:
- plain JSON documents accessed by key through a portable driver.
- a portable document API offered by several providers — ask which API and types are used.

**Why this tier**: serialisation, query expressions, type mapping and cost patterns all have to be rewritten (Large row).

**The agent should ask:**
- Does the workload use proprietary data types that don't map directly to JSON (e.g., set types, binary attributes)?
- How deeply does the application's data access code depend on the wire protocol format?
- Are expression-based filters, projections, and conditions used extensively, or is access primarily by key?
- How many application-level SDKs or ORMs wrap the database's native API?

#### WCQ002-L7. Provider-exclusive database features with no cross-platform equivalent
**Synopsis**: The workload uses a database feature unique to one provider (dual-access JSON/relational views, ledger tables, wire-protocol compatibility layers).

**Matches when the answer shows**:
- the workload depends on a database feature documented as unique to one provider, e.g. views exposing the same data as both documents and SQL tables, tamper-evident cryptographically verified ledger tables, or a managed layer accepting another engine's wire protocol and dialect on top of a different engine, AND
- a business requirement, query, API or compliance process depends on it.

**Not a match**:
- a feature with documented equivalents elsewhere — Medium row (e.g. WCQ002-M8).
- a unique feature enabled but unused — ask what depends on it.

**Why this tier**: moving means abandoning the capability or redesigning around its absence.

**The agent should ask:**
- Does the workload use any database feature that is explicitly documented as unique to the provider (dual-access views, ledger tables, wire-protocol compatibility layers)?
- If so, what business requirement does this feature serve — could that requirement be met differently?
- Which specific queries, APIs, or compliance processes depend on this feature, and what degree of functional or operational degradation would be acceptable if it were removed?
- Is the team aware of the lock-in implications of these features, or were they adopted opportunistically?

### Medium Constraints
#### WCQ002-M9. Database-embedded authorisation logic coupled to provider identity systems
**Synopsis**: Authorisation is enforced in the database through database roles bound to the provider's identity system, as a standalone set of role and policy bindings.

**Matches when the answer shows**:
- data access control is enforced at the database layer through database roles bound to the provider's identity principals (an IAM principal binding plus a database role grant), AND
- those bindings are separable from the data model — a set of role/policy definitions that can be translated to another identity system.

**Not a match**:
- authorisation only in the application layer.
- IAM conditions scoped to partition key values or attributes, or time-limited identity-scoped resource tokens — the authorisation is inseparable from the data model and is re-architected with it (Large gate, via WCQ002-L2).
- engine row-level security with no provider identity coupling — WCQ002-M4.

**Why this tier**: role/IAM bindings translate as a specific feature; the surrounding data model and logic are largely unaffected.

**The agent should ask:**
- Is authorisation logic implemented in the database layer (row-level security policies, resource tokens, IAM conditions) or in the application layer?
- Does the workload use the database's native fine-grained access control to enforce multi-tenant isolation?
- Is the authorisation model coupled to partition keys or identity-scoped tokens, or is it a standalone set of role/policy bindings translatable to another IAM system?
- Are database security policies coupled to a specific identity provider (cloud IAM, directory service)?
- How many security policies exist, and how are they modified?

#### WCQ002-M1. Proprietary replication mechanisms and storage architectures
**Synopsis**: The workload's RPO, RTO, replica lag and failover assume one database's replication architecture.

**Matches when the answer shows**:
- the workload depends on provider-managed replication guarantees (e.g. storage-level multi-zone replication, consensus-voted synchronous writes, asynchronous cross-region replication) through specific RPO/RTO, replica lag or failover-without-data-loss assumptions, AND
- operational procedures, DR plans or read-scaling are built on those guarantees.

**Not a match**:
- replication with no stated guarantees the workload relies on — ask what RPO/RTO is required.
- cross-region consistency levels chosen in application code — WCQ002-L3.

**Why this tier**: the mechanism is transparent to code, but DR, failover and read-scaling must be re-validated on the target.

**The agent should ask:**
- What RPO and RTO does the workload require? Are these documented SLAs or operational assumptions?
- Does the application read from replicas and depend on specific replica lag bounds?
- Is the workload deployed multi-region? If so, does it require cross-region consistency or is eventual acceptable?
- Are disaster recovery procedures built around provider-specific failover mechanisms?

#### WCQ002-M2. Proprietary conflict resolution in multi-region write configurations
**Synopsis**: Multi-region writes rely on one database's conflict model (last-writer-wins, custom merge procedures, or no conflicts by design).

**Matches when the answer shows**:
- the workload writes in several regions, AND
- it relies on a specific conflict-resolution model: last-writer-wins on system or custom timestamps, custom merge procedures, region-scoped ACID, or the absence of conflicts guaranteed by synchronous replication.

**Not a match**:
- single-region writes with read replicas — WCQ002-M1.

**Why this tier**: the conflict approach must be adapted, especially for non-idempotent operations (counters) under last-writer-wins.

**The agent should ask:**
- Is the workload deployed with multi-region writes? If so, how are write conflicts handled?
- Does the application use custom conflict resolution logic (merge procedures, application-side reconciliation)?
- Does the workload rely on the absence of conflicts (guaranteed by synchronous replication)?
- Are there non-idempotent operations (counters, increments) that could produce incorrect results under last-writer-wins?

#### WCQ002-M3. Provider-specific database extensions with inconsistent availability across managed services
**Synopsis**: The workload depends on a PostgreSQL extension available on only some managed services (e.g. time-series, anonymisation, columnar, special vector indexes).

**Matches when the answer shows**:
- the workload depends on an engine extension that is available on this provider's managed service but not on the target's (e.g. time-series hypertables, anonymisation, columnar acceleration, specialised nearest-neighbour indexes), for functionality that matters.

**Not a match**:
- widely available extensions whose difference is version or enablement — WCQ002-S3.
- "we use PostgreSQL, so we're portable" with no extension inventory — ask which extensions are used.

**Why this tier**: the SQL stays portable, but extension-backed features need replacing.

**The agent should ask:**
- Which PostgreSQL extensions does the workload use? Are they from the core PostgreSQL distribution or provider-specific additions?
- Are any extensions critical to the workload's functionality (spatial queries via PostGIS, time-series via TimescaleDB, vector search via pgvector)?
- Has the team verified that required extensions are available on the target managed PostgreSQL service, at a compatible version?

#### WCQ002-M4. Row-level security policy model divergence across database engines
**Synopsis**: Row-level security policies are written in one engine's policy DDL; moving engines means rewriting every policy.

**Matches when the answer shows**:
- the workload enforces row-level filtering (e.g. tenant isolation) through engine policies (security policy objects with filter/block predicates, or per-table per-command USING/WITH CHECK policies), AND
- the target uses a different engine.

**Not a match**:
- the same engine on another provider's managed service — the policies port as-is.
- policies bound to the provider's identity system — WCQ002-M9.

**Why this tier**: the concept carries over but the DDL, lifecycle and privilege model must be rewritten.

**The agent should ask:**
- Does the workload implement row-level security for multi-tenant isolation or data access control?
- What database engine implements the RLS policies (T-SQL security policies, PostgreSQL CREATE POLICY, or provider-specific mechanisms)?
- How many RLS policies exist, and how complex are the predicate functions?
- Would moving RLS logic to the application layer be feasible as a migration strategy?

#### WCQ002-M5. Proprietary full-text search integrated into cloud-native databases
**Synopsis**: Search runs inside the database (proprietary tokenisers, search index DDL, BM25 or hybrid text-vector scoring) rather than in a separate service.

**Matches when the answer shows**:
- full-text search is implemented with database-native features: tokenisation functions, token-list column types, search index DDL, in-index relevance scoring or hybrid text/vector search, AND
- queries run in the same context as the data.

**Not a match**:
- search in a separate external search service — loosely coupled; ask how search is wired.
- simple LIKE or prefix matching.

**Why this tier**: the target's native search, an external service, or a rebuild replaces it; the data model stays.

**The agent should ask:**
- Does the workload use full-text search? Is it implemented via database-native features or an external search service?
- How complex is the search implementation (simple keyword matching, ranked results, fuzzy search, faceted search)?
- Is search tightly coupled to the database (same query context) or loosely coupled (separate index, separate query)?
- Would adopting an external search service be acceptable for the migration target?

#### WCQ002-M6. Vendor-specific JSON/document handling in relational databases
**Synopsis**: Queries depend on one engine's JSON handling (binary JSON operators, jsonpath, inverted indexes, typed structs and arrays).

**Matches when the answer shows**:
- semi-structured data is stored as JSON or nested types in a relational database, AND
- queries rely deeply on engine-specific JSON operators, path queries, containment checks, JSON indexes or nested struct/array access (e.g. UNNEST).

**Not a match**:
- shallow JSON use (simple key extraction) — WCQ002-S1.
- dual JSON-relational views unique to one vendor — WCQ002-L7.

**Why this tier**: queries and possibly the data model need restructuring when crossing engines.

**The agent should ask:**
- Does the workload store semi-structured data as JSON in a relational database? How deeply are JSON-specific operators and functions used in queries?
- Are JSON columns indexed (GIN, generated columns, automatic indexing)?
- Does the workload rely on engine-specific JSON functions that differ between engines?
- Is the JSON usage shallow (simple key extraction) or deep (path queries, containment checks, aggregation over JSON arrays)?

#### WCQ002-M7. Analytics warehouse UDFs coupled to provider-specific infrastructure
**Synopsis**: Warehouse user-defined functions and procedural scripts run in one provider's execution model (serverless-invoking UDFs, sandboxed languages).

**Matches when the answer shows**:
- the analytics workload uses warehouse user-defined functions that call the provider's serverless compute or run in its sandboxed language environment, OR
- it uses the warehouse's proprietary procedural scripting (variables, loops, conditionals).

**Not a match**:
- pure standard SQL analytics with no UDFs.

**Why this tier**: UDFs cannot be translated mechanically, but they are bounded components of a pipeline, not the data architecture.

**The agent should ask:**
- Does the analytics workload use user-defined functions? In what languages are they written?
- Do UDFs call external services (serverless functions, ML endpoints) or are they pure computation?
- How many UDFs exist, and are they used in critical data pipelines or ad-hoc queries?
- Does the workload use the warehouse's procedural scripting extensions (variables, loops, stored procedures)?

#### WCQ002-M8. Provider-specific graph, temporal, and specialised database capabilities in SQL engines
**Synopsis**: The workload uses specialised SQL-engine capabilities in proprietary syntax (graph node/edge tables, system-versioned temporal tables, in-transaction CDC).

**Matches when the answer shows**:
- the workload uses graph node/edge tables with a proprietary pattern-matching clause, OR
- system-versioned temporal tables with point-in-time query syntax, OR
- built-in change streams captured synchronously within the originating transaction.

**Not a match**:
- a feature unique to one provider with no equivalent anywhere — WCQ002-L7.
- CDC via an external log-reading tool — ask how change capture works.

**Why this tier**: each has equivalents elsewhere or an external service, but DDL and query syntax must be rewritten.

**The agent should ask:**
- Does the workload use graph queries, temporal tables, or built-in change data capture?
- If using graph capabilities, how complex is the graph model (how many node/edge types, how deep are traversals)?
- Is temporal data queried (point-in-time analysis) or primarily used for audit?
- Is CDC used to feed downstream systems? What are the delivery semantics and latency requirements?

### Small Constraints
#### WCQ002-S1. SQL function and syntax variations across database engines
**Synopsis**: Queries use engine-specific function names and syntax (string aggregation, dates, casts, sequences, spatial methods) with documented translations.

**Matches when the answer shows**:
- the workload's SQL uses engine-specific functions or syntax (string aggregation, date formatting, type casting, null handling, auto-increment or sequence mechanisms, spatial method calls), AND
- no in-engine business logic or proprietary data model.

**Not a match**:
- a proprietary query language rather than function differences — WCQ002-L4.

**Why this tier**: systematic, documented query translation, smaller still behind an ORM (Small row).

**The agent should ask:**
- Are queries generated dynamically by an ORM or written as raw SQL? ORMs abstract function-level differences.
- Does the workload use engine-specific functions extensively (string aggregation, date functions, spatial methods)?
- Is there a query abstraction layer that could be retargeted, or is SQL embedded throughout the application?
- If queries are generated dynamically, what volume and variety of dynamic SQL does the workload produce, and how much of it depends on engine-specific functions?

#### WCQ002-S2. Connection pooling and proxy mechanisms
**Synopsis**: The workload connects through a provider-managed connection proxy (pooling, IAM auth, TLS) that portable poolers can replace.

**Matches when the answer shows**:
- the workload uses a provider-managed database proxy for connection pooling, IAM authentication, secrets integration or TLS termination.

**Not a match**:
- "we can just change the connection string" offered as the whole portability story — consistency, partitioning, procedural code and dialect are not connection settings; ask what else the data layer depends on.

**Why this tier**: reconfigure connection strings, replace the auth mechanism, deploy standard pooling (Small row).

**The agent should ask:**
- Does the workload use a provider-managed connection proxy? If so, is it primarily for connection pooling, or also for IAM authentication and secrets management?
- Are there serverless or autoscaling database configurations where connection management is handled differently?
- Would standard pooling middleware (application-level or third-party connection poolers) be acceptable?

#### WCQ002-S3. PostgreSQL extension configuration differences across managed services
**Synopsis**: Common PostgreSQL extensions exist on most managed services but differ in version, inventory and enablement; availability must be verified.

**Matches when the answer shows**:
- the workload uses widely available engine extensions (e.g. spatial, vector, statement statistics, audit), AND
- the difference across managed services is version, enablement flags or parameter configuration.

**Not a match**:
- an extension available on only some managed services — WCQ002-M3.

**Why this tier**: configuration-level, documented per provider; needs verification, not rework (Small row).

**The agent should ask:**
- Does the target managed PostgreSQL service support each extension the workload requires, and at what version?
- Are the required extension versions compatible across the source and target managed PostgreSQL services?
- Are any extensions used with provider-specific configuration that may not be available elsewhere?
