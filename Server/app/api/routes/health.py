"""
Health check API routes - Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI
"""
import logging
from fastapi import APIRouter, status
from app.models.schemas import HealthResponse
from app.core.config import settings
from app.services.groq_service import groq_ai_service
from app.services.autonomous_agent import autonomous_agent

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health", response_model=HealthResponse, status_code=status.HTTP_200_OK)
async def health_check():
    """
    Health check - verifie l'etat de l'agent et de tous ses modules
    """
    try:
        model_status = await groq_ai_service.check_health()

        if model_status["primary"] or model_status["fallback"]:
            overall_status = "healthy"
        elif model_status.get("demo"):
            overall_status = "degraded"
        else:
            overall_status = "unhealthy"

        # Statut des modules de l'agent
        agent_stats = autonomous_agent.get_global_stats()
        agent_modules = agent_stats.get("modules", {})

        return HealthResponse(
            status=overall_status,
            version=settings.API_VERSION,
            model_status=model_status,
            agent_modules=agent_modules,
        )

    except Exception as e:
        logger.error(f"Erreur health check: {e}")
        return HealthResponse(
            status="unhealthy",
            version=settings.API_VERSION,
            model_status={"primary": False, "fallback": False, "demo": True},
        )
