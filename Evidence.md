# FabSentinel — AWS Project Evidence

## Project Information

**Project:** FabSentinel  
**Category:** Semiconductor Manufacturing Equipment Intelligence  
**Cloud Platform:** Amazon Web Services  
**Region:** us-east-1  
**AI Model:** Amazon Nova Pro  
**Framework:** Strands Agents

**GitHub Repository:** https://github.com/spotracer23786/FabSentinel

## 1. AWS Deployment

FabSentinel is deployed using Amazon Bedrock AgentCore Runtime.

## 2. AWS Infrastructure

The project uses:
- AgentCore Runtime
- AgentCore Memory
- AgentCore Gateway
- SemiconductorWebSearch Gateway Target
- AWS IAM
- Amazon CloudWatch

## 3. Working Demonstration

### 3.1 Telemetry Anomaly Detection

Detects abnormal synthetic semiconductor equipment readings using deterministic Python analysis.

![Telemetry Analysis](evidence/07-telemetry-anomaly-detection.png)

### 3.2 External Engineering Research

The AI agent invokes the SemiconductorWebSearch tool through AgentCore Gateway.

![Gateway Search](evidence/06-gateway-search-invocation.png)

### 3.3 Engineering Investigation Report

The agent combines telemetry analysis and external research to produce an engineering investigation report.

![Investigation Report](evidence/08-engineering-investigation-report.png)

## 4. Deployment Screenshots

### AgentCore Resource Status

![AgentCore Status](evidence/01-agentcore-status.png)

### Gateway Status

![Gateway Ready](evidence/02-gateway-ready.png)

### Gateway Configuration

![Gateway Details](evidence/03-gateway-details.png)

### Gateway Target

![Gateway Target](evidence/04-gateway-target.png)

### Gateway JSON Configuration

![Gateway Configuration](evidence/05-gateway-configuration.png)

## 5. Project Limitations

The prototype uses synthetic telemetry and illustrative thresholds. It has not been validated on production semiconductor manufacturing equipment. Root-cause outputs are hypotheses, not verified diagnoses. The system does not automatically control manufacturing equipment.

## 6. Source Code

The complete source code is available in this repository under `app/agent/` and `agentcore/`.
