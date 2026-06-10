"""NEXORA Cognition Service - LLM-driven reasoning and state analysis."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import logging
from prometheus_client import Counter, Histogram, generate_latest
import time

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

cognition_decisions = Counter('nexora_cognition_decisions_total', 'Total cognition decisions', ['service'])
cognition_duration = Histogram('nexora_cognition_duration_seconds', 'Cognition processing duration', ['service'])

app = FastAPI(
    title="NEXORA Cognition Service",
    description="LLM-driven reasoning and state analysis",
    version="1.0.0"
)


class SystemState(BaseModel):
    """Current system state."""
    timestamp: float
    latency_p99: float
    cpu_utilization: float
    memory_utilization: float
    error_rate: float
    cost_per_hour: float
    budget_remaining: float
    services: Dict[str, Dict[str, Any]]


class CognitionOutput(BaseModel):
    """Cognition service output."""
    latency_trend: str
    cpu_trend: str
    error_trend: str
    cost_trend: str
    risk_score: float
    recommendations: List[str]
    confidence_level: float


@app.post("/think", response_model=CognitionOutput)
async def think(state: SystemState) -> CognitionOutput:
    """Analyze system state and generate recommendations."""
    start_time = time.time()
    
    try:
        latency_trend = "increasing" if state.latency_p99 > 100 else "stable"
        cpu_trend = "high" if state.cpu_utilization > 0.7 else "normal"
        error_trend = "elevated" if state.error_rate > 0.05 else "normal"
        cost_trend = "overrun" if state.cost_per_hour > 200 else "normal"
        
        risk_score = (
            (state.latency_p99 / 200) * 0.3 +
            state.cpu_utilization * 0.3 +
            state.error_rate * 0.2 +
            (1 - state.budget_remaining / 5000) * 0.2
        )
        risk_score = min(1.0, risk_score)
        
        recommendations = []
        if state.latency_p99 > 100 and state.cpu_utilization > 0.7:
            recommendations.append("SCALE_UP")
        if state.error_rate > 0.05:
            recommendations.append("INVESTIGATE_ERRORS")
        if state.cost_per_hour > 200:
            recommendations.append("OPTIMIZE_RESOURCES")
        if state.memory_utilization > 0.8:
            recommendations.append("ADD_MEMORY")
        
        confidence_level = 0.95 - (risk_score * 0.2)
        
        output = CognitionOutput(
            latency_trend=latency_trend,
            cpu_trend=cpu_trend,
            error_trend=error_trend,
            cost_trend=cost_trend,
            risk_score=risk_score,
            recommendations=recommendations,
            confidence_level=confidence_level
        )
        
        cognition_decisions.labels(service='cognition').inc()
        cognition_duration.labels(service='cognition').observe(time.time() - start_time)
        logger.info(f"Cognition analysis complete. Risk score: {risk_score:.2f}")
        return output
        
    except Exception as e:
        logger.error(f"Cognition analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "cognition-service"}


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
