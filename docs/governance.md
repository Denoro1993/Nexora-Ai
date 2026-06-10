# NEXORA Governance Framework

## Overview

Governance in NEXORA ensures that recursive intelligence remains safe, controllable, and auditable. The framework consists of:

1. **Policy Engine** - Defines what changes are allowed
2. **Approval Gates** - Human and automated checks
3. **Audit System** - Immutable record of all actions
4. **Safety Layer** - Emergency stops and rollbacks
5. **Compliance Framework** - Regulatory adherence

## Policy Types

### 1. Scaling Policies

```yaml
PolicyName: max-replica-policy
Scope: All services
Rules:
  - service: cognition-service
    min_replicas: 1
    max_replicas: 10
    max_increase_per_action: 2
    cooldown_period: 5m
  
  - service: optimizer-service
    min_replicas: 1
    max_replicas: 5
    max_increase_per_action: 1
    cooldown_period: 10m

Enforced: Yes
ViolationAction: REJECT_AND_ALERT
```

### 2. Cost Policies

```yaml
PolicyName: cost-control-policy
Scope: All operations
Rules:
  - daily_budget: $5000
  - hourly_budget: $250
  - max_increase_per_action: 10%
  - max_total_increase_per_day: 20%
  - alert_at: 80% of budget
  - halt_at: 100% of budget

Enforced: Yes
ViolationAction: REJECT_AND_ALERT
```

### 3. Architectural Policies

```yaml
PolicyName: architecture-change-policy
Scope: Service topology changes
Rules:
  - require_human_approval: true
  - require_staging_test: true
  - staging_duration_hours: 24
  - max_canary_traffic_percent: 25
  - require_rollback_plan: true
  - deployment_window: "22:00-06:00 UTC"
  - approval_required_roles:
    - platform-lead
    - devops-lead

Enforced: Yes
ViolationAction: REJECT_AND_ALERT
```

### 4. Security Policies

```yaml
PolicyName: security-policy
Scope: All services
Rules:
  - require_pod_security_policy: true
  - require_network_policies: true
  - require_tls_for_external: true
  - require_secret_encryption: true
  - allowed_registries:
    - 123456789.dkr.ecr.us-east-1.amazonaws.com
  - security_alert_auto_isolate: true
  - security_alert_notify_soc: true

Enforced: Yes
ViolationAction: ISOLATE_AND_ALERT
```

## Approval Gates

### Level 1: Automated Policy Check

```
Action: Scale cognition-service to 5 replicas

Step 1: Policy Validation
├─ Check: Is target within max_replicas (10)? → YES
├─ Check: Does increase exceed max_increase_per_action (2)? → NO
├─ Check: Is cooldown expired? → YES
├─ Check: Does this exceed daily_budget? → NO
└─ Result: PASS

Step 2: Safety Validation
├─ Check: Are dependencies available? → YES
├─ Check: Is cluster capacity sufficient? → YES
├─ Check: Can we rollback? → YES
└─ Result: PASS

Step 3: Auto-Approval Decision
├─ Risk Score = 0.25 (LOW)
├─ Threshold = 0.3
└─ Decision: AUTO-APPROVE

Action → Execute
```

### Level 2: Human Review (For Higher Risk)

```
Action: Merge cognition-service and decision-engine

Step 1-3: [Same as above, but]
└─ Result: REQUIRES_HUMAN_REVIEW (Risk Score = 0.65)

Step 4: Human Approval Request
├─ Send to: platform-lead, devops-lead
├─ Include:
│  ├─ Proposal details
│  ├─ Risk assessment
│  ├─ Rollback plan
│  ├─ Impact analysis
│  └─ Historical success rate (92%)
├─ SLA: 15 minutes
└─ Escalation: Platform Lead overrides after 1 hour

Step 5: Approval Received
├─ Approver: devops-lead
├─ Reason: "Aligns with performance roadmap"
├─ Conditions: "Requires 24h staging first"
└─ Decision: APPROVE_WITH_CONDITIONS

Action → Execute (with staging phase)
```

## Execution Workflow

