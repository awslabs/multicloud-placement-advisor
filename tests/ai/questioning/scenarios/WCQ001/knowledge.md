# WCQ001: Compute Lock-in

## Question
Does the compute layer have dependencies that tie it to specific infrastructure?

## Question Goal
Determines how severely compute requirements constrain placement options. Covers hardware accelerators, CPU architecture dependencies, resource profile constraints, bare-metal/hypervisor requirements, OS customisations, stateful local storage, and serverless execution limits. The agent must identify which compute dependencies exist and how they restrict provider choice.

## Scope
**Covers**: Hardware accelerator dependencies (GPU/TPU/FPGA/custom silicon), CPU architecture constraints (ARM vs x86), compute resource profile constraints (high memory/CPU monoliths, ultra-low latency requirements), bare-metal and hypervisor dependencies, OS-level customisations (custom kernels, specific OS versions), stateful local storage on compute instances, instance metadata service (IMDS) dependencies, serverless compute execution limits, VM image format portability, confidential computing architectural differences.
**Does not cover**: Database or data layer dependencies (WCQ002), storage protocols or APIs (WCQ003), service integration patterns including serverless event triggers (WCQ004), networking (WCQ005), security/IAM (WCQ006), observability (WCQ007), deployment/CI-CD tooling (WCQ008), source code access (WCQ009), licensing or usage rights (WCQ010), data gravity (Data Gravity section), commercial commitments (Commercial section).

## Severity Test

**This question measures**: how deeply the workload's compute layer is coupled to provider-specific hardware, drivers, execution models, or instance capabilities — and therefore how much code and architecture must change to run it elsewhere.

| Severity | For this question, this means | The answer resolves this tier when it tells you | Stronger within this tier when the answer states | Weaker within this tier when the answer states |
|---|---|---|---|---|
| **Large** | The workload depends on compute capabilities that have no equivalent on other providers or require fundamental code rewrites — proprietary AI accelerators and their SDKs, FPGAs, provider-specific confidential computing enclaves, or ultra-high-memory bare-metal instances with provider-locked certifications (e.g. certified in-memory database platforms). | ANY ONE of: (1) the answer names a provider-exclusive accelerator (custom AI training or inference silicon) or an FPGA; (2) names a hardware-based confidential computing model whose isolation and attestation are provider-specific (enclaves, confidential VMs); (3) names a certified bare-metal instance class with multi-TB memory; (4) describes custom kernels or SDKs compiled for proprietary silicon. | custom kernels or topology-coupled training at scale; the provider's offering has a retirement date. | framework-level code that already targets several backends. |
| **Medium** | The workload has compute dependencies that are portable in principle but require recompilation, refactoring, or per-provider validation — CPU architecture-specific code (x86 SIMD/inline assembly needing ARM recompilation), GPU interconnect topology assumptions, serverless functions exceeding another provider's execution limits, IMDS direct calls, or custom OS kernels with provider-specific drivers. | The answer identifies ANY ONE specific constraint — x86 intrinsics or inline assembly in native code; distributed GPU training tuned to a specific interconnect or vendor inference library; serverless functions with high memory, long timeout or a specific concurrency model; direct metadata-service HTTP calls; custom kernel modules or provider-specific drivers — AND gives enough detail to distinguish it from a Large dependency (no proprietary silicon) or a Small one (not just image format). | several such dependencies; deterministic-output tests. | one component, well inventoried. |
| **Small** | The workload's compute dependencies are procedural to resolve — VM image format conversion, ephemeral local storage path differences, or multi-architecture container image rebuilds with no native code changes. | EITHER (A) the answer describes dependencies limited to ANY OF: (1) VM image portability; (2) local disk device naming or persistence semantics (disposable scratch or cache); (3) container image rebuilds where all code is interpreted or already has multi-arch support; OR (B) the answer names the compute it uses (for example standard GPUs with a portable framework, or standard x86 or ARM VMs) AND states that it has none of the Large or Medium constraints that apply to that compute — for GPUs: no custom kernels or proprietary-silicon SDKs, no interconnect or fabric assumptions, and no vendor-specific inference or driver libraries; for CPUs: no architecture-specific native code and no custom kernel modules. Naming standard GPUs, or ARM on another provider, without ruling those constraints out does not establish this tier: interconnect, fabric and core generation still differ. | a large image library. | containerised, interpreted code. |

The answer is **sufficient** when it meets one tier's resolution criterion.

## Organisational Knowledge

