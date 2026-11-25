# Vendor Lock-in Escape

Media processing pipeline deeply locked into AWS proprietary services (MediaConvert, Elemental, Rekognition) with an organizational mandate to achieve provider independence within 18 months.

## Key Characteristics

- 30TB media assets in S3, 10TB/month new content ingestion
- Heavy use of AWS-proprietary: MediaConvert, Elemental, Rekognition, CloudFront
- Step Functions orchestrating complex transcoding workflows
- 9 of 10 workload constraint questions true (deeply locked in)
- All technical DPQ answers point to AWS (maximum current gravity)
- Organization explicitly prioritizes lock-in avoidance (5)
- $1.2M savings plan with only 1 year remaining
- Team has AWS-only skills but org willing to invest in retraining

## Expected Outcome

- **Highest Gravity Provider**: aws
- **Gravity Lead**: Firm
- **Multicloud Readiness**: Poor
- **Migration Complexity**: high
- **Key Insight**: AWS has the most gravity and the lead is firm: the 30TB S3 estate, the Step Functions-orchestrated MediaConvert, Elemental and Rekognition pipeline, the CloudFormation module library, the landing zone and the $1.2M savings plan with 12 months left all anchor to AWS, in tension with the top Lock-in avoidance priority (5). Readiness is Poor with 9 of 10 workload constraints true, so moving off AWS is of high complexity.
