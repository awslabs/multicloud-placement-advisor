# On-Prem Legacy Migration

Legacy on-premises ERP and batch processing system running on Oracle databases and mainframe, evaluating which cloud provider to migrate to.

## Key Characteristics

- Current provider: on-premises (no existing cloud footprint)
- 500TB in local SAN storage (massive data migration cost)
- Tightly coupled to on-prem Oracle database via JDBC
- Sub-5ms latency requirement to mainframe for real-time transactions
- Nightly batch feeds consumed by on-prem data warehouse
- Oracle licensing restrictions penalise cloud deployment (C001, C002)
- Team of 20 with no cloud certifications (retraining required)
- Extensive Ansible playbooks for bare-metal servers (rebuild cost)
- VMware vSphere cluster with established networking
- 8 of 10 WCQ = true (high technical lock-in)
- All DPQ_D = false (no cloud provider dependency — it's on-prem)
- All DPQ_G gravity references "on-premises" not a cloud provider
- Priorities: Performance=5, Cost=2, Resilience=3, Compliance=3, Lock-in=2

## Expected Outcome

- **Highest Gravity Provider**: None
- **Multicloud Readiness**: Moderate
- **Migration Complexity**: medium | high
- **Key Insight**: No target cloud has gravity: every gravity answer (the 500TB SAN, the shared Oracle database, the Oracle licences, the on-premises-only team) references on-premises, the current provider, and that gravity is the leaving cost. Readiness is Moderate with 8 of 10 workload constraints true, and moving off on-premises sits on the medium/high complexity edge.