### Large Constraints
#### WCQ001-ORG-L1. Contoso Risk Simulation workload: models compiled for AWS's proprietary AI accelerator
**Synopsis**: Contoso's Risk Simulation engine runs on "AWS" proprietary AI accelerator silicon, with models compiled by its accelerator-specific toolchain.

**Matches when the answer shows**:
- the answer names the Risk Simulation workload (Contoso's Monte Carlo risk engine).

**What the organisation knows**:
- The Monte Carlo risk engine runs on AWS's proprietary AI accelerator (custom silicon) and its models are compiled with AWS's accelerator-specific SDK/compiler toolchain. The compiled artefacts run only on AWS inference hardware.
- A prior portability spike concluded the engine would need recompiling for a different accelerator and the hardware-specific sharding/batching logic reworked, with performance re-validation, before it could run elsewhere.
- Separately, a batch-reporting component depends on x86 inline-assembly intrinsics that would need ARM recompilation and per-provider validation.

**Not a match**:
- a workload the answer does not name as the Risk Simulation workload — it is not unequivocally this workload.

**Why this tier**: accelerator-compiled models are non-portable artefacts locked to AWS's proprietary silicon (Large row).

## External Knowledge

### Large Constraints
#### WCQ001-L1. Proprietary AI Accelerator and SDK Lock-in
**Synopsis**: The workload's ML code is compiled or hand-written for a provider-exclusive AI accelerator at kernel, compiler or interconnect-topology level.

**Matches when the answer shows**:
- the workload runs on a provider-exclusive AI accelerator (custom training or inference silicon) AND depends on it below the framework level — compiled kernels, bare-metal kernel interfaces, the accelerator's compiler, or distributed training tied to its inter-chip topology, OR
- it runs on the provider's integrated training platform (custom silicon with its own orchestration and fabric).

**Not a match**:
- framework-level code (e.g. PyTorch, JAX, vLLM, Ray) on standard backends — increasingly portable; ask whether anything is compiled for the accelerator.
- ML platform pipelines and model registries — DPQ_D008.

**Why this tier**: proprietary kernels and topology-coupled training have no execution path elsewhere and must be rewritten for the target's SDK.

**The agent should ask:**
- Has the workload been compiled or optimised for a provider-specific accelerator SDK at the kernel or compiler level (as opposed to running framework-level code like PyTorch/JAX with standard backend support)?
- Have custom bare-metal kernels been written using a provider-specific kernel programming interface (e.g., NKI-level code)?
- Does the distributed training configuration depend on a specific inter-chip interconnect topology or pod-level parallelism strategy?
- Is the workload running on a provider's integrated training platform (managed cluster orchestration + custom silicon + proprietary networking fabric)?
- If models were trained on proprietary accelerators, have checkpoint formats been validated for portability to standard GPU frameworks?

---

#### WCQ001-L2. FPGA Workload Placement Constraints
**Synopsis**: The workload accelerates on cloud FPGAs, whose bitstreams are chip-family-specific and whose cloud availability is narrowing.

**Matches when the answer shows**:
- the workload uses cloud FPGA instances, with bitstreams or development artifacts built for a specific FPGA family or provider toolchain.

**Not a match**:
- GPU acceleration — WCQ001-M2.

**Why this tier**: bitstreams do not port between families; few providers offer FPGAs and one offering has a retirement date — refactoring or hardware procurement is needed.

**The agent should ask:**
- Does the workload use cloud FPGA instances for acceleration (video processing, genomics, financial modelling, network processing)?
- Are FPGA bitstreams and development artifacts tied to a specific FPGA chip family?
- What is the current provider's FPGA offering roadmap — is it actively maintained, or does it have an announced retirement date?
- Has the team evaluated whether the FPGA workload could be refactored to run on GPUs or custom ASICs as an alternative before the current provider's offering reaches end of life?

---

#### WCQ001-L3. Confidential Computing Architectural Incompatibility
**Synopsis**: The workload is built on a provider's confidential computing model, whose isolation and attestation flows differ elsewhere.

**Matches when the answer shows**:
- the workload uses a provider-specific confidential computing service (enclaves, confidential VMs, trusted execution environments), AND its architecture or key release depends on that provider's isolation model or attestation service.

**Not a match**:
- the same CPU TEE technology on two providers taken as proof of portability — the attestation and key services still differ.
- confidential computing as a compliance evidence question — DPQ_D009-M2.

**Why this tier**: isolation models and attestation protocols are not interoperable; attestation and key-release flows are re-architected.

**The agent should ask:**
- Does the workload use a provider-specific confidential computing service (enclaves, confidential VMs, trusted execution environments)?
- Is the application's architecture built around a specific isolation model (process-level isolation via local socket vs whole-VM memory encryption)?
- Does the attestation flow integrate with a provider-specific key management or secret management service?
- Are there regulatory or compliance requirements that mandate hardware-based attestation — and if so, would a different provider's attestation mechanism satisfy the same regulatory requirement?
- Has the team evaluated whether the confidential computing requirement could be met through application-level encryption rather than hardware TEE?

---

#### WCQ001-L4. Ultra-High-Memory Instance Constraints for In-Memory Databases
**Synopsis**: The workload needs a multi-terabyte, certified single instance for an in-memory database, certified per provider, instance and OS.

**Matches when the answer shows**:
- the workload needs single-instance memory in the multi-terabyte range for an in-memory database, AND relies on a provider-specific certification of that instance/OS combination, OR cannot be split across smaller instances.

**Not a match**:
- large memory needs below any provider's ceiling — weaker.
- a limit consumed at maximum as a service-limit question — DPQ_D012-L1.

**Why this tier**: certification does not transfer between providers, and regional availability of these instances is narrow.

**The agent should ask:**
- What is the maximum single-instance memory requirement for this workload?
- Is the workload certified on a specific provider's instance type (e.g., SAP HANA certification) for a specific instance and OS combination?
- Would splitting the workload across multiple smaller instances be architecturally feasible, or does the in-memory data model require a single shared-memory address space?
- In which regions must this workload operate, and have you verified high-memory instance availability and procurement terms in those specific regions with the provider directly?

---

### Medium Constraints
#### WCQ001-M1. CPU Architecture Migration (x86 to ARM or Cross-Provider ARM)
**Synopsis**: The workload's native code depends on one CPU architecture (e.g. x86 SIMD intrinsics, inline assembly) or one provider's ARM core generation.

**Matches when the answer shows**:
- compiled native code uses architecture-specific instructions (SSE/AVX/AVX-512 intrinsics, inline assembly) or has native dependencies without other-architecture builds, OR
- performance or deterministic output was validated only on one provider's ARM processor, OR concurrency code relies on x86 memory ordering (weaker ARM ordering can expose latent bugs), OR sidecar or DaemonSet images lack builds for the target architecture.

**Not a match**:
- interpreted code with multi-architecture container images — Small.

**Why this tier**: recompilation, build and test changes and per-provider validation — porting work, not a rewrite.

**The agent should ask:**
- Does the workload contain compiled native binaries (C, C++, Go, Rust), and do any of those binaries use x86-specific SIMD intrinsics (SSE, AVX, AVX-512) or inline assembly?
- Is the workload containerised, and if so, do all images in the stack (application, sidecars, observability agents) have multi-architecture builds?
- Are there third-party native dependencies that may not have ARM-compatible builds?
- Does the workload have deterministic output requirements that could be affected by floating-point differences between architectures?
- Has the workload been validated on the target provider's specific ARM processor, or only on ARM in general?

---

#### WCQ001-M2. GPU Ecosystem and Interconnect Dependencies
**Synopsis**: The workload's GPU code assumes a specific interconnect topology, vendor inference libraries or a GPU vendor's programming model.

**Matches when the answer shows**:
- distributed training or inference is tuned to a specific GPU interconnect topology or networking fabric, OR uses custom GPU kernels or vendor-specific inference libraries, OR must move to a different GPU vendor, OR depends on a GPU generation whose availability differs by provider (including exclusive or early-access arrangements).

**Not a match**:
- proprietary non-GPU accelerators — WCQ001-L1.

**Why this tier**: the GPU programming model runs on any provider with that hardware; the multi-GPU infrastructure and kernels need reconfiguration or porting.

**The agent should ask:**
- Does the workload use the dominant GPU vendor's hardware, or a specific alternative vendor's GPUs?
- Does the distributed training code assume a specific GPU interconnect topology (e.g., high-bandwidth NVLink domains)?
- Are there custom CUDA kernels, or does the workload rely on vendor-specific inference optimisation libraries (TensorRT, etc.)?
- If the workload needs to move to a different GPU vendor, has the team assessed the porting effort for their specific kernel and library dependencies?
- Is GPU availability in the required region and at the required scale a constraint?

---

#### WCQ001-M3. Serverless Compute Execution Limit Divergence
**Synopsis**: The workload's serverless functions need timeouts, memory, payload sizes or a concurrency model that exceed some providers' limits.

**Matches when the answer shows**:
- serverless functions run up against execution-time, memory or synchronous-payload limits, or depend on a specific per-instance concurrency model or handler signature convention.

**Not a match**:
- serverless trigger bindings and event integration — WCQ004.

**Why this tier**: functions beyond the target's limits are decomposed with orchestration or moved to containers — architectural refactoring.

**The agent should ask:**
- What is the maximum execution time of your serverless functions — are any functions long-running (over 5 minutes)?
- What is the peak memory consumption of your serverless functions?
- Does the workload depend on a specific concurrency model, and has that model been checked against the target provider's plan and runtime tier?
- How large are the synchronous payloads your functions process?

---

#### WCQ001-M4. Instance Metadata Service (IMDS) Dependencies
**Synopsis**: The workload's code or bootstrap scripts call the instance metadata service directly for credentials, identity or configuration.

**Matches when the answer shows**:
- application code, bootstrap or user-data scripts, health checks or sidecars make direct HTTP calls to the instance metadata endpoint, or depend on signed instance identity documents.

**Not a match**:
- metadata accessed only through cloud SDKs — abstracted.

**Why this tier**: endpoints, headers, schemas and credential formats differ; direct calls are rewritten per provider.

**The agent should ask:**
- Does the application make direct HTTP calls to the instance metadata service (169.254.169.254 or equivalent), or does it exclusively use cloud SDK libraries for credential and metadata retrieval?
- Are bootstrap scripts, user-data scripts, or configuration management tools querying the metadata service directly?
- Does the application depend on instance identity documents or signed metadata for attestation or compliance purposes?
- Has the team inventoried all code paths that touch the metadata endpoint, including third-party libraries and sidecar containers?

---

#### WCQ001-M5. OS Kernel and Driver Customisation Lock-in
**Synopsis**: The workload's OS images use provider-specific cloud kernels or custom kernels missing other hypervisors' drivers.

**Matches when the answer shows**:
- OS images use provider-specific cloud kernel packages, custom-compiled kernels or kernel modules, or require newer driver versions for specific instance families.

**Not a match**:
- image format conversion only — WCQ001-S1.

**Why this tier**: driver remediation (injection, rebuild or a generic kernel) is needed for images to boot elsewhere.

**The agent should ask:**
- Does the workload use provider-specific cloud kernel packages (e.g., distribution kernel variants built for a specific hypervisor)?
- Are there custom-compiled kernels or kernel modules in use?
- Has the workload been tested on a generic kernel with all common virtualisation drivers compiled as modules?
- Are there newer-generation instance types in use that require specific driver versions not present in older OS images?

---

### Small Constraints
#### WCQ001-S1. VM Image Format Conversion
**Synopsis**: The workload deploys VM images that need format conversion between providers' image formats.

**Matches when the answer shows**:
- VM images are the deployment mechanism and must be converted (disk layout, fixed vs dynamic, monolithic vs split, encrypted volumes), including cases where an architecture (e.g. ARM64) is not supported for import or metadata (network configuration, boot parameters, cloud-init settings) does not survive conversion.

**Not a match**:
- drivers needed for the converted image to boot — WCQ001-M5.

**Why this tier**: conversion is procedural with documented tooling.

**The agent should ask:**
- Are VM images the primary deployment mechanism, or is the workload containerised or deployed via infrastructure-as-code?
- Does the target format support the source image's disk layout (fixed vs dynamic sizing, monolithic vs split files) and has this been validated?
- Are images using encrypted volumes?
- What is the size of the image library that would need conversion?

---

#### WCQ001-S2. Ephemeral Local Storage Behaviour Differences
**Synopsis**: The workload uses instance-attached local storage as disposable scratch or cache, whose naming and persistence differ by provider.

**Matches when the answer shows**:
- the workload uses instance-attached local storage for scratch or cache, possibly with hardcoded device paths or size assumptions.

**Not a match**:
- correctness that depends on local data surviving stop or restart — a durable-storage redesign (Medium).

**Why this tier**: device paths and persistence assumptions are updated per provider.

**The agent should ask:**
- Does the workload use instance-attached local storage (instance store, temp disk, local SSD)?
- Is the application's correctness dependent on data surviving instance stops or restarts, or is the local storage used purely as disposable scratch/cache?
- Are there hardcoded device paths or storage size assumptions in the application or provisioning scripts?
