"""
Feedback and statistics API routes - Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI

Le feedback alimente la Formation Continue (Module 5 de l'architecture)
"""
import logging
from fastapi import APIRouter, HTTPException, status
from app.models.schemas import FeedbackRequest, FeedbackResponse, StatsResponse
from app.services.logger_service import interaction_logger
from app.services.autonomous_agent import autonomous_agent

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["feedback"])


@router.post("/feedback", response_model=FeedbackResponse, status_code=status.HTTP_200_OK)
async def submit_feedback(request: FeedbackRequest):
    """
    Soumettre un feedback - alimente la Formation Continue de l'agent
    """
    try:
        logger.info(
            f"[FEEDBACK] {request.feedback_type} pour "
            f"msg={request.message_id}, conv={request.conversation_id}"
        )

        # Enregistrer dans le logger pour apprentissage futur
        success = interaction_logger.log_feedback(
            conversation_id=request.conversation_id,
            message_id=request.message_id,
            feedback_type=request.feedback_type,
            comment=request.comment
        )

        # Transmettre a l'agent pour adaptation en temps reel (Formation Continue)
        autonomous_agent.record_feedback(
            conversation_id=request.conversation_id,
            message_id=request.message_id,
            feedback_type=request.feedback_type,
            comment=request.comment
        )

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Echec de l'enregistrement du feedback"
            )

        msg = (
            "Merci pour votre avis positif !"
            if request.feedback_type == "positive"
            else "Merci pour votre retour, l'agent va s'ameliorer."
        )

        return FeedbackResponse(success=True, message=msg)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erreur feedback: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur: {str(e)}"
        )


@router.get("/stats", response_model=StatsResponse, status_code=status.HTTP_200_OK)
async def get_statistics():
    """Statistiques d'utilisation du système"""
    try:
        stats = interaction_logger.get_stats()
        return StatsResponse(
            total_conversations=stats["total_conversations"],
            total_messages=stats["total_messages"],
            positive_feedback=stats["positive_feedback"],
            negative_feedback=stats["negative_feedback"],
            satisfaction_rate=stats["satisfaction_rate"],
            models_usage=stats["models_usage"]
        )
    except Exception as e:
        logger.error(f"Erreur stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur: {str(e)}"
        )
