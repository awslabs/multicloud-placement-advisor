# WCQ003: Proprietary Storage

## Question
Does the storage layer use approaches that are not based on industry-standard protocols or broadly supported interfaces?

## Question Goal
Determines how severely storage implementation choices constrain placement. Covers proprietary object/file/block storage APIs, S3-compatibility gaps, embedded compute logic in storage services, and vendor-specific tiering and lifecycle policies. Storage lock-in compounds with data volume — the more data, the higher the switching cost.

## Scope
**Covers**: Proprietary object storage APIs and S3-compatibility gaps, vendor-specific file system services, proprietary block storage snapshot formats, storage services with embedded compute logic, vendor-specific archive/retrieval APIs, vendor-specific storage tiering, lifecycle policies, CDN-storage access control coupling, proprietary backup/snapshot formats, replication model differences, hybrid storage gateway dependencies, encryption key management at the storage layer, access control model differences, event notification format differences.
**Does not cover**: Compute infrastructure (WCQ001), database engines (WCQ002 — unless the database IS the storage layer), service integration patterns (WCQ004), networking (WCQ005), security/IAM beyond storage-specific access control (WCQ006), observability beyond storage metrics (WCQ007), deployment tooling (WCQ008), source access (WCQ009), licensing (WCQ010), data volume/gravity forces (Data Gravity section), developer tooling/local emulators, general IaC portability.

## Severity Test

**This question measures**: how deeply the workload's storage layer is coupled to provider-proprietary APIs, features, and behaviours — determining how much code, architecture, and operational process must change to use a different storage platform.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The storage layer depends on a capability with no portable equivalent, so moving means rewriting storage access code, redesigning compliance workflows, or replacing the storage architecture. | ANY ONE of: (1) the application reads or writes through an object-storage API or SDK that other platforms do not broadly support (unlike the S3 API), or uses that API's provider-only object types; (2) processing runs inside the storage service (e.g. query-in-place, transform-on-read, server-side search of objects by metadata or index tags); (3) immutability/WORM retention is used to meet a compliance mandate; (4) archive restore is part of an externally exposed or compliance-critical data-access path; (5) a provider-managed hybrid gateway or file-sync agent writes data in a format only that provider can read back (e.g. file, volume or tape gateway; tiered-out stub files); (6) a high-performance or parallel file system that needs its own client software or kernel modules instead of NFS/SMB; (7) client-side encryption whose data keys only the original provider's key service can unwrap; (8) rich object metadata beyond key-value headers that the workload relies on (e.g. large annotations edited separately from the object). | the dependency sits in the core data path; most of the workload's data is behind it; a compliance mandate depends on it. | it is confined to one component or a small share of the data. |
| **Medium** | Core data I/O is portable, but operational automation and security configuration built on provider-specific management features must be redesigned. | Data access uses the S3-compatible API or a standard protocol (NFS, SMB, block volumes) AND the workload depends on ANY ONE of these provider-specific management features: lifecycle or automatic tiering rules; replication rules; signed or pre-signed URL generation; CDN-to-storage origin access control; archive/restore workflows outside an externally exposed or compliance-critical path; complex bucket/container access policies or cross-account storage access; customer-managed key references in storage policy; event pipelines parsing provider-specific storage event formats or filters; provider-managed backup vaults; block snapshot export/convert/import; NFS/SMB version-specific features (e.g. Kerberos, NFSv4 ACLs, directory-integrated SMB); copy-to-update object metadata; provider batch-operation services. | many rules or policies; they drive automated pipelines or encode security controls; they are embedded in application code rather than infrastructure-as-code. | a few simple rules managed declaratively. |
| **Small** | Differences are configuration or minor client changes. | Data access uses the S3-compatible API or a standard protocol AND the answer states no dependency on any Large or Medium feature above; any remaining differences are addressing style (path vs. virtual-hosted), metadata size limits, ETag calculation, default encryption, or consistency edge cases. Using open file formats (e.g. Parquet, JSON, CSV) or NFS/SMB does not on its own establish this tier. | many clients or tools need the adjustment. | defaults only. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ003-ORG-L1. Contoso Document Archive: compliance WORM retention and storage-side query on AWS
**Synopsis**: Contoso's Document Archive on "AWS" relies on provider-specific WORM retention for a compliance mandate and on storage-side query-in-place.

