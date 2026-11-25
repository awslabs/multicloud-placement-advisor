# Hybrid On-Prem AWS

Industrial IoT platform tightly coupled to on-premises SCADA/OT systems with AWS Outposts and IoT services providing the cloud layer with strict sub-10ms latency requirements.

## Key Characteristics

- Factory floor SCADA systems with 20TB in on-prem historian databases
- AWS IoT Core and Greengrass on edge devices in 4 factories
- AWS Outposts racks providing local compute in 2 factories
- Direct Connect with <10ms latency requirement to factory floor
- Timestream for time-series telemetry, 2TB/month ingestion
- SageMaker for predictive maintenance ML models
- 8 of 10 workload constraint questions true
- Physical infrastructure coupling makes migration extremely difficult

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: high
- **Key Insight**: AWS has the most gravity and the lead is firm: Performance (5) weights the sub-10ms Outposts coupling to the on-premises SCADA/OT systems, the IoT Core and Greengrass edge estate, and the AWS-built team, tooling and foundation. Readiness is Poor with 8 of 10 workload constraints true (including the AWS-specific Direct Connect interconnect), so moving off AWS is of high complexity.
