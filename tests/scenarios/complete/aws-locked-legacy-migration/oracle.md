# AWS Locked Legacy Migration

Legacy enterprise ERP system deeply embedded in AWS for 8+ years with extensive use of proprietary services, custom AMIs, and heavy data gravity.

## Key Characteristics

- Monolithic Java application with 50TB+ data across S3, RDS, DynamoDB
- Heavy use of AWS-native services: Lambda, Step Functions, Kinesis, SageMaker
- 200+ EC2 instances with custom AMIs and EBS snapshots
- Team of 12 AWS-certified engineers, zero cross-cloud skills
- $2.4M/year Reserved Instance commitment (3-year term)
- All CI/CD, monitoring, and security tooling is AWS-native
- Direct Connect links to on-premises data centers
- 9 of 10 workload constraint questions answered true

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: high
- **Key Insight**: AWS has the most gravity and the lead is firm: the 50TB+ data, the SageMaker, Step Functions and Lambda dependencies, the AWS-only team and tooling, and the $2.4M/year Standard Reserved Instance commitment all sit on AWS, with Performance (5) the top priority and Lock-in avoidance deprioritised (1). Readiness is Poor with 9 of 10 workload constraints true, so moving off AWS is of high complexity.
