"""
Hugging Face AI Service
Handles interaction with Hugging Face Inference API
"""
from typing import Optional, Dict, Any
import logging
from huggingface_hub import InferenceClient
from app.core.config import settings

logger = logging.getLogger(__name__)


class HuggingFaceService:
    """Service for Hugging Face model inference"""

    def __init__(self):
        """Initialize Hugging Face client"""
        self.api_key = settings.HUGGINGFACE_API_KEY
        self.primary_model = settings.PRIMARY_MODEL
        self.fallback_model = settings.FALLBACK_MODEL
        self.lightweight_model = settings.LIGHTWEIGHT_MODEL

        # Initialize client
        self.client = None
        if self.api_key:
            try:
                self.client = InferenceClient(token=self.api_key)
                logger.info(f"Hugging Face client initialized with primary model: {self.primary_model}")
            except Exception as e:
                logger.error(f"Failed to initialize Hugging Face client: {e}")
        else:
            logger.warning("No Hugging Face API key provided. Demo mode enabled.")

    def _format_prompt(self, message: str, system_prompt: Optional[str] = None) -> str:
        """
        Format user message with system prompt for instruction-tuned models

        Args:
            message: User message
            system_prompt: Optional system prompt for context

        Returns:
            Formatted prompt string
        """
        if system_prompt is None:
            system_prompt = """Tu es un assistant académique pour l'UVCI (Université Virtuelle de Côte d'Ivoire).
Tu dois fournir des explications claires, précises et pédagogiques sur des sujets académiques.
Réponds toujours en français de manière professionnelle et éducative."""

        # Format for Llama/Mistral instruction models
        formatted_prompt = f"""<|begin_of_text|><|start_header_id|>system<|end_header_id|>

{system_prompt}<|eot_id|><|start_header_id|>user<|end_header_id|>

{message}<|eot_id|><|start_header_id|>assistant<|end_header_id|>

"""
        return formatted_prompt

    async def generate_response(
        self,
        message: str,
        conversation_history: Optional[list[Dict[str, str]]] = None,
        use_lightweight: bool = False
    ) -> tuple[str, str]:
        """
        Generate AI response using Hugging Face Inference API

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
            # Format prompt
            prompt = self._format_prompt(message)

            # Add conversation history if provided
            if conversation_history:
                history_text = self._format_history(conversation_history)
                prompt = f"{history_text}\n\n{prompt}"

            # Generate response
            logger.info(f"Generating response with model: {model}")

            response = self.client.text_generation(
                model=model,
                prompt=prompt,
                max_new_tokens=settings.MAX_NEW_TOKENS,
                temperature=settings.TEMPERATURE,
                top_p=settings.TOP_P,
                repetition_penalty=settings.REPETITION_PENALTY,
                return_full_text=False
            )

            logger.info(f"Response generated successfully with {model}")
            return response.strip(), model

        except Exception as e:
            logger.error(f"Error with primary model {model}: {e}")

            # Try fallback model
            if model != self.fallback_model:
                try:
                    logger.info(f"Attempting fallback to {self.fallback_model}")
                    prompt = self._format_prompt(message)

                    response = self.client.text_generation(
                        model=self.fallback_model,
                        prompt=prompt,
                        max_new_tokens=settings.MAX_NEW_TOKENS,
                        temperature=settings.TEMPERATURE,
                        top_p=settings.TOP_P,
                        repetition_penalty=settings.REPETITION_PENALTY,
                        return_full_text=False
                    )

                    logger.info(f"Fallback successful with {self.fallback_model}")
                    return response.strip(), self.fallback_model

                except Exception as fallback_error:
                    logger.error(f"Fallback model also failed: {fallback_error}")

            # Return demo response as final fallback
            logger.warning("All models failed, using demo response")
            return self._demo_response(message), "demo-fallback"

    def _format_history(self, history: list[Dict[str, str]]) -> str:
        """Format conversation history for context"""
        formatted = []
        for turn in history[-5:]:  # Last 5 turns only
            role = turn.get("role", "user")
            content = turn.get("content", "")
            formatted.append(f"{role}: {content}")
        return "\n".join(formatted)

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

Pour une expérience complète, veuillez configurer une clé API Hugging Face dans le fichier .env

Votre question: "{message}"

Je peux vous aider avec:
- Explications de concepts académiques
- Questions sur la programmation
- Concepts mathématiques et scientifiques
- Exercices et exemples pratiques"""

    async def check_health(self) -> Dict[str, bool]:
        """
        Check health status of available models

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

        # Test primary model
        try:
            self.client.text_generation(
                model=self.primary_model,
                prompt="Test",
                max_new_tokens=10
            )
            status["primary"] = True
        except Exception as e:
            logger.warning(f"Primary model health check failed: {e}")

        # Test fallback model
        try:
            self.client.text_generation(
                model=self.fallback_model,
                prompt="Test",
                max_new_tokens=10
            )
            status["fallback"] = True
        except Exception as e:
            logger.warning(f"Fallback model health check failed: {e}")

        return status


# Global service instance
huggingface_service = HuggingFaceService()
