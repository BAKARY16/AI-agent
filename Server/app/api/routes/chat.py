"""
Chat API routes - Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI
"""
import logging
from fastapi import APIRouter, HTTPException, status
from app.models.schemas import ChatRequest, ChatResponse
from app.services.autonomous_agent import autonomous_agent

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat(request: ChatRequest):
    """
    Chat endpoint - Pipeline Agent IA Autonome UVCI

    Pipeline: NLP -> Memoire -> Outils -> Raisonnement -> LLM -> Formation Continue
    """
    try:
        logger.info(
            f"[API /chat] message={request.message[:60]}..., "
            f"conv_id={request.conversation_id}"
        )

        agent_response = await autonomous_agent.process(
            message=request.message,
            conversation_id=request.conversation_id
        )

        return ChatResponse(
            response=agent_response.response,
            conversation_id=agent_response.conversation_id,
            message_id=agent_response.message_id,
            model_used=agent_response.model_used,
            intent=agent_response.intent,
            domain=agent_response.domain,
            complexity=agent_response.complexity,
            reasoning_steps=agent_response.reasoning_steps,
            tools_used=agent_response.tools_used,
            timestamp=agent_response.timestamp,
        )

    except Exception as e:
        logger.error(f"Erreur critique dans /chat: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur agent: {str(e)}"
        )