```
┌─────────────────────┐
│  Action Proposed    │
└──────────┬──────────┘
           ↓
┌─────────────────────────────────────┐
│ 1. Policy Validation                │
│    - Check all policies             │
│    - Validate constraints           │
└──────────┬──────────────────────────┘
           ↓
      PASS? ──NO──→ REJECT (log and alert)
           │
          YES
           ↓
┌─────────────────────────────────────┐
│ 2. Risk Assessment                  │
│    - Calculate risk score           │
│    - Check safety limits            │
└──────────┬──────────────────────────┘
           ↓
      Risk < 0.3? ──YES──→ Goto Step 4 (Auto-Approve)
           │
           NO
           ↓
      Risk < 0.7? ──NO──→ REJECT (too risky)
           │
          YES
           ↓
┌─────────────────────────────────────┐
│ 3. Human Approval                   │
│    - Create approval request        │
│    - Wait for response (SLA: 15m)   │
│    - Log decision                   │
└──────────┬──────────────────────────┘
           ↓
      Approved? ──NO──→ REJECT (log and alert)
           │
          YES
           ↓
┌─────────────────────────────────────┐
│ 4. Pre-Execution Checks             │
│    - Health checks                  │
│    - Dependency verification        │
│    - Rollback plan validation       │
└──────────┬──────────────────────────┘
           ↓
      All OK? ──NO──→ ABORT (log and alert)
           │
          YES
           ↓
┌─────────────────────────────────────┐
│ 5. Execute Action                   │
│    - Run action                     │
│    - Record execution ID            │
│    - Start monitoring               │
└──────────┬──────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│ 6. Monitor & Evaluate               │
│    - Watch metrics (5 min)          │
│    - Check for anomalies            │
│    - Measure improvement            │
└──────────┬──────────────────────────┘
           ↓
      Success? ──NO──→ ROLLBACK
           │           (if needed)
          YES
           ↓
┌─────────────────────────────────────┐
│ 7. Audit & Complete                 │
│    - Create immutable audit entry   │
│    - Calculate improvement metrics  │
│    - Update model                   │
└─────────────────────────────────────┘
```

## Audit System

### Immutable Audit Record

Each action generates an immutable audit entry:

```json
{
  "audit_id": "aud-2024-06-10-001234",
  "timestamp": "2024-06-10T14:23:45Z",
  "action_type": "SCALE",
  "action_id": "act-2024-06-10-567890",
  "service": "cognition-service",
  "previous_state": {
    "replicas": 3,
    "cpu_utilization": 0.75,
    "latency_p99": 125
  },
  "proposed_state": {
    "replicas": 5
  },
  "decision_workflow": {
    "policy_validation": "PASS",
    "risk_score": 0.25,
    "approval_type": "AUTO",
    "approval_timestamp": "2024-06-10T14:23:30Z"
  },
  "execution": {
    "executed_at": "2024-06-10T14:23:45Z",
    "executed_by": "nexora-optimizer",
    "execution_status": "SUCCESS"
  },
  "outcome": {
    "new_state": {
      "replicas": 5,
      "cpu_utilization": 0.68,
      "latency_p99": 95
    },
    "improvement_score": 0.82,
    "cost_impact": 0.18,
    "timestamp": "2024-06-10T14:28:45Z"
  },
  "signature": "sha256:abc123...",
  "stored_in": "s3://nexora-audit/2024/06/10/001234"
}
```

### Compliance Queries

```sql
-- Who approved this action?
SELECT approval_request.approver, approval_request.reason
FROM audit_log
WHERE audit_id = 'aud-2024-06-10-001234'

-- What actions happened in the past 24 hours?
SELECT audit_id, action_type, service, outcome.improvement_score
FROM audit_log
WHERE timestamp > now() - interval '24 hours'
ORDER BY timestamp DESC

-- Which actions had negative outcomes?
SELECT audit_id, action_type, service, outcome.improvement_score
FROM audit_log
WHERE outcome.improvement_score < 0
AND timestamp > now() - interval '7 days'
```

## Rollback Procedures

### Automatic Rollback

Triggered automatically if:

```
1. Error Rate > 10% for 5 consecutive minutes
2. Latency increases by > 100% from baseline
3. Cost spike > 50% in 1 hour
4. Security alert detected
5. Service crash or restart loop detected
```

### Manual Rollback

```
1. Human identifies issue
2. Clicks "Rollback" in UI
3. Action goes through approval (expedited)
4. Rollback executed
5. Audit entry created
6. Post-rollback analysis triggered
```

## Human-in-the-Loop Overrides

### Pause All Optimization

```bash
# Command: Suspend all optimization immediately
kubectl patch service nexora-optimizer --type merge \
  -p '{"spec": {"paused": true}}'

# Effect:
# - All pending actions cancelled
# - All optimization services stop
# - System reverts to manual control
# - Alert sent to on-call team
```

### Emergency Isolation

```bash
# Command: Isolate nexora cluster from production changes
kubectl label namespace nexora nexora-mode=isolated
kubectl apply -f policies/isolation-network-policy.yaml

# Effect:
# - Nexora cluster cannot execute infrastructure changes
# - Only read-only mode allowed
# - Alert sent to security team
```

## Compliance Reports

### Monthly Governance Report

```
Report Period: 2024-06-01 to 2024-06-30

Execution Summary:
  Total Actions: 4,271
  Auto-Approved: 4,132 (96.7%)
  Human-Approved: 139 (3.3%)
  Rejected: 12 (0.3%)
  Rolled Back: 8 (0.2%)

Success Metrics:
  Average Improvement Score: 0.78
  Actions with Positive Outcome: 4,181 (97.9%)
  Actions with Negative Outcome: 18 (0.4%)
  Neutral Outcomes: 72 (1.7%)

Policy Compliance:
  Policy Violations Detected: 0
  Security Violations: 0
  Cost Overruns: 0
  SLA Breaches: 2 (0.05%)

Audit Trail:
  Total Audit Records: 4,271
  Records Queried by Compliance: 23
  Records Needing Investigation: 0

Governance Status: COMPLIANT ✓
```