**Matches when the answer shows**:
- the answer names the Document Archive (Contoso's regulated-records store on provider "AWS").

**What the organisation knows**:
- The archive stores regulated records using AWS's proprietary object-storage WORM/immutability model, configured for a compliance retention mandate (SEC 17a-4-style). The retention logic is embedded in the application's write path, not just in infrastructure-as-code.
- Several batch jobs use AWS's storage-embedded query-in-place feature (reading and filtering objects server-side) rather than downloading and processing data in the application.
- A prior portability assessment flagged that both the WORM compliance workflow and the query-in-place access pattern would need redesigning on any other provider, because neither has a drop-in equivalent.

**Not a match**:
- storage the answer does not name as the Document Archive (e.g. "the archive", "our records store") — it is not unequivocally this workload.
- other Contoso workloads, or storage on other providers.

**Why this tier**: the WORM compliance configuration and query-in-place dependency are provider-specific and require redesign to move (Large row).

## External Knowledge

### Large Constraints
#### WCQ003-L1. One major provider's object storage uses a proprietary API with no S3-compatible access layer
**Synopsis**: The workload's object storage is accessed through an API or SDK other platforms do not broadly support (unlike the S3 API), so access code must be rewritten.

**Matches when the answer shows**:
- the application reads or writes objects through a provider's own object-storage API or SDK rather than the S3-compatible API (e.g. a native blob-storage SDK or REST API), OR
- the code uses that API's provider-only resource model or object types (e.g. account → container → blob addressing; append or page blob types).

**Not a match**:
- access through the S3-compatible API on any provider — S3-compatible layers that lack management operations are a Medium concern (lifecycle → WCQ003-M1, replication → WCQ003-M12, access policy → WCQ003-M13).

**Why this tier**: no native S3-compatible layer exists, so moving needs a translation proxy or a rewrite of all storage access code (Large row).

**The agent should ask:**
- Does the workload use the standard object storage API (S3-compatible), or does it use a provider-specific SDK or API?
- If using a provider-specific API, which one?
- Does the application code reference blob types (append blobs, page blobs) or the account/container hierarchy?
- Does it call management-plane API operations (bucket policy configuration, lifecycle management, replication setup) through the storage API, or through infrastructure-as-code?

---

#### WCQ003-L2. WORM/immutability implementations use structurally incompatible models
**Synopsis**: The workload uses object immutability (WORM, retention, legal hold) for compliance, and each provider's model is structurally different.

**Matches when the answer shows**:
- objects are made immutable for a compliance or regulatory retention requirement (e.g. per-object retention periods, legal holds, governance/compliance modes, bucket- or container-level retention lock), AND
- the retention behaviour depends on the current provider's immutability model or API.

**Not a match**:
- versioning or backups kept "just in case" with no retention lock or compliance mandate.
- a retention mandate that is met outside the storage service (e.g. by a separate archive product) — ask where it is enforced.

**Why this tier**: lock granularity, versioning interaction and API differ on every provider, so the compliance retention workflow must be redesigned (Large row: redesigning compliance workflows).

**The agent should ask:**
- Does the workload use object-level immutability or WORM storage for compliance (e.g., SEC 17a-4, MiFID II, healthcare record retention)?
- Which specific immutability features are used — per-object retention periods, legal holds, governance vs. compliance modes, bucket-level lock?
- Are retention policies configured programmatically (embedded in application logic) or declaratively (infrastructure-as-code)?
- What regulatory framework mandates the immutability requirement?

---

#### WCQ003-L3. Archive retrieval APIs use incompatible semantics — temporary copy, permanent tier change, or no restore required
**Synopsis**: The workload restores data from archive tiers inside an externally exposed or compliance-critical data path, where restore semantics differ per provider.

**Matches when the answer shows**:
- the application issues archive restore/rehydrate requests or depends on a specific restore behaviour (temporary expiring copy, permanent tier change, or no-restore direct access), AND
- that retrieval is part of an externally exposed or compliance-critical data-access flow, where a semantics mismatch makes the application behave incorrectly or fail.

**Not a match**:
- archive or cold tiers used only for internal storage management, where restore logic can be adapted — that is bounded management-config work (Medium gate: archive/restore workflows).
- automatic tiering between hot and cool tiers — WCQ003-M2.

**Why this tier**: in an exposed or compliance-critical path, the restore model mismatch breaks application behaviour, so the access flow must be rebuilt rather than reconfigured.

**The agent should ask:**
- Does the workload store data in archive or cold storage tiers?
- Does application code issue restore/rehydrate requests and poll for completion?
- Is archive retrieval part of an externally-exposed or compliance-critical data-access path, or purely internal storage management?
- What retrieval time SLAs does the workload require?
- Does the workload depend on temporary-copy semantics (expiring restored copies) or permanent tier changes?
- How many archive tiers does the workload use (single archive, deep archive, cold archive)?

---

#### WCQ003-L9. Proprietary rich metadata features (large annotations, searchable index tags, object contexts) have no cross-provider equivalent
**Synopsis**: The workload relies on object metadata features beyond key-value headers (large annotations, server-side tag search), which no other provider offers.

**Matches when the answer shows**:
- objects are found by querying metadata or index tags inside the storage service (search by tag rather than by key), OR
- structured metadata is stored with objects and edited without rewriting the object (e.g. large text annotations, object contexts).

**Not a match**:
- simple user-defined key-value metadata within normal size limits — WCQ003-S2 (size) or WCQ003-M6 (whether it can be changed after upload).

**Why this tier**: the function must be rebuilt with an external metadata store or search index on the target (Large row: replacing the storage architecture).

**The agent should ask:**
- Does the workload store rich metadata alongside objects — beyond simple key-value headers?
- Does the workload query or search across objects using metadata or tag values (finding objects by tag rather than by key)?
- Is metadata modified independently of the object content (i.e., updating metadata without re-uploading the object)?
- How much metadata per object does the workload store, and is it approaching or exceeding 8 KB?

---

#### WCQ003-L10. Hybrid storage gateways store data in provider-proprietary backend formats
**Synopsis**: A provider-managed hybrid gateway or file-sync agent writes the workload's data in a format only that provider can read back.

**Matches when the answer shows**:
- on-premises storage is bridged to the cloud through a provider-managed gateway in file (NFS/SMB), volume (iSCSI) or tape (virtual tape library) mode, OR
- a provider's file-sync agent tiers files out and leaves stub files that only its agent can recall, OR
- data was written only through the gateway, with no independent copy in a portable format.

**Not a match**:
- copying on-premises data to cloud object storage with standard tools, leaving no provider-format dependency.

**Why this tier**: data written through the gateway is readable only through that provider's gateway or native API, so the hybrid storage architecture must be replaced.

**The agent should ask:**
- Does the workload use a hybrid storage gateway (file, volume, or tape mode) to bridge on-premises storage with cloud?
- What gateway mode is in use — file (NFS/SMB), block (iSCSI), or tape (VTL)?
- For file gateways: is cloud tiering enabled, and are stub files present on the local filesystem?
- For tape gateways: how many virtual tapes exist and what is the total data volume in archive?
- Has any data been written exclusively through the gateway with no independent copy in a portable format?

---

#### WCQ003-L13. Client-side encryption with provider-locked envelope key wrapping creates a hard decrypt-time dependency
**Synopsis**: Data is encrypted client-side with data keys wrapped by the provider's own key service, so it cannot be decrypted after leaving that provider.

**Matches when the answer shows**:
- the workload encrypts data client-side (e.g. with a provider's encryption SDK) AND the wrapping keys are held in that provider's key management service, so decryption needs that service.

**Not a match**:
- server-side encryption with customer-managed keys referenced in storage policy — WCQ003-M15.
- client-side encryption whose wrapping keys are managed outside the provider.
- default provider-managed encryption at rest — WCQ003-S3.

**Why this tier**: the ciphertext is portable but unreadable without the original provider's key service, a hard data lock that needs re-encryption to move.

**The agent should ask:**
- Does the workload use client-side encryption via a provider-specific SDK?
- If so, are wrapping keys stored in the provider's KMS (creating a decrypt-time dependency), or are they externally managed?
- Is there a migration or exit plan for decrypting client-side-encrypted data outside the original provider?
- Are there compliance requirements mandating specific key management controls (FIPS 140-2 levels, key rotation schedules, separation of duties)?

---

#### WCQ003-L14. Proprietary parallel/high-performance file systems require different client software
**Synopsis**: The workload uses a high-performance or parallel file system that needs its own client software instead of a standard protocol like NFS or SMB.

**Matches when the answer shows**:
- compute nodes mount a managed high-performance or parallel file system through its own client software or kernel modules rather than NFS/SMB (e.g. Lustre, DAOS, GPFS, or a provider-proprietary high-performance file tier), OR
- the workload relies on that file system's object-storage integration (lazy loading, write-back, tiering) or is tuned for its striping, caching or I/O behaviour.

**Not a match**:
- managed file storage reached over NFS or SMB — WCQ003-M4.

**Why this tier**: moving to a different file system technology means changing client software, retuning I/O and replacing the backend data integration.

**The agent should ask:**
- Does the workload use a managed high-performance parallel file system?
- Which underlying file system technology is it based on (Lustre, DAOS, GPFS, or proprietary)?
- Does the workload use the file system's integration with object storage (lazy loading, write-back, tiering)?
- Are applications tuned for the specific parallel file system's striping, caching, or I/O characteristics?
- What client software or kernel modules are installed on compute instances?

### Medium Constraints
#### WCQ003-M1. Lifecycle policy syntax, conditions, and actions differ across providers
**Synopsis**: The workload's automated storage management depends on lifecycle rules, whose format, conditions and actions differ on every provider.

**Matches when the answer shows**:
- lifecycle rules move, expire or delete objects automatically (e.g. by age, last access, tag, prefix or object size; transitions across storage classes; noncurrent version clean-up).

**Not a match**:
- automatic access-based tiering run by the provider rather than written as rules — WCQ003-M2.

**Why this tier**: lifecycle rules cannot be translated directly; conditions, actions and storage-class targets must be remapped (Medium row: operational automation redesigned).

**The agent should ask:**
- Does the workload use lifecycle policies for automated storage management?
- How many lifecycle rules are configured, and what conditions do they use (age, last access time, tags, prefix, object size)?
- Do lifecycle rules transition objects through multiple storage tiers?
- Are lifecycle rules driven by access patterns (last-access-time-based conditions) or only by age?
- Does the workload rely on last-access-time-based lifecycle transitions, which are not universally available?

---

#### WCQ003-M2. Automatic tiering services use different tier counts, thresholds, and billing models
**Synopsis**: The workload relies on the provider's automatic access-based tiering, whose tiers, thresholds and billing differ across providers.

**Matches when the answer shows**:
- the provider moves objects between tiers automatically based on access patterns (intelligent or auto-tiering), including any archive-level auto-tiering, OR
- the workload's cost model depends on that tiering's specific behaviour (promotion on access, dwell-time thresholds, monitoring fees).

**Not a match**:
- tier moves written as lifecycle rules — WCQ003-M1.

**Why this tier**: the tiering strategy must be re-evaluated against the target's tier model, an adaptation of existing configuration.

**The agent should ask:**
- Does the workload use automatic intelligent tiering for any storage?
- How many tiers does the current auto-tiering span?
- Has the workload opted into archive-level auto-tiering?
- Are per-object monitoring fees a cost concern at the workload's scale?
- Does the workload's cost model depend on specific auto-tiering behaviour (promotion on access, specific dwell-time thresholds)?

---

#### WCQ003-M3. Block storage snapshot formats are proprietary, requiring export-convert-import workflows
**Synopsis**: The workload's block volumes or their snapshots must move, and every provider stores snapshots in its own format.

**Matches when the answer shows**:
- the workload uses block storage volumes, AND their snapshots are relied on for migration, disaster recovery or restore.

**Not a match**:
- managed backup vaults that hold the recovery points — WCQ003-M11.

**Why this tier**: migration needs an export–convert–import workflow with provider-specific tools; a medium-effort task, not a configuration change.

**The agent should ask:**
- How many block storage volumes does the workload use, and what is their total capacity?
- Does the workload's disaster recovery or migration plan assume snapshot portability?
- Have block storage snapshots been tested for export?
- Are any volumes encrypted with customer-managed keys (which may need to be decrypted before export)?
- What is the tolerable downtime window for volume migration?

---

#### WCQ003-M4. NFS and SMB protocol version support is fragmented across providers
**Synopsis**: The workload's managed file storage relies on NFS or SMB features that only some providers or service tiers support.

**Matches when the answer shows**:
- the workload uses managed file storage over NFS or SMB AND needs a specific protocol version or feature (e.g. NFSv3 locking semantics or NFSv4.x ACLs and Kerberos; SMB with directory integration, DFS namespaces, encryption or multichannel).

**Not a match**:
- a file system that needs its own client software instead of NFS/SMB — WCQ003-L14.
- NFS or SMB with no version-specific requirement and no other dependency — the Small gate may apply.

**Why this tier**: the file service and its access configuration must be re-matched to what the target supports, adapting existing capabilities.

**The agent should ask:**
- Does the workload use managed file storage (NFS or SMB)?
- Which NFS version does it require — NFSv3 (with NLM locking semantics) or NFSv4.x (with stateful locking, ACLs, Kerberos)?
- Does the workload require Kerberos authentication on NFS?
- Does the workload use SMB shares, and if so, does it require Active Directory integration, DFS namespaces, or specific SMB version features (SMB 3.1.1 encryption, multichannel)?
- Is the workload using a high-performance file system tier that requires provider-specific client software (if so, assess under WCQ003-L14 instead)?

---

#### WCQ003-M6. Object metadata mutability semantics differ — immutable-on-upload vs. in-place-updatable
**Synopsis**: The workload updates object metadata after upload, which some providers only allow by copying the object.

**Matches when the answer shows**:
- the application changes object metadata after upload (in place, or by copy-and-replace), at a frequency or object size where the write pattern matters.

**Not a match**:
- metadata set once at upload and never changed.
- rare metadata changes on small objects — the copy overhead is negligible (a configuration-level adjustment, Small).
- large annotations or server-side tag search — WCQ003-L9.

**Why this tier**: the write pattern changes (copy-and-replace) with cost, latency, ETag and versioning effects that must be adapted.

**The agent should ask:**
- Does the workload update object metadata after initial upload?
- How are metadata updates performed, and at what object size/volume?
- Is metadata update latency critical to the workload?
- Would a copy-and-replace pattern for metadata updates be acceptable in terms of cost and performance?

---

#### WCQ003-M7. Cross-account/cross-tenant storage access uses fundamentally different trust models
**Synopsis**: The workload grants storage access across accounts or tenants, and every provider uses a different trust mechanism for it.

**Matches when the answer shows**:
- storage is shared across accounts, subscriptions, projects or tenants through resource policies, cross-account roles, directory-based delegation or shared access tokens.

**Not a match**:
- access within one account only — see WCQ003-M13 for the access policy model itself.
- general identity federation or IAM design beyond storage access — WCQ006.

**Why this tier**: cross-boundary trust must be redesigned for the target's organisational and trust model.

**The agent should ask:**
- Does the workload share storage access across multiple accounts or tenants?
- What mechanism is used — resource-based policies, cross-account role assumption, shared access tokens, or directory-based delegation?
- How many cross-account relationships exist?
- Are there regulatory constraints on cross-tenant data access?

---

#### WCQ003-M8. Event filtering capabilities range from basic prefix matching to advanced field-level operators
**Synopsis**: The workload filters storage events on fields beyond type, prefix and suffix, which only some providers support at the storage layer.

**Matches when the answer shows**:
- storage events are filtered before processing using tag- or content-based rules or field operators (e.g. contains, greater-than), at the storage notification layer or an event-routing service.

**Not a match**:
- filtering only by event type, key prefix or suffix (broadly available).
- parsing the event payload itself — WCQ003-M9.

**Why this tier**: filter logic must be rebuilt, possibly moved into the consumer — an adaptation of existing pipelines.

**The agent should ask:**
- Does the workload filter storage events before processing — beyond basic event type selection?
- Does filtering use prefix/suffix matching on object keys, tag-based filtering, or content-based filtering on event fields?
- Is the filtering performed at the storage notification layer, at an event routing service, or in the consumer function?
- How many distinct event filter rules are configured?

---

#### WCQ003-M9. Storage event notification schemas are provider-proprietary, with inconsistent standards adoption
**Synopsis**: The workload's event-driven processing parses storage events whose schema is specific to each provider.

**Matches when the answer shows**:
- functions, queues or workflows are triggered by storage events (object created, deleted, transitioned, replicated) AND the handler reads provider-specific event fields (bucket, key, metadata).

**Not a match**:
- event handling already abstracted behind an interface that normalises events — the parsing change is contained.
- general service-integration or messaging design — WCQ004.

**Why this tier**: event parsing must be rewritten while the pipeline architecture is kept — a bounded adaptation.

**The agent should ask:**
- Does the workload trigger serverless functions, queue messages, or workflow steps in response to storage events?
- What specific event types does it consume (object creation, deletion, lifecycle transitions, replication events)?
- Does the event handler parse event fields to extract bucket names, object keys, or metadata?
- Is the event-processing code abstracted behind an interface, or does it directly deserialise provider-specific JSON schemas?

---

#### WCQ003-M10. CDN-to-origin-storage access control uses provider-proprietary authentication mechanisms
**Synopsis**: The workload delivers private content from storage through a CDN whose origin authentication and signed URLs are provider-specific.

**Matches when the answer shows**:
- a CDN serves content from a private storage origin using provider origin access controls (origin access identity, private link with managed identity, signed origin requests), OR
- the application issues CDN signed URLs or signed cookies for authenticated delivery.

**Not a match**:
- pre-signed URLs issued directly by the storage service — WCQ003-M14.
- CDN or edge networking beyond storage origin access — WCQ005.

**Why this tier**: the CDN-origin architecture is kept; the identity, policy and signing implementations are substituted — bounded adaptation.

**The agent should ask:**
- Does the workload serve content through a CDN from a private storage origin?
- Does the CDN use origin access controls (signed origin requests, private link connections, managed identity authentication) to access storage?
- Does the application generate signed URLs or signed cookies for authenticated content delivery?
- Are signed URL generation libraries embedded in application code, or abstracted behind a content delivery service layer?
- Does the workload use stored access policies or server-side URL revocation?

---

#### WCQ003-M11. Managed backup vaults store snapshots in proprietary formats restorable only within the same provider
**Synopsis**: The workload's recovery points live in a provider-managed backup service and can only be restored within that provider.

**Matches when the answer shows**:
- a provider-managed backup service or vault protects the workload's volumes, file shares or databases, with its policies, retention and restore process.

**Not a match**:
- application- or database-native backups written in a portable form outside the vault.

**Why this tier**: data itself can move by other paths; the recovery points and recovery tooling must be rebuilt. A mandated recovery process that must stay intact across providers makes this harder to work around.

**The agent should ask:**
- Does the workload use a provider-managed backup service?
- How many backup vaults exist, and what data do they protect (block volumes, file shares, databases)?
- What are the retention requirements and recovery time objectives?
- Are backup policies defined in infrastructure-as-code or configured manually?
- Does the workload rely on application-consistent (VSS/freeze) snapshots for database or transactional consistency?
- Is there a compliance requirement for backup data (or the recovery process itself) to be recoverable on a different platform?

---

#### WCQ003-M12. Cross-region replication configurations use incompatible rule formats and capability sets
**Synopsis**: The workload depends on object storage replication rules whose format, filtering and guarantees differ on every provider.

**Matches when the answer shows**:
- cross-region (or multi-destination) replication of object storage is configured, especially with prefix or tag filters, bidirectional replication, delete-marker replication or a guaranteed replication time.

**Not a match**:
- copying data between regions with the workload's own jobs and standard APIs.

**Why this tier**: core data I/O stays portable; the replication automation and rules must be redesigned (Medium row).

**The agent should ask:**
- Does the workload use cross-region replication for object storage?
- What filtering is applied — prefix-based, tag-based, or bucket-level?
- Does the workload depend on replication time control SLAs (guaranteed replication within a specific window)?
- Is bidirectional replication used?
- Does replication cover delete operations (delete marker replication)?
- How many replication rules exist, and do they target multiple destinations?

---

#### WCQ003-M13. Access control models for object storage are fundamentally different across providers
**Synopsis**: The workload's storage access policies are built on its provider's access control model, which does not translate to other providers.

**Matches when the answer shows**:
- storage access is controlled by bucket/container policies, ACLs, role bindings or attribute-based conditions (e.g. object tags, network origin, encryption) of non-trivial number or complexity, or per-application access points.

**Not a match**:
- a single simple read/write grant — a configuration change.
- identity and policy design beyond storage-specific access control — WCQ006.

**Why this tier**: the policy structure must be redesigned for the target's access control model (Medium row: security configuration redesigned).

**The agent should ask:**
- What access control mechanisms does the workload use for storage — bucket/container policies, IAM policies, ACLs, role-based access control, or a combination?
- How many bucket policies exist and how complex are they (number of statements, conditions)?
- Does the workload use attribute-based access control (ABAC) referencing object tags or request attributes in access decisions?
- Are access policies managed programmatically or through infrastructure-as-code?
- Does the workload use named access points with per-application policies?

---

#### WCQ003-M14. Pre-signed/temporary access URL formats are provider-specific with incompatible scoping and revocation
**Synopsis**: The workload generates temporary or pre-signed storage URLs, whose signing, scoping, duration and revocation differ per provider.

**Matches when the answer shows**:
- the application generates pre-signed or shared-access URLs or tokens for storage objects and hands them to users, services or third parties, OR
- it relies on URL durations, scoping or revocation (e.g. stored access policies) specific to the provider.

**Not a match**:
- CDN signed URLs or cookies — WCQ003-M10.

**Why this tier**: the code that generates, distributes or validates these URLs must be rewritten for the target's signing model.

**The agent should ask:**
- Does the workload generate pre-signed or temporary access URLs for storage objects?
- How are these URLs distributed — to end users, to other services, to third-party systems?
- What signing mechanism is used — SDK-generated, custom signing code, or stored access policies?
- What maximum duration do generated URLs require?
- Does the workload need the ability to revoke individual URLs or token families?
- Are signed URLs embedded in database records, caches, or downstream systems that would need updating during migration?

---

#### WCQ003-M15. Encryption key references in storage policies create KMS-provider coupling
**Synopsis**: The workload's storage policies and encryption settings reference customer-managed keys in the provider's key service.

**Matches when the answer shows**:
- storage uses customer-managed encryption keys AND key identifiers are referenced in bucket/container policies, encryption configuration or object metadata.

**Not a match**:
- client-side encryption whose data keys only the provider's key service can unwrap — WCQ003-L13.
- default provider-managed encryption at rest — WCQ003-S3.
- key management beyond the storage layer (e.g. key export, rotation as a security design) — WCQ006.

**Why this tier**: key references and policy bindings must be remapped to the target's key service; the data stays readable.

**The agent should ask:**
- Does the workload use customer-managed encryption keys (CMEK) for storage?
- Are KMS key references embedded in bucket policies, object metadata, or lifecycle configurations?
- Are there compliance requirements mandating specific key management controls (FIPS 140-2 levels, key rotation schedules, separation of duties)?

---

#### WCQ003-M16. Batch operation models differ in architecture and capability
**Synopsis**: The workload runs bulk storage operations through its provider's batch service, whose model and operation types differ elsewhere.

**Matches when the answer shows**:
- bulk operations across objects (copy, tag updates, tier changes, deletes, restores, legal holds) run through a provider batch-operations service or batching API.

**Not a match**:
- simple client-side loops over standard API calls.

**Why this tier**: bulk logic must be re-implemented as queue/job-worker work for the target — bounded adaptation.

**The agent should ask:**
- Does the workload perform bulk operations on storage objects (mass copy, tag updates, tier transitions, deletes)?
- What batch/bulk API does it use — asynchronous job submission with manifests, synchronous HTTP batching, or client-side iteration?
- How many objects do batch operations process?
- Does the workload use batch operations for compliance purposes (mass legal hold, mass retention changes)?
- Does the workload depend on operation types (e.g., in-place Lambda invocation during batch) that are not universally supported?

### Small Constraints
#### WCQ003-S1. S3-compatible APIs require virtual-hosted-style addressing on some providers
**Synopsis**: Tools or clients that address buckets path-style fail on providers that accept only virtual-hosted-style S3 requests.

**Matches when the answer shows**:
- S3-compatible clients or tools use path-style bucket URLs.

**Not a match**:
- clients already using virtual-hosted-style addressing.

**Why this tier**: fixed by client configuration (Small row).

**The agent should ask:**
- Does the workload use path-style or virtual-hosted-style S3 URLs?
- Are any legacy tools or clients configured for path-style access?

---

#### WCQ003-S2. User-defined metadata size limits vary across providers
**Synopsis**: Per-object metadata near a provider's size limit (2 KB to 8 KB) may not fit on another provider.

**Matches when the answer shows**:
- objects carry user-defined metadata close to a provider's size limit.

**Not a match**:
- rich metadata features or server-side tag search — WCQ003-L9.

**Why this tier**: resolved by trimming or relocating metadata — a minor adjustment.

**The agent should ask:**
- How much per-object metadata does the workload store?
- Is the metadata size approaching any provider's documented limits?

---

#### WCQ003-S3. Default encryption enforcement mechanisms have converged but upgrade paths differ
**Synopsis**: The workload relies only on default provider-managed encryption at rest, which every major provider enforces.

**Matches when the answer shows**:
- storage uses only default provider-managed encryption at rest.

**Not a match**:
- customer-managed keys referenced in storage policy — WCQ003-M15.
- client-side encryption with provider-wrapped keys — WCQ003-L13.

**Why this tier**: default encryption is equivalent everywhere; only the upgrade path to customer-managed keys differs.

**The agent should ask:**
- Is the workload relying solely on default provider-managed encryption, or has it configured customer-managed keys?

---

#### WCQ003-S4. Consistency models have largely converged, with edge-case differences for configuration operations
**Synopsis**: The workload depends on immediate effect of storage permission changes or on immediate update of publicly cached objects.

**Matches when the answer shows**:
- the application changes storage access permissions and uses them straight away, OR
- it serves publicly cached objects that must reflect updates immediately.

**Not a match**:
- ordinary read-after-write and list consistency on objects (converged on all major providers).

**Why this tier**: an edge-case timing difference (permission-change propagation delay is plausible on at least one provider but not source-verified), handled with retries or cache settings.

**The agent should ask:**
- Does the workload modify storage access permissions and immediately rely on those permissions being effective?
- Does the workload serve publicly cached objects that require immediate consistency on update?

---

#### WCQ003-S5. S3-compatible providers have ETag calculation differences that break integrity verification
**Synopsis**: The workload compares object ETags for integrity, caching or conditional requests, and ETag calculation differs across S3-compatible providers.

**Matches when the answer shows**:
- ETags are used for content verification, cache validation or conditional operations, or compared across copies or providers, including multipart uploads.

**Not a match**:
- integrity checks using the workload's own checksums.

**Why this tier**: a minor client-side adjustment (case normalisation, multipart-aware comparison).

**The agent should ask:**
- Does the workload use ETag values for content integrity verification, cache validation (If-None-Match headers), or conditional operations?
- Does the workload compare ETags across storage copies or between providers?
- Are multipart uploads used, and does the workload rely on multipart ETag format for verification?
