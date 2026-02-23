"""
Mémoire Contextuelle - Module 3 de l'Architecture Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI

Responsabilités:
- Retenir les données pertinentes des échanges antérieurs
- Construire un profil utilisateur par session
- Extraire et stocker les entités clés (nom, domaine d'étude, niveau)
- Fournir un résumé de contexte pour enrichir le raisonnement
"""
import logging
import json
from datetime import datetime
from typing import Optional, Dict, List, Any
from collections import defaultdict

logger = logging.getLogger(__name__)


class ConversationMemory:
    """Mémoire d'une conversation individuelle"""

    def __init__(self, conversation_id: str):
        self.conversation_id = conversation_id
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

        # Historique complet des échanges
        self.history: List[Dict[str, str]] = []

        # Profil utilisateur inféré
        self.user_profile: Dict[str, Any] = {
            "name": None,
            "study_level": None,       # licence, master, doctorat
            "domain": None,            # informatique, mathématiques, etc.
            "language_pref": "fr",
            "expertise_level": "unknown",  # débutant, intermédiaire, avancé
        }

        # Entités mémorisées (sujets abordés, concepts clés)
        self.entities: List[str] = []

        # Sujets récurrents (compteur)
        self.topic_frequency: Dict[str, int] = defaultdict(int)

        # Retours d'expérience reçus
        self.feedback_history: List[Dict] = []

        # Indicateurs de session
        self.total_messages = 0
        self.positive_feedback_count = 0
        self.negative_feedback_count = 0

    def add_turn(self, role: str, content: str, metadata: Optional[Dict] = None):
        """Ajouter un tour de conversation"""
        turn = {
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        }
        if metadata:
            turn["metadata"] = metadata
        self.history.append(turn)
        self.updated_at = datetime.utcnow()
        if role == "user":
            self.total_messages += 1

    def update_profile(self, updates: Dict[str, Any]):
        """Mettre à jour le profil utilisateur inféré"""
        for key, value in updates.items():
            if key in self.user_profile and value is not None:
                self.user_profile[key] = value
        logger.debug(f"Profil mis a jour pour {self.conversation_id}: {self.user_profile}")

    def add_entity(self, entity: str):
        """Mémoriser une entité clé mentionnée"""
        entity = entity.strip().lower()
        if entity and entity not in self.entities:
            self.entities.append(entity)

    def increment_topic(self, topic: str):
        """Incrémenter la fréquence d'un sujet"""
        self.topic_frequency[topic.lower()] += 1

    def add_feedback(self, feedback_type: str, message_id: str, comment: Optional[str] = None):
        """Enregistrer un retour utilisateur"""
        self.feedback_history.append({
            "type": feedback_type,
            "message_id": message_id,
            "comment": comment,
            "timestamp": datetime.utcnow().isoformat()
        })
        if feedback_type == "positive":
            self.positive_feedback_count += 1
        elif feedback_type == "negative":
            self.negative_feedback_count += 1

    def get_recent_history(self, n_turns: int = 8) -> List[Dict[str, str]]:
        """Récupérer les N derniers tours (format messages Groq)"""
        recent = self.history[-n_turns * 2:] if len(self.history) > n_turns * 2 else self.history
        # Retourner seulement role + content pour l'API
        return [{"role": t["role"], "content": t["content"]} for t in recent]

    def get_context_summary(self) -> str:
        """Générer un résumé contextuel pour enrichir le raisonnement"""
        parts = []

        if self.user_profile.get("name"):
            parts.append(f"L'utilisateur s'appelle {self.user_profile['name']}.")

        if self.user_profile.get("domain"):
            parts.append(f"Domaine d'étude: {self.user_profile['domain']}.")

        if self.user_profile.get("study_level"):
            parts.append(f"Niveau: {self.user_profile['study_level']}.")

        if self.user_profile.get("expertise_level") != "unknown":
            parts.append(f"Niveau d'expertise: {self.user_profile['expertise_level']}.")

        top_topics = sorted(self.topic_frequency.items(), key=lambda x: x[1], reverse=True)[:3]
        if top_topics:
            topics_str = ", ".join([t[0] for t in top_topics])
            parts.append(f"Sujets fréquents: {topics_str}.")

        if self.entities:
            entities_str = ", ".join(self.entities[-5:])
            parts.append(f"Concepts recents: {entities_str}.")

        return " ".join(parts) if parts else ""

    def get_satisfaction_rate(self) -> float:
        """Taux de satisfaction basé sur les retours"""
        total = self.positive_feedback_count + self.negative_feedback_count
        if total == 0:
            return -1.0  # Pas encore de feedback
        return self.positive_feedback_count / total

    def to_dict(self) -> Dict:
        """Sérialiser en dictionnaire"""
        return {
            "conversation_id": self.conversation_id,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "total_messages": self.total_messages,
            "user_profile": self.user_profile,
            "entities": self.entities,
            "top_topics": dict(sorted(self.topic_frequency.items(),
                                      key=lambda x: x[1], reverse=True)[:5]),
            "satisfaction_rate": self.get_satisfaction_rate(),
        }


