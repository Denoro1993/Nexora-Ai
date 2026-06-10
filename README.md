# 🏗️ NEXORA Ω — PRODUCTION RECURSIVE INTELLIGENCE PLATFORM

## System Overview

NEXORA is a production-grade recursive intelligence platform built on AWS EKS with distributed microservices, LLM-driven cognition, and automated governance controls.

### Architecture Diagram

```
┌──────────────────────────────┐
│     GitHub (Source Control)  │
│  + PR Approval Gates         │
└──────────────┬───────────────┘
               ↓
┌──────────────────────────────┐
│ CI/CD (GitHub Actions)       │
│ Build + Policy Checks        │
└──────────────┬───────────────┘
               ↓
┌──────────────────────────────┐
│ Container Registry (ECR)     │
└──────────────┬───────────────┘
               ↓
┌────────────────────────────────────────────────────┐
│                AWS EKS CLUSTER                     │
│                                                    │
│  Cognition Service (LLM Agents)                   │
│  Decision Engine Service                          │
│  Recursive Optimizer Service                      │
│  Meta-Evaluation Service                          │
│  Architecture Engine Service                      │
│  Reflex Safety Service                            │
│  Execution Controller (kubectl / AWS SDK)         │
│  Audit + Governance Service                       │
└─────────────────────────┬──────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────┐
│ Event Backbone (Kafka / SNS / SQS Mesh)           │
└─────────────────────────┬──────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────┐
│ Observability Layer                                │
│ Prometheus + Grafana + CloudWatch + OpenTelemetry │
└────────────────────────────────────────────────────┘
```

## Repository Structure

```
nexora-platform/
├── services/
│   ├── cognition-service/
│   ├── decision-engine/
│   ├── optimizer-service/
│   ├── meta-evaluator/
│   ├── architecture-engine/
│   ├── reflex-service/
│   ├── execution-controller/
│   └── audit-service/
├── infra/
│   ├── terraform/
│   ├── kubernetes/
│   └── docker/
├── governance/
│   ├── policies/
│   └── approval-engine/
├── ci-cd/
├── event-bus/
├── observability/
└── docs/
```

## Key Features

✔ **Multi-service LLM Cognition Layer** - Distributed LLM agents with swarm intelligence
✔ **Recursive Optimization Loop** - Self-improving optimization engine
✔ **Self-Design Architecture Engine** - Proposes infrastructure changes
✔ **Meta-Evaluation System** - Evaluates optimizer performance
✔ **Event-Driven Architecture** - Kafka-based distributed backbone
✔ **Kubernetes Execution** - AWS EKS with auto-scaling
✔ **Terraform Infrastructure** - IaC for AWS cloud resources
✔ **CI/CD with Governance** - GitHub Actions with approval gates
✔ **Full Observability** - Prometheus, Grafana, CloudWatch, OpenTelemetry
✔ **Immutable Audit Logs** - Complete governance trail

## Getting Started

1. Configure AWS credentials
2. Deploy infrastructure with Terraform
3. Deploy services to EKS
4. Monitor via Grafana dashboards

## Documentation

See `/docs` directory for:
- `architecture.md` - Detailed system architecture
- `recursion-model.md` - Recursive optimization model
- `governance.md` - Policy and approval framework
- `deployment.md` - Deployment procedures

## License

MIT
