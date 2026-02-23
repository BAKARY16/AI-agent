"""
Agent IA Autonome UVCI - Orchestrateur Principal
Auteur: BAKARY SINON | Fablab UVCI

Architecture complète (d'après le rapport de recherche):
  [Message Utilisateur]
        ↓
  [1. Module NLP]        → Intention, Domaine, Complexité, Entités
        ↓
  [2. Mémoire Contextuelle] → Historique, Profil Utilisateur, Contexte
        ↓
  [3. Interface d'Exécution] → Outils: Calculatrice, DateTime, UVCI-KB
        ↓
  [4. Moteur de Raisonnement] → Prompt System Dynamique, Plan CoT
        ↓
  [5. Génération LLM (Groq)] → Réponse contextualisée et raisonnée
        ↓
  [6. Formation Continue]     → Mise à jour mémoire, log pour apprentissage
        ↓
  [Réponse Enrichie]

Innovation vs rapport: Pipeline complet avec feedback loop en temps réel
"""
import logging
import uuid
from datetime import datetime
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass, field

from app.services.nlp_module import nlp_module, NLPAnalysis, IntentType
from app.services.memory_service import memory_service, ConversationMemory
from app.services.agent_tools import agent_tools
from app.services.reasoning_engine import reasoning_engine
from app.services.logger_service import interaction_logger
from app.core.config import settings

logger = logging.getLogger(__name__)


@dataclass
class AgentResponse:
    """Réponse complète de l'agent avec métadonnées"""
    response: str
    conversation_id: str
    message_id: str
    model_used: str
    intent: str
    domain: str
    complexity: str
    reasoning_steps: List[str] = field(default_factory=list)
    tools_used: List[str] = field(default_factory=list)
    memory_context: Optional[str] = None
    timestamp: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> Dict:
        return {
            "response": self.response,
            "conversation_id": self.conversation_id,
            "message_id": self.message_id,
            "model_used": self.model_used,
            "intent": self.intent,
            "domain": self.domain,
            "complexity": self.complexity,
            "reasoning_steps": self.reasoning_steps,
            "tools_used": self.tools_used,
            "timestamp": self.timestamp.isoformat(),
        }


