# Cost-Driven Multi-Commit

E-commerce platform distributed across all three major providers to maximize utilization of existing spend commitments and minimize total cost of ownership.

## Key Characteristics

- Containerized workloads easily portable between providers
- Existing spend commitments: AWS $800K, Azure $500K, GCP $400K per year
- Data distributed across providers (5TB AWS, 3TB Azure, 2TB GCP)
- No proprietary service dependencies, uses open-source stack
- Team has multi-cloud skills, no single-provider bias
- Cost (5) is the top-priority driver
- Workload can tolerate cross-provider latency
- All 10 workload constraint questions answered false (fully portable architecture)

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Not firm
- **Multicloud Readiness**: Excellent
- **Migration Complexity**: low
- **Key Insight**: AWS has the most gravity but the lead is not firm: all three providers carry non-cancellable commitments the workload deliberately draws down (DPQ_C007) and data in managed SQL (DPQ_G001), and AWS edges ahead only on the larger $800K/year savings plan and 5TB of RDS data. Readiness is Excellent with no technical barriers on the open-source stack, and moving off AWS is of low complexity.
