"""NEXORA Recursive Optimizer Service - Continuous optimization loop."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import logging
from prometheus_client import Counter, Histogram, generate_latest
import time

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

optimizer_proposals = Counter('nexora_optimizer_proposals_total', 'Total optimization proposals', ['action'])
optimizer_improvement = Histogram('nexora_optimizer_improvement_score', 'Improvement score', ['action'])

app = FastAPI(
    title="NEXORA Optimizer Service",
    description="Recursive optimization engine",
    version="1.0.0"
)


class OptimizationRequest(BaseModel):
    """Optimization request."""
    timestamp: float
    latency_p99: float
    cpu_utilization: float
    memory_utilization: float
    error_rate: float
    cost_per_hour: float
    budget: float
    event_queue_depth: int
    services: Dict[str, Dict[str, Any]]


class Proposal(BaseModel):
    """Optimization proposal."""
    action: str
    target_service: str
    parameters: Dict[str, Any]
    estimated_improvement: float
    estimated_cost: float
    risk_level: str
    confidence: float


class OptimizationResponse(BaseModel):
    """Optimization response."""
    proposals: List[Proposal]
    recommended_action: Optional[str] = None
    overall_improvement_potential: float


@app.post("/optimize", response_model=OptimizationResponse)
async def optimize(request: OptimizationRequest) -> OptimizationResponse:
    """Generate optimization proposals based on current metrics."""
    start_time = time.time()
    proposals: List[Proposal] = []
    
    try:
        # Latency optimization
        if request.latency_p99 > 120 and request.cpu_utilization < 0.85:
            proposals.append(Proposal(
                action="SCALE_UP",
                target_service="cognition-service",
                parameters={"replicas": min(10, int(request.cpu_utilization * 15))},
                estimated_improvement=0.35,
                estimated_cost=50,
                risk_level="low",
                confidence=0.92
            ))
        
        # CPU optimization
        if request.cpu_utilization > 0.85:
            proposals.append(Proposal(
                action="SCALE_UP",
                target_service="optimizer-service",
                parameters={"replicas": 3},
                estimated_improvement=0.40,
                estimated_cost=45,
                risk_level="low",
                confidence=0.95
            ))
        
        # Cost optimization
        if request.cost_per_hour > request.budget:
            proposals.append(Proposal(
                action="REDUCE_REPLICAS",
                target_service="meta-evaluator",
                parameters={"replicas": 1},
                estimated_improvement=0.20,
                estimated_cost=-30,
                risk_level="medium",
                confidence=0.85
            ))
        
        # Event queue optimization
        if request.event_queue_depth > 50000:
            proposals.append(Proposal(
                action="SWITCH_TO_STREAM_PROCESSING",
                target_service="event-bus",
                parameters={"mode": "stream", "parallelism": 8},
                estimated_improvement=0.60,
                estimated_cost=100,
                risk_level="high",
                confidence=0.75
            ))
        
        # Error rate optimization
        if request.error_rate > 0.05:
            proposals.append(Proposal(
                action="ADD_CIRCUIT_BREAKER",
                target_service="decision-engine",
                parameters={"threshold": 0.05, "timeout_seconds": 30},
                estimated_improvement=0.50,
                estimated_cost=10,
                risk_level="low",
                confidence=0.88
            ))
        
        # Memory optimization
        if request.memory_utilization > 0.85:
            proposals.append(Proposal(
                action="ADD_CACHE_LAYER",
                target_service="cognition-service",
                parameters={"cache_type": "redis", "ttl_seconds": 300},
                estimated_improvement=0.30,
                estimated_cost=25,
                risk_level="low",
                confidence=0.90
            ))
        
        # Calculate overall improvement potential
        if proposals:
            overall_improvement = sum(p.estimated_improvement for p in proposals) / len(proposals)
        else:
            overall_improvement = 0.0
        
        # Determine recommended action
        recommended_action = None
        if proposals:
            sorted_proposals = sorted(proposals, key=lambda p: p.estimated_improvement, reverse=True)
            recommended_action = sorted_proposals[0].action
        
        optimizer_proposals.labels(action=recommended_action or "none").inc()
        optimizer_improvement.labels(action="overall").observe(overall_improvement)
        
        logger.info(f"Generated {len(proposals)} optimization proposals")
        
        return OptimizationResponse(
            proposals=proposals,
            recommended_action=recommended_action,
            overall_improvement_potential=overall_improvement
        )
        
    except Exception as e:
        logger.error(f"Optimization failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "optimizer-service"}


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