class AutonomousAgent:
    """
    Agent IA Autonome UVCI

    Orchestre les 5 modules de l'architecture:
    1. Module NLP
    2. Moteur de Raisonnement
    3. Mémoire Contextuelle
    4. Interface d'Exécution
    5. Formation Continue (via logging et adaptation)
    """

    def __init__(self):
        self.nlp = nlp_module
        self.memory = memory_service
        self.tools = agent_tools
        self.reasoning = reasoning_engine
        logger.info(
            "AutonomousAgent UVCI initialise - Architecture 5 modules active\n"
            "  [NLP] → [Memoire] → [Outils] → [Raisonnement] → [LLM] → [Apprentissage]"
        )

    async def process(
        self,
        message: str,
        conversation_id: Optional[str] = None
    ) -> AgentResponse:
        """
        Pipeline principal de traitement d'un message

        Args:
            message: Message de l'utilisateur
            conversation_id: ID de la conversation (créé si absent)

        Returns:
            AgentResponse avec réponse et métadonnées complètes
        """
        # Générer les IDs
        conv_id = conversation_id or f"conv_{uuid.uuid4().hex[:12]}"
        msg_id = f"msg_{uuid.uuid4().hex[:12]}"

        logger.info(f"[AGENT] Processing: conv={conv_id}, msg={msg_id}")

        # =============================================
        # ÉTAPE 1: MODULE NLP - Analyser l'intention
        # =============================================
        session_memory = self.memory.get_or_create(conv_id)
        has_history = len(session_memory.history) > 0

        analysis: NLPAnalysis = self.nlp.analyze(message, has_history=has_history)
        logger.info(
            f"[NLP] Intent={analysis.intent.value}, "
            f"Domain={analysis.domain.value}, "
            f"Complexity={analysis.complexity.value}"
        )

        # =============================================
        # ÉTAPE 2: MÉMOIRE CONTEXTUELLE - Enrichir le profil
        # =============================================
        self.memory.infer_user_profile(session_memory, message)

        # Mémoriser les entités extraites
        for entity in analysis.entities:
            session_memory.add_entity(entity)
        for kw in analysis.keywords:
            session_memory.increment_topic(kw)

        # Récupérer le contexte mémoire
        memory_summary = session_memory.get_context_summary()
        recent_history = session_memory.get_recent_history(n_turns=6)
        user_expertise = session_memory.user_profile.get("expertise_level", "unknown")

        logger.info(f"[MEMOIRE] Profil: {session_memory.user_profile}")

        # =============================================
        # ÉTAPE 3: INTERFACE D'EXÉCUTION - Activer les outils
        # =============================================
        tool_results = ""
        tools_used = []

        if analysis.requires_tools:
            tool_results = self.tools.get_tool_results_for_prompt(
                analysis.requires_tools,
                message
            )
            tools_used = [t for t in analysis.requires_tools
                          if t in ["calculator", "datetime", "uvci_knowledge_base"]]
            if tool_results:
                logger.info(f"[OUTILS] Actifs: {analysis.requires_tools}")

        # =============================================
        # ÉTAPE 4: MOTEUR DE RAISONNEMENT - Construire le plan
        # =============================================
        reasoning_plan = self.reasoning.plan(analysis)

        # Construire le prompt système dynamique
        system_prompt = self.reasoning.build_system_prompt(
            analysis=analysis,
            memory_summary=memory_summary,
            tool_results=tool_results,
            user_expertise=user_expertise
        )

        # Choisir le modèle optimal
        model = self.reasoning.select_model(analysis)

        logger.info(
            f"[RAISONNEMENT] Approche={reasoning_plan.approach}, "
            f"Format={reasoning_plan.expected_format}, Modele={model}"
        )

        # =============================================
        # GÉNÉRATION LLM avec contexte enrichi
        # =============================================
        response_text, model_used = await self.reasoning.generate(
            message=message,
            system_prompt=system_prompt,
            conversation_history=recent_history,
            model=model
        )

        # =============================================
        # ÉTAPE 5: FORMATION CONTINUE - Mémoriser et logger
        # =============================================
        # Ajouter le tour à la mémoire
        session_memory.add_turn("user", message, metadata={"msg_id": msg_id})
        session_memory.add_turn("assistant", response_text, metadata={
            "model": model_used,
            "intent": analysis.intent.value,
        })

        # Logger l'interaction pour l'apprentissage futur
        try:
            interaction_logger.log_interaction(
                conversation_id=conv_id,
                message_id=msg_id,
                user_message=message,
                ai_response=response_text,
                model_used=model_used,
                metadata={
                    "intent": analysis.intent.value,
                    "domain": analysis.domain.value,
                    "complexity": analysis.complexity.value,
                    "tools_used": tools_used,
                    "user_expertise": user_expertise,
                }
            )
        except Exception as log_err:
            logger.warning(f"Erreur logging: {log_err}")

        # Incrémenter le compteur de conversions nouvelles
        if not conversation_id:
            try:
                interaction_logger.increment_conversations()
            except Exception:
                pass

        logger.info(f"[AGENT] Reponse generee: {len(response_text)} caracteres")

        return AgentResponse(
            response=response_text,
            conversation_id=conv_id,
            message_id=msg_id,
            model_used=model_used,
            intent=analysis.intent.value,
            domain=analysis.domain.value,
            complexity=analysis.complexity.value,
            reasoning_steps=reasoning_plan.steps,
            tools_used=tools_used,
            memory_context=memory_summary if memory_summary else None,
        )

    def record_feedback(
        self,
        conversation_id: str,
        message_id: str,
        feedback_type: str,
        comment: Optional[str] = None
    ) -> bool:
        """
        Enregistrer un retour utilisateur et adapter la stratégie

        C'est le coeur de la Formation Continue:
        - Mémoriser le feedback dans la session
        - Ajuster le profil utilisateur si nécessaire
        - Logger pour l'apprentissage futur du système

        Returns:
            True si enregistré avec succès
        """
        session = self.memory.get(conversation_id)
        if not session:
            logger.warning(f"Session introuvable pour feedback: {conversation_id}")
            return False

        # Mémoriser dans la session
        session.add_feedback(feedback_type, message_id, comment)

        # Si feedback négatif répété → ajuster le niveau de réponse
        if feedback_type == "negative":
            neg_count = session.negative_feedback_count
            if neg_count >= 2:
                # L'utilisateur n'est pas satisfait → essayer un niveau plus simple
                current_expertise = session.user_profile.get("expertise_level", "unknown")
                if current_expertise == "avancé":
                    session.update_profile({"expertise_level": "intermédiaire"})
                    logger.info(f"[APPRENTISSAGE] Niveau ajuste: avancé → intermédiaire")
                elif current_expertise in ["unknown", "intermédiaire"]:
                    session.update_profile({"expertise_level": "débutant"})
                    logger.info(f"[APPRENTISSAGE] Niveau ajuste: → débutant")

        logger.info(
            f"[APPRENTISSAGE] Feedback {feedback_type} enregistre: "
            f"conv={conversation_id}, msg={message_id}"
        )
        return True

    def get_session_stats(self, conversation_id: str) -> Optional[Dict]:
        """Retourner les statistiques d'une session"""
        session = self.memory.get(conversation_id)
        if not session:
            return None
        return session.to_dict()

    def get_global_stats(self) -> Dict:
        """Retourner les statistiques globales de l'agent"""
        memory_stats = self.memory.get_stats()

        try:
            logger_stats = interaction_logger.get_stats()
        except Exception:
            logger_stats = {}

        return {
            "agent": "UVCI-Agent Autonome",
            "developer": "BAKARY SINON",
            "architecture": "5-Module Autonomous AI Agent",
            "modules": {
                "nlp": "actif",
                "reasoning": "actif" if reasoning_engine.client else "no-api-key",
                "memory": "actif",
                "tools": "actif",
                "continuous_learning": "actif",
            },
            "memory_stats": memory_stats,
            "interaction_stats": logger_stats,
        }


# Instance globale de l'agent
autonomous_agent = AutonomousAgent()
