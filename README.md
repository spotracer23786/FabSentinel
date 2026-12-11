# FabSentinel
### Autonomous Semiconductor Manufacturing Equipment Intelligence

FabSentinel is an AI-powered semiconductor equipment investigation prototype built using AWS Bedrock AgentCore and Strands Agents.

## Problem
Semiconductor manufacturing equipment generates telemetry that engineers must analyze to identify abnormal operating conditions and investigate possible faults.

## Solution
FabSentinel combines deterministic telemetry analysis, AI-powered engineering reasoning, and external technical research through an AWS AgentCore Gateway.

## Architecture
1. User submits equipment telemetry.
2. Strands AI agent receives the investigation request.
3. Python telemetry tool checks readings against illustrative thresholds.
4. AgentCore Gateway connects to semiconductor engineering web search.
5. Amazon Nova Pro generates an investigation report.
6. AgentCore Memory is configured for investigation context.

## AWS Technologies
- Amazon Bedrock – Amazon Nova Pro
- Amazon Bedrock AgentCore Runtime
- Amazon Bedrock AgentCore Gateway
- Amazon Bedrock AgentCore Memory
- AWS IAM
- Amazon CloudWatch

## Demonstrated Capabilities
- Equipment telemetry anomaly detection
- External semiconductor engineering research
- Root-cause hypotheses
- Safe inspection recommendations
- Structured engineering investigation reports

## Important Limitations
This is a prototype using synthetic telemetry and illustrative thresholds. It has not been validated on production semiconductor fabrication equipment. Root causes are hypotheses, not confirmed diagnoses. It does not control manufacturing equipment.

## Region
AWS: us-east-1

---

## Project Documentation & Evidence

- [Complete Project Evidence](EVIDENCE.md)
- [Working Demonstration Screenshots](evidence/)
- [Source Code](app/agent/)

**Deployment:** AWS Bedrock AgentCore  
**Region:** us-east-1
