# NEXORA Ω - Deployment Guide

## Prerequisites

- AWS Account with appropriate permissions
- kubectl configured for EKS access
- Terraform installed (v1.0+)
- Docker installed for building images
- GitHub secrets configured

## Deployment Steps

### 1. Infrastructure Setup (Terraform)

```bash
# Initialize Terraform
cd infra/terraform
terraform init -backend-config="bucket=nexora-terraform-state"

# Plan deployment
terraform plan -var-file="production.tfvars"

# Apply infrastructure
terraform apply -var-file="production.tfvars"
```

### 2. Configure AWS Credentials

Set the following GitHub secrets:
- `AWS_ACCOUNT_ID` - Your AWS account ID
- `AWS_REGION` - AWS region (default: us-east-1)

### 3. Deploy via GitHub Actions

Push to main branch to trigger deployment:

```bash
git checkout main
git merge nexora-platform-setup
git push origin main
```

The CI/CD pipeline will:
1. Build all microservices
2. Push images to ECR
3. Deploy to EKS
4. Run health checks
5. Send notifications

### 4. Verify Deployment

```bash
# Check cluster
aws eks describe-cluster --name nexora-production

# List services
kubectl get pods -n nexora

# Port forward to test services
kubectl port-forward svc/cognition-service 8000:8000 -n nexora
curl http://localhost:8000/health
```

### 5. Monitor with Prometheus & Grafana

```bash
# Access Prometheus
kubectl port-forward svc/prometheus 9090:9090 -n nexora

# Access Grafana (if deployed)
kubectl port-forward svc/grafana 3000:3000 -n nexora
# Default credentials: admin/admin
```

## Service Endpoints

| Service | Port | Endpoint |
|---------|------|----------|
| Cognition | 8000 | /think, /health, /metrics |
| Optimizer | 8001 | /optimize, /health, /metrics |
| Meta-Evaluator | 8002 | /evaluate-optimizer, /health, /metrics |
| Reflex Safety | 8003 | /reflex, /emergency-stop, /health |
| Architecture Engine | 8004 | /propose-architecture, /health |
| Execution Controller | 8005 | /execute, /rollback, /health |
| Audit Service | 8006 | /record-audit-event, /compliance-report, /health |

## Scaling

### Auto-Scaling

Services are configured with HPA (Horizontal Pod Autoscaler):

```bash
# View HPA status
kubectl get hpa -n nexora

# Manual scaling (if needed)
kubectl scale deployment cognition-service --replicas=5 -n nexora
```

### Cost Optimization

Daily budget: $5,000 | Hourly budget: $250

Monitor costs:
```bash
kubectl logs -f deployment/optimizer-service -n nexora | grep "cost"
```

## Troubleshooting

### Pod crashes

```bash
kubectl describe pod <pod-name> -n nexora
kubectl logs <pod-name> -n nexora
```

### Rollback deployment

```bash
kubectl rollout undo deployment/cognition-service -n nexora
kubectl rollout history deployment/cognition-service -n nexora
```

### Emergency stop

```bash
# Pause all optimization
kubectl patch service nexora-optimizer --type merge \
  -p '{\"spec\": {\"paused\": true}}' -n nexora
```

## Security

- All services use HTTPS internally
- Pod security policies enforced
- Network policies restrict traffic
- Audit logs stored in immutable S3 bucket
- IAM roles follow least privilege

## Maintenance

### Daily
- Monitor error rates (target: < 5%)
- Check resource utilization
- Review optimization decisions

### Weekly
- Review audit logs
- Check governance compliance
- Validate backup integrity

### Monthly
- Run compliance report
- Update policies as needed
- Performance tuning

## Support

For issues or questions:
1. Check logs: `kubectl logs -f <pod> -n nexora`
2. Review metrics: Access Prometheus dashboard
3. Check governance: Access Audit Service compliance reports
4. Contact: NEXORA Platform Team