class MemoryService:
    """
    Service de Mémoire Contextuelle
    Gère toutes les conversations actives en mémoire
    (Extension possible vers une base vectorielle persistante)
    """

    def __init__(self, max_sessions: int = 500):
        self._sessions: Dict[str, ConversationMemory] = {}
        self.max_sessions = max_sessions
        logger.info("MemoryService initialise - memoire contextuelle active")

    def get_or_create(self, conversation_id: str) -> ConversationMemory:
        """Récupérer ou créer une session mémoire"""
        if conversation_id not in self._sessions:
            # Nettoyage si trop de sessions
            if len(self._sessions) >= self.max_sessions:
                self._evict_oldest()
            self._sessions[conversation_id] = ConversationMemory(conversation_id)
            logger.info(f"Nouvelle session memoire: {conversation_id}")
        return self._sessions[conversation_id]

    def get(self, conversation_id: str) -> Optional[ConversationMemory]:
        """Récupérer une session existante"""
        return self._sessions.get(conversation_id)

    def _evict_oldest(self):
        """Supprimer la session la plus ancienne"""
        if not self._sessions:
            return
        oldest_id = min(self._sessions.keys(),
                        key=lambda k: self._sessions[k].updated_at)
        del self._sessions[oldest_id]
        logger.debug(f"Session evictee: {oldest_id}")

    def infer_user_profile(self, memory: ConversationMemory, message: str):
        """
        Inférer des informations sur l'utilisateur depuis le message
        (Extraction légère sans LLM pour les patterns simples)
        """
        msg_lower = message.lower()

        # Détection du niveau d'étude
        if any(w in msg_lower for w in ["licence", "l1", "l2", "l3", "bachelor"]):
            memory.update_profile({"study_level": "licence"})
        elif any(w in msg_lower for w in ["master", "m1", "m2", "mastere"]):
            memory.update_profile({"study_level": "master"})
        elif any(w in msg_lower for w in ["doctorat", "phd", "these", "thèse"]):
            memory.update_profile({"study_level": "doctorat"})

        # Détection du domaine
        domain_keywords = {
            "informatique": ["code", "programmation", "python", "javascript", "algorithme",
                             "base de données", "réseau", "web", "logiciel"],
            "mathématiques": ["integral", "dérivée", "matrice", "probabilité", "statistique",
                              "équation", "algèbre", "géométrie"],
            "physique": ["mécanique", "thermodynamique", "électricité", "optique", "quantum"],
            "intelligence artificielle": ["machine learning", "deep learning", "neural",
                                          "ia", "intelligence artificielle", "modèle"],
            "big data": ["big data", "hadoop", "spark", "données massives", "analytics"],
        }
        for domain, keywords in domain_keywords.items():
            if any(kw in msg_lower for kw in keywords):
                memory.update_profile({"domain": domain})
                memory.increment_topic(domain)
                break

        # Extraction du prénom (pattern simple: "je m'appelle X", "mon nom est X")
        import re
        name_patterns = [
            r"je m'appelle\s+([A-Z][a-z]+)",
            r"mon nom est\s+([A-Z][a-z]+)",
            r"je suis\s+([A-Z][a-z]+)",
            r"appelle-moi\s+([A-Z][a-z]+)",
        ]
        for pattern in name_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                memory.update_profile({"name": match.group(1)})
                break

        # Niveau d'expertise inféré
        beginner_signals = ["je ne comprends pas", "c'est quoi", "expliez", "débutant",
                            "c'est quoi", "comment fonctionne", "qu'est-ce que"]
        advanced_signals = ["optimisation", "complexité", "architecture", "paradigme",
                            "heuristique", "convergence", "dérivée partielle"]

        if any(s in msg_lower for s in beginner_signals):
            memory.update_profile({"expertise_level": "débutant"})
        elif any(s in msg_lower for s in advanced_signals):
            memory.update_profile({"expertise_level": "avancé"})

    def get_stats(self) -> Dict:
        """Statistiques globales des sessions"""
        total_messages = sum(m.total_messages for m in self._sessions.values())
        avg_turns = total_messages / len(self._sessions) if self._sessions else 0

        return {
            "active_sessions": len(self._sessions),
            "total_messages": total_messages,
            "average_turns_per_session": round(avg_turns, 2),
        }


# Instance globale
memory_service = MemoryService()
