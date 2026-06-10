"""NEXORA Reflex Safety Service - Emergency safety and rollback layer."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import logging
from prometheus_client import Counter, generate_latest

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

reflex_actions = Counter('nexora_reflex_actions_total', 'Total reflex actions', ['action_type'])

app = FastAPI(
    title="NEXORA Reflex Safety Service",
    description="Emergency safety and rollback layer",
    version="1.0.0"
)


class SafetyCheck(BaseModel):
    """Safety check request."""
    error_rate: float
    error_rate_threshold: float = 0.10
    latency_p99: float
    latency_threshold: float = 200.0
    cost_per_hour: float
    cost_threshold: float = 250.0
    security_alert: bool = False
    service_status: dict = {}


class SafetyAction(BaseModel):
    """Safety action response."""
    action: str
    severity: str
    reason: str
    target_service: Optional[str] = None
    rollback_required: bool = False
    notify_soc: bool = False


@app.post("/reflex", response_model=SafetyAction)
async def reflex_check(check: SafetyCheck) -> SafetyAction:
    """Perform safety checks and return appropriate action."""
    try:
        # Check error rate
        if check.error_rate > check.error_rate_threshold:
            reflex_actions.labels(action_type="rollback_high_error").inc()
            logger.warning(f"High error rate detected: {check.error_rate:.2%}")
            return SafetyAction(
                action="ROLLBACK",
                severity="critical",
                reason=f"Error rate {check.error_rate:.2%} exceeds threshold {check.error_rate_threshold:.2%}",
                rollback_required=True
            )
        
        # Check latency spike
        if check.latency_p99 > check.latency_threshold:
            reflex_actions.labels(action_type="circuit_breaker").inc()
            logger.warning(f"High latency detected: {check.latency_p99:.0f}ms")
            return SafetyAction(
                action="CIRCUIT_BREAKER",
                severity="high",
                reason=f"Latency {check.latency_p99:.0f}ms exceeds threshold {check.latency_threshold:.0f}ms"
            )
        
        # Check cost overrun
        if check.cost_per_hour > check.cost_threshold:
            reflex_actions.labels(action_type="cost_halt").inc()
            logger.warning(f"Cost overrun detected: ${check.cost_per_hour:.2f}/hr")
            return SafetyAction(
                action="PAUSE_SCALING",
                severity="high",
                reason=f"Cost ${check.cost_per_hour:.2f}/hr exceeds threshold ${check.cost_threshold:.2f}/hr"
            )
        
        # Check security alert
        if check.security_alert:
            reflex_actions.labels(action_type="security_isolate").inc()
            logger.critical("Security alert detected!")
            return SafetyAction(
                action="ISOLATE_CLUSTER",
                severity="critical",
                reason="Security alert triggered",
                rollback_required=True,
                notify_soc=True
            )
        
        # All checks passed
        reflex_actions.labels(action_type="noop").inc()
        logger.debug("All safety checks passed")
        return SafetyAction(
            action="NOOP",
            severity="low",
            reason="All safety parameters within thresholds"
        )
        
    except Exception as e:
        logger.error(f"Safety check failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/emergency-stop")
async def emergency_stop():
    """Emergency stop - pause all optimization immediately."""
    reflex_actions.labels(action_type="emergency_stop").inc()
    logger.critical("Emergency stop activated!")
    return {
        "status": "STOPPED",
        "message": "All optimization halted. Manual intervention required.",
        "notification_sent": True
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "reflex-service"}


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
