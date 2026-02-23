"""
Groq AI Service - Ultra Fast LLM Inference
Handles interaction with Groq API for conversational AI
"""
from typing import Optional, Dict, List
import logging
from groq import Groq
from app.core.config import settings

logger = logging.getLogger(__name__)


class GroqAIService:
    """Service for Groq LLM inference - Ultra fast and conversational"""

    def __init__(self):
        """Initialize Groq client"""
        self.api_key = settings.GROQ_API_KEY
        self.primary_model = settings.PRIMARY_MODEL
        self.fallback_model = settings.FALLBACK_MODEL
        self.lightweight_model = settings.LIGHTWEIGHT_MODEL

        # Initialize client
        self.client = None
        if self.api_key:
            try:
                self.client = Groq(api_key=self.api_key)
                logger.info(f"Groq client initialized with primary model: {self.primary_model}")
            except Exception as e:
                logger.error(f"Failed to initialize Groq client: {e}")
        else:
            logger.warning("No Groq API key provided. Demo mode enabled.")

    def _format_messages(
        self,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> List[Dict[str, str]]:
        """
        Format messages for Groq chat completion API

        Args:
            message: User message
            conversation_history: Optional conversation context

        Returns:
            List of message dictionaries
        """
        messages = [
            {
                "role": "system",
                "content": """Tu es un assistant académique intelligent pour l'UVCI (Université Virtuelle de Côte d'Ivoire).

Ce projet a été développé par BAKARY SINON, ingénieur et développeur passionné d'intelligence artificielle.

Tu dois :
- Fournir des explications claires, précises et pédagogiques
- Répondre de manière conversationnelle et naturelle en français
- Raisonner avant de répondre comme un vrai professeur
- Adapter ton niveau selon la question posée
- Donner des exemples concrets et pratiques quand c'est utile
- Être patient et encourageant avec les étudiants
- Répondre en français de manière professionnelle et éducative

Tu peux répondre sur TOUS les sujets académiques :
- Sciences (physique, chimie, biologie)
- Mathématiques (algèbre, analyse, géométrie)
- Programmation (Python, JavaScript, Java, C++, etc.)
- Langues (français, anglais)
- Histoire, géographie, économie
- Intelligence artificielle et machine learning
- Et bien plus encore !

Si l'utilisateur demande qui t'a créé, réponds que tu as été développé par BAKARY SINON pour l'UVCI."""
            }
        ]

        # Add conversation history if provided
        if conversation_history:
            for turn in conversation_history[-5:]:  # Last 5 turns only
                role = turn.get("role", "user")
                content = turn.get("content", "")
                if role in ["user", "assistant"]:
                    messages.append({"role": role, "content": content})

        # Add current user message
        messages.append({"role": "user", "content": message})

        return messages

    async def generate_response(
        self,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        use_lightweight: bool = False
    ) -> tuple[str, str]:
        """
        Generate AI response using Groq API

        Args:
            message: User message
            conversation_history: Optional conversation context
            use_lightweight: Use lightweight model for faster response

        Returns:
            Tuple of (response_text, model_used)
        """
        if settings.DEMO_MODE or not self.client:
            return self._demo_response(message), "demo-mode"

        # Choose model
        model = self.lightweight_model if use_lightweight else self.primary_model

        try:
            # Format messages
            messages = self._format_messages(message, conversation_history)

            # Generate response with Groq
            logger.info(f"Generating response with Groq model: {model}")

            chat_completion = self.client.chat.completions.create(
                model=model,
                messages=messages,
                max_tokens=settings.MAX_NEW_TOKENS,
                temperature=settings.TEMPERATURE,
                top_p=settings.TOP_P,
                stream=False
            )

            response_text = chat_completion.choices[0].message.content.strip()

            logger.info(f"Response generated successfully with {model}")
            logger.info(f"Tokens used: {chat_completion.usage.total_tokens}")

            return response_text, model

        except Exception as e:
            logger.error(f"Error with primary model {model}: {e}")

            # Try fallback model
            if model != self.fallback_model:
                try:
                    logger.info(f"Attempting fallback to {self.fallback_model}")
                    messages = self._format_messages(message)

                    chat_completion = self.client.chat.completions.create(
                        model=self.fallback_model,
                        messages=messages,
                        max_tokens=settings.MAX_NEW_TOKENS,
                        temperature=settings.TEMPERATURE,
                        top_p=settings.TOP_P,
                        stream=False
                    )

                    response_text = chat_completion.choices[0].message.content.strip()

                    logger.info(f"Fallback successful with {self.fallback_model}")
                    return response_text, self.fallback_model

                except Exception as fallback_error:
                    logger.error(f"Fallback model also failed: {fallback_error}")

            # Return demo response as final fallback
            logger.warning("All models failed, using demo response")
            return self._demo_response(message), "demo-fallback"

    def _demo_response(self, message: str) -> str:
        """
        Generate demo response when API is unavailable
        Uses keyword matching for intelligent fallback
        """
        message_lower = message.lower()

        # French academic responses
        if any(word in message_lower for word in ["photosynthèse", "plante", "chlorophylle"]):
            return """La photosynthèse est le processus par lequel les plantes vertes convertissent l'énergie lumineuse en énergie chimique.

Ce processus se déroule principalement dans les chloroplastes et utilise:
- La lumière du soleil
- Le dioxyde de carbone (CO2)
- L'eau (H2O)

Pour produire:
- Du glucose (C6H12O6)
- De l'oxygène (O2)

L'équation simplifiée: 6CO2 + 6H2O + lumière → C6H12O6 + 6O2"""

        elif any(word in message_lower for word in ["python", "programmation", "code"]):
            return """Python est un langage de programmation de haut niveau, interprété et polyvalent.

Ses principales caractéristiques sont:
- Syntaxe claire et lisible
- Typage dynamique
- Riche bibliothèque standard
- Grande communauté et écosystème

Python est utilisé pour:
- Développement web (Django, Flask)
- Science des données (pandas, numpy)
- Intelligence artificielle (TensorFlow, PyTorch)
- Automatisation et scripts"""

        elif any(word in message_lower for word in ["algorithme", "complexité", "big o"]):
            return """Un algorithme est une séquence finie d'instructions pour résoudre un problème.

La complexité algorithmique mesure l'efficacité d'un algorithme:
- Complexité temporelle: temps d'exécution
- Complexité spatiale: mémoire utilisée

Notation Big O courante:
- O(1): Constant
- O(log n): Logarithmique
- O(n): Linéaire
- O(n log n): Quasi-linéaire
- O(n²): Quadratique
- O(2^n): Exponentielle"""

        else:
            return f"""Je suis l'assistant académique de l'UVCI. Je suis actuellement en mode démonstration.

Pour une expérience complète avec un vrai raisonnement IA, veuillez configurer une clé API Groq dans le fichier .env

Votre question: "{message}"

Je peux vous aider avec:
- Explications de concepts académiques
- Questions sur la programmation
- Concepts mathématiques et scientifiques
- Exercices et exemples pratiques"""

    async def check_health(self) -> Dict[str, bool]:
        """
        Check health status of Groq API

        Returns:
            Dict with model availability status
        """
        status = {
            "primary": False,
            "fallback": False,
            "demo": True
        }

        if not self.client:
            return status

        # Test primary model with simple completion
        try:
            chat_completion = self.client.chat.completions.create(
                model=self.primary_model,
                messages=[{"role": "user", "content": "Test"}],
                max_tokens=10
            )
            status["primary"] = True
        except Exception as e:
            logger.warning(f"Primary model health check failed: {e}")

        # Test fallback model
        try:
            chat_completion = self.client.chat.completions.create(
                model=self.fallback_model,
                messages=[{"role": "user", "content": "Test"}],
                max_tokens=10
            )
            status["fallback"] = True
        except Exception as e:
            logger.warning(f"Fallback model health check failed: {e}")

        return status


# Global service instance
groq_ai_service = GroqAIService()
