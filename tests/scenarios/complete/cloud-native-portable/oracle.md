# Cloud-Native Portable

Modern cloud-native microservices platform built entirely on open-source, cloud-agnostic tooling with zero proprietary dependencies.

## Key Characteristics

- Kubernetes-based with Helm charts, no provider-specific container orchestration
- PostgreSQL and Redis via containers, no managed database lock-in
- Terraform for IaC, portable across all providers
- Prometheus/Grafana for monitoring, no cloud-native observability lock-in
- All 10 workload constraint questions answered false
- All 31 dependency/gravity questions answered false (no provider gravity)
- Team has cross-cloud skills, no financial commitments
- Stateless services with externalized configuration

## Expected Outcome

- **Highest Gravity Provider**: None
- **Multicloud Readiness**: Excellent
- **Migration Complexity**: low
- **Key Insight**: No target provider has gravity from the answers: all 10 workload constraints and all 31 dependency/gravity questions are false, and Lock-in avoidance (5), the top priority, is already met by the open-source, Terraform-based stack. Readiness is Excellent, and moving off AWS is of low complexity.
