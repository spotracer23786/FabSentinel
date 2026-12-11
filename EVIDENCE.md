# FabSentinel — Project Evidence

## 1. Project Overview

**Project:** FabSentinel  
**Category:** AI-powered Semiconductor Manufacturing Equipment Intelligence  
**Repository:** https://github.com/spotracer23786/FabSentinel  
**Cloud Platform:** Amazon Web Services  
**Region:** us-east-1

FabSentinel is an autonomous AI-powered semiconductor equipment investigation prototype. It combines deterministic telemetry analysis, AI reasoning and external engineering research to assist with equipment fault investigation.

## 2. Technology Stack

- Amazon Bedrock — Amazon Nova Pro
- Amazon Bedrock AgentCore Runtime
- Amazon Bedrock AgentCore Gateway
- Amazon Bedrock AgentCore Memory — configured
- Strands Agents
- Python
- MCP (Model Context Protocol)
- AWS IAM
- Amazon CloudWatch

## 3. System Architecture

1. User submits semiconductor equipment telemetry.
2. AgentCore Runtime invokes the FabSentinel AI agent.
3. Python telemetry analysis tool identifies abnormal readings.
4. AgentCore Gateway connects the agent to external engineering research.
5. Amazon Nova Pro analyses the evidence and generates an investigation report.
6. The agent provides possible root causes and safe inspection recommendations.

## 4. Deployment Evidence

### 4.1 AgentCore Runtime Deployment

![Runtime Deployment](evidence/01-runtime-deployment.png)

### 4.2 Telemetry Anomaly Detection

![Telemetry Analysis](evidence/02-telemetry-analysis.png)

### 4.3 Gateway Web Search Integration

![Gateway Search](evidence/03-gateway-search.png)

### 4.4 Engineering Investigation Report

![Investigation Report](evidence/04-investigation-report.png)

### 4.5 AgentCore Gateway Status

![Gateway Ready](evidence/05-gateway-ready.png)

## 5. Demonstrated Capabilities

- Synthetic equipment telemetry analysis
- Abnormal sensor reading identification
- External semiconductor engineering research
- AI-generated root-cause hypotheses
- Safe equipment inspection recommendations
- Structured engineering investigation reports

## 6. Limitations

This prototype uses synthetic equipment telemetry and illustrative thresholds. It has not been validated using production semiconductor fabrication equipment. Root causes are hypotheses, not confirmed diagnoses. The system does not automatically control manufacturing equipment.

## 7. Source Code

All project source code and configuration files are available in this repository:

https://github.com/spotracer23786/FabSentinel

## 8. Verification Status

- [x] AgentCore Runtime deployed
- [x] Amazon Nova Pro integrated
- [x] Telemetry analysis tool demonstrated
- [x] AgentCore Gateway deployed
- [x] Gateway Web Search called by the agent
- [x] GitHub source code uploaded
- [ ] Complete investigation report screenshot
- [ ] Memory functionality independently verified

FabSentinel/
├── agentcore/
├── app/
├── evidence/
│   ├── 01-agentcore-status.png
│   ├── 02-gateway-ready.png
│   ├── 03-gateway-details.png
│   ├── 04-gateway-target.png
│   ├── 05-gateway-configuration.png
│   ├── 06-gateway-search-invocation.png
│   ├── 07-telemetry-anomaly-detection.png
│   └── 08-engineering-investigation-report.png
├── README.md
└── EVIDENCE.md
