"""NEXORA Meta-Evaluation Service - Evaluates optimizer performance."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Any
import logging
from prometheus_client import Counter, Gauge, generate_latest
import time

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

meta_eval_score = Gauge('nexora_meta_eval_score', 'Meta-evaluation score', ['metric'])
meta_eval_refinements = Counter('nexora_meta_eval_refinements_total', 'Refinement triggers')

app = FastAPI(
    title="NEXORA Meta-Evaluator Service",
    description="Evaluates optimizer performance and triggers refinement",
    version="1.0.0"
)


class EvaluationRequest(BaseModel):
    """Meta-evaluation request."""
    timestamp: float
    proposals_count: int
    approved_proposals: int
    rejected_proposals: int
    execution_count: int
    successful_executions: int
    failed_executions: int
    rollback_count: int
    latency_improvement_percent: float
    cost_reduction_percent: float
    stability_score: float
    error_rate_reduction: float


class EvaluationResult(BaseModel):
    """Meta-evaluation result."""
    overall_score: float
    approval_rate: float
    success_rate: float
    improvement_score: float
    stability_score: float
    recommendation: str
    action: str
    confidence: float


@app.post("/evaluate-optimizer", response_model=EvaluationResult)
async def evaluate_optimizer(request: EvaluationRequest) -> EvaluationResult:
    """Evaluate optimizer performance and determine if refinement is needed."""
    try:
        # Calculate metrics
        total_proposals = request.proposals_count
        approval_rate = request.approved_proposals / total_proposals if total_proposals > 0 else 0.0
        success_rate = request.successful_executions / request.execution_count if request.execution_count > 0 else 0.0
        
        # Calculate improvement score (weighted average)
        improvement_score = (
            max(0, min(1, request.latency_improvement_percent / 0.5)) * 0.4 +
            max(0, min(1, request.cost_reduction_percent / 0.3)) * 0.3 +
            request.stability_score * 0.2 +
            request.error_rate_reduction * 0.1
        )
        
        # Penalize for rollbacks
        rollback_penalty = request.rollback_count * 0.05
        improvement_score = max(0, improvement_score - rollback_penalty)
        
        # Overall score
        overall_score = (
            improvement_score * 0.5 +
            success_rate * 0.3 +
            approval_rate * 0.2
        )
        
        # Determine action
        action = "STABLE"
        recommendation = "Optimizer performing well. Continue monitoring."
        confidence = min(0.99, overall_score + 0.1)
        
        if overall_score < 0.6:
            action = "REFINE_OPTIMIZER_LOGIC"
            recommendation = "Optimizer performance degraded. Adjusting proposal criteria."
            confidence = 0.85
            meta_eval_refinements.inc()
        elif approval_rate < 0.5:
            action = "INCREASE_VALIDATION"
            recommendation = "High rejection rate detected. Increasing validation checks."
            confidence = 0.80
            meta_eval_refinements.inc()
        elif request.rollback_count > 5:
            action = "REDUCE_AGGRESSIVENESS"
            recommendation = "Multiple rollbacks detected. Reducing proposal aggressiveness."
            confidence = 0.75
            meta_eval_refinements.inc()
        elif improvement_score > 0.8 and success_rate > 0.95:
            action = "INCREASE_AGGRESSIVENESS"
            recommendation = "Optimizer performing exceptionally. Can increase proposal frequency."
            confidence = 0.95
        
        meta_eval_score.labels(metric="overall").set(overall_score)
        meta_eval_score.labels(metric="improvement").set(improvement_score)
        meta_eval_score.labels(metric="success").set(success_rate)
        
        logger.info(f"Meta-evaluation complete. Overall score: {overall_score:.2f}. Action: {action}")
        
        return EvaluationResult(
            overall_score=overall_score,
            approval_rate=approval_rate,
            success_rate=success_rate,
            improvement_score=improvement_score,
            stability_score=request.stability_score,
            recommendation=recommendation,
            action=action,
            confidence=confidence
        )
        
    except Exception as e:
        logger.error(f"Meta-evaluation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "meta-evaluator"}


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
