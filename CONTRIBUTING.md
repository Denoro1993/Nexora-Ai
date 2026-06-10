# NEXORA Ω - Contributing Guide

## Development Setup

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- kubectl
- AWS CLI

### Local Development

1. **Clone repository**
```bash
git clone https://github.com/Denoro1993/Nexora-Ai.git
cd Nexora-Ai
```

2. **Start services locally**
```bash
docker-compose up -d
```

3. **Verify services**
```bash
docker-compose ps
```

4. **Access services**
- Cognition: http://localhost:8000
- Optimizer: http://localhost:8001
- Meta-Evaluator: http://localhost:8002
- Reflex: http://localhost:8003
- Architecture Engine: http://localhost:8004
- Execution Controller: http://localhost:8005
- Audit Service: http://localhost:8006
- Decision Engine: http://localhost:8007
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Code Structure

```
services/
  ├── cognition-service/      # LLM reasoning
  ├── optimizer-service/      # Optimization engine
  ├── meta-evaluator/         # Self-improvement
  ├── reflex-service/         # Safety layer
  ├── architecture-engine/    # Self-design
  ├── execution-controller/   # Action execution
  ├── audit-service/          # Compliance
  └── decision-engine/        # Consensus

infra/
  ├── terraform/              # Infrastructure as Code
  └── kubernetes/             # K8s manifests

docs/
  ├── architecture.md
  ├── recursion-model.md
  ├── governance.md
  ├── deployment.md
  ├── api-reference.md
  └── QUICKSTART.md
```

## Making Changes

### Adding a New Service

1. Create service directory:
```bash
mkdir services/my-service
```

2. Create files:
```bash
touch services/my-service/{main.py,requirements.txt,Dockerfile}
```

3. Implement FastAPI service

4. Add Dockerfile

5. Update docker-compose.yml

6. Add Kubernetes manifests

### Modifying Existing Services

1. Create feature branch:
```bash
git checkout -b feature/my-feature
```

2. Make changes

3. Test locally:
```bash
docker-compose up --build
```

4. Commit and push:
```bash
git add .
git commit -m "feat: description"
git push origin feature/my-feature
```

5. Create Pull Request

## Testing

### Unit Tests
```bash
python -m pytest tests/unit/ -v
```

### Integration Tests
```bash
python -m pytest tests/integration/ -v
```

### Health Checks
```bash
for port in 8000 8001 8002 8003 8004 8005 8006 8007; do
  curl http://localhost:$port/health
done
```

## Deployment

### Staging Deployment
```bash
git checkout staging
git merge feature/my-feature
git push origin staging
# Triggers staging CI/CD
```

### Production Deployment
```bash
git checkout main
git merge feature/my-feature
git push origin main
# Triggers production CI/CD
```

## Documentation

### Update Architecture
Edit `docs/architecture.md`

### Update API Reference
Edit `docs/api-reference.md`

### Update Recursion Model
Edit `docs/recursion-model.md`

### Update Governance
Edit `docs/governance.md`

## Performance Guidelines

- **Latency Target**: < 100ms p99
- **CPU Target**: < 70% utilization
- **Memory Target**: < 75% utilization
- **Error Rate Target**: < 1%
- **Availability Target**: 99.9%

## Security Guidelines

- All services use HTTPS internally
- No hardcoded credentials
- Use AWS Secrets Manager for sensitive data
- Follow least privilege principle
- Enable audit logging

## Code Style

- Python: PEP 8
- Type hints for all functions
- Docstrings for all classes/functions
- 80 character line limit
- Use black for formatting

```bash
black services/
pylint services/
```

## Monitoring

### Prometheus Queries
```
# Service availability
up{job="nexora"}

# Request latency
rate(http_requests_total[5m])

# Error rate
rate(http_requests_total{status=~"5.."}[5m])
```

### Log Aggregation
```bash
# View logs
kubectl logs -f deployment/cognition-service -n nexora

# Search logs
kubectl logs -l app=cognition-service -n nexora | grep "ERROR"
```

## Troubleshooting

### Service won't start
```bash
docker logs <service_name>
docker-compose logs -f <service_name>
```

### Port already in use
```bash
lsof -i :8000
kill -9 <PID>
```

### Memory issues
```bash
docker stats
# Increase docker memory limits
```

## Support

- Issues: GitHub Issues
- Discussions: GitHub Discussions
- Slack: #nexora-platform

## Code Review Checklist

- [ ] Tests pass
- [ ] Documentation updated
- [ ] No hardcoded secrets
- [ ] Performance acceptable
- [ ] Security reviewed
- [ ] Changelog updated
- [ ] PR description clear

---

**Thank you for contributing to NEXORA! 🚀**
