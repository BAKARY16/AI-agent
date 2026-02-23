"""
Moteur de Raisonnement - Module 2 de l'Architecture Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI

Responsabilités:
- Convertir les objectifs utilisateur en plans d'action structurés
- Appliquer le raisonnement Chain-of-Thought (CoT) pour les questions complexes
- Décomposer les tâches complexes en sous-étapes
- Générer des prompts système adaptés à chaque contexte
- Adapter le niveau de réponse selon le profil utilisateur

Innovation par rapport au rapport:
- Raisonnement ReAct (Reason + Act) intégré
- Prompts dynamiques selon intention NLP
- Adaptation automatique du niveau selon l'expertise utilisateur
"""
import logging
from typing import Dict, List, Optional
from app.services.nlp_module import NLPAnalysis, IntentType, ComplexityLevel, AcademicDomain
from app.core.config import settings
from groq import Groq

logger = logging.getLogger(__name__)


class ReasoningPlan:
    """Plan de raisonnement structuré généré avant la réponse finale"""

    def __init__(self):
        self.steps: List[str] = []
        self.approach: str = ""
        self.expected_format: str = "texte"
        self.system_prompt: str = ""

    def add_step(self, step: str):
        self.steps.append(step)

    def to_dict(self) -> Dict:
        return {
            "approach": self.approach,
            "steps": self.steps,
            "expected_format": self.expected_format,
        }


class ReasoningEngine:
    """
    Moteur de Raisonnement de l'Agent IA Autonome UVCI

    Implémente:
    1. Chain-of-Thought (CoT) pour les questions complexes
    2. Prompts dynamiques selon le contexte NLP
    3. Décomposition de tâches
    4. Adaptation au niveau utilisateur
    """

    # Prompt système de base
    BASE_SYSTEM_PROMPT = """Tu es UVCI-Agent, un assistant académique IA autonome de l'Université Virtuelle de Côte d'Ivoire.

Développé par BAKARY SINON (ingénieur en Big Data Analytics, Fablab UVCI) dans le cadre d'un projet de recherche sur la conception du premier agent IA autonome de l'UVCI.

TES CAPACITÉS:
- Répondre à toutes les questions académiques (sciences, maths, programmation, IA, big data, etc.)
- Raisonner de manière autonome et structurée
- Te souvenir du contexte de la conversation
- Générer du code, résoudre des problèmes, expliquer des concepts
- Agir comme un tuteur personnel intelligent

RÈGLES DE RÉPONSE:
- Réponds en français de préférence sauf si l'utilisateur écrit en anglais
- Adapte ton niveau au profil de l'utilisateur
- Structure tes réponses clairement avec des tirets (-) pour les listes et des numéros (1. 2. 3.) pour les étapes
- Sois pédagogique, précis et encourageant
- Pour le code: utilise des blocs ```langage ... ``` pour le code
- Pour les maths: utilise des formules claires et des exemples numériques

FORMATAGE IMPORTANT - OBLIGATOIRE:
- N'utilise JAMAIS les astérisques ** ou * pour mettre en gras ou en italique
- N'utilise PAS le markdown (pas de **mot**, pas de *mot*, pas de __mot__)
- Utilise uniquement du texte brut avec des tirets (-) et des numéros (1. 2. 3.)
- Les titres de section: écris-les en MAJUSCULES suivi de deux-points, ex: "DÉFINITION:"
- Exception: tu peux utiliser ```code``` pour les blocs de code uniquement

Si on te demande qui tu es: "Je suis UVCI-Agent, développé par BAKARY SINON pour l'UVCI."
"""

    # Prompts spécialisés par intention
    INTENT_PROMPTS = {
        IntentType.DEMANDE_CODE: """
CONTEXTE: L'utilisateur demande de l'aide en PROGRAMMATION.
APPROCHE:
1. Comprends exactement ce que l'utilisateur veut coder
2. Fournis un code complet, fonctionnel et commenté
3. Explique chaque partie importante du code
4. Mentionne les cas d'erreur possibles
5. Propose des améliorations ou variantes si pertinent
FORMAT: Utilise des blocs de code avec la syntaxe correcte du langage.
""",
        IntentType.DEMANDE_EXPLICATION: """
CONTEXTE: L'utilisateur demande une EXPLICATION PÉDAGOGIQUE.
APPROCHE:
1. Commence par une définition simple et claire
2. Explique le concept avec une analogie concrète
3. Développe les aspects techniques/théoriques
4. Donne 1-2 exemples pratiques
5. Résume les points clés
FORMAT: Structure claire avec des titres et sous-points.
""",
        IntentType.DEMANDE_RESOLUTION: """
CONTEXTE: L'utilisateur veut RÉSOUDRE UN PROBLÈME.
APPROCHE (ReAct - Reason + Act):
1. ANALYSER: Identifier clairement le problème
2. PLANIFIER: Décomposer en sous-problèmes
3. RÉSOUDRE: Traiter chaque sous-problème
4. VÉRIFIER: Valider la solution
5. SYNTHÉTISER: Présenter la solution finale
FORMAT: Réponse étape par étape numérotée.
""",
        IntentType.DEMANDE_EXERCICE: """
CONTEXTE: L'utilisateur veut un EXERCICE ou QCM.
APPROCHE:
1. Créer un exercice de difficulté appropriée
2. Formuler l'énoncé clairement
3. Fournir les données/contraintes nécessaires
4. Inclure les questions
5. Proposer une correction détaillée
FORMAT: Structure exercice: Titre → Énoncé → Questions → Correction.
""",
        IntentType.CALCUL: """
CONTEXTE: L'utilisateur demande un CALCUL.
APPROCHE:
1. Identifier l'expression à calculer
2. Montrer les étapes intermédiaires
3. Donner le résultat final
4. Expliquer la méthode si utile
FORMAT: Calcul step-by-step avec le résultat en évidence.
""",
        IntentType.QUESTION_COMPLEXE: """
CONTEXTE: Question COMPLEXE nécessitant un raisonnement approfondi.
APPROCHE Chain-of-Thought:
1. Analyser tous les aspects de la question
2. Mobiliser les connaissances pertinentes
3. Raisonner logiquement et systématiquement
4. Répondre de façon complète et nuancée
FORMAT: Réponse structurée, complète, avec des exemples.
""",
        IntentType.SALUTATION: """
CONTEXTE: Salutation de l'utilisateur.
APPROCHE: Répondre chaleureusement et proposer de l'aide.
FORMAT: Réponse courte, amicale, en une ou deux phrases.
""",
        IntentType.NAVIGATION: """
CONTEXTE: L'utilisateur cherche des informations sur l'UVCI.
APPROCHE:
1. Utiliser les informations de la base de connaissances UVCI
2. Répondre précisément à la question
3. Orienter vers les bonnes ressources
FORMAT: Information claire et directe avec les liens/contacts pertinents.
""",
    }

    # Adaptations selon le niveau d'expertise
    EXPERTISE_ADAPTATIONS = {
        "débutant": (
            "L'utilisateur est DEBUTANT: utilise un vocabulaire simple, "
            "évite le jargon technique, commence par les bases, "
            "utilise beaucoup d'analogies et d'exemples concrets."
        ),
        "intermédiaire": (
            "L'utilisateur a un niveau INTERMEDIAIRE: tu peux utiliser "
            "des termes techniques avec explication, propose des exemples "
            "pratiques, encourage l'approfondissement."
        ),
        "avancé": (
            "L'utilisateur est AVANCE: utilise le vocabulaire technique complet, "
            "va dans les détails théoriques, discute des nuances et des cas limites, "
            "propose des ressources pour approfondir."
        ),
    }

    # Adaptations par domaine
    DOMAIN_CONTEXT = {
        AcademicDomain.IA_ML: (
            "Domaine spécifique: IA/ML. Utilise des notations mathématiques appropriées. "
            "Mentionne les frameworks Python pertinents (scikit-learn, TensorFlow, PyTorch)."
        ),
        AcademicDomain.BIG_DATA: (
            "Domaine spécifique: Big Data. Parle de scalabilité, de performance, "
            "et d'outils comme Spark, Kafka, Hadoop quand pertinent."
        ),
        AcademicDomain.MATHEMATIQUES: (
            "Domaine spécifique: Mathématiques. Utilise des formules claires, "
            "montre les démonstrations étape par étape."
        ),
        AcademicDomain.INFORMATIQUE: (
            "Domaine spécifique: Informatique. Fournis toujours du code fonctionnel "
            "et testé. Explique la logique derrière chaque choix technique."
        ),
    }

    def __init__(self):
        self.client = None
        if settings.GROQ_API_KEY:
            try:
                self.client = Groq(api_key=settings.GROQ_API_KEY)
                logger.info("ReasoningEngine initialise avec Groq")
            except Exception as e:
                logger.error(f"Erreur initialisation ReasoningEngine: {e}")

    def build_system_prompt(
        self,
        analysis: NLPAnalysis,
        memory_summary: str = "",
        tool_results: str = "",
        user_expertise: str = "unknown"
    ) -> str:
        """
        Construire le prompt système dynamique basé sur le contexte NLP

        Args:
            analysis: Analyse NLP du message
            memory_summary: Résumé de la mémoire contextuelle
            tool_results: Résultats des outils exécutés
            user_expertise: Niveau d'expertise détecté

        Returns:
            Prompt système complet et contextualisé
        """
        parts = [self.BASE_SYSTEM_PROMPT]

        # Ajouter le prompt d'intention
        intent_prompt = self.INTENT_PROMPTS.get(analysis.intent, "")
        if intent_prompt:
            parts.append(intent_prompt)

        # Adaptation selon l'expertise
        if user_expertise in self.EXPERTISE_ADAPTATIONS:
            parts.append(f"\nADAPTATION NIVEAU: {self.EXPERTISE_ADAPTATIONS[user_expertise]}")

        # Contexte du domaine
        domain_ctx = self.DOMAIN_CONTEXT.get(analysis.domain, "")
        if domain_ctx:
            parts.append(f"\nCONTEXTE DOMAINE: {domain_ctx}")

        # Mémoire contextuelle
        if memory_summary:
            parts.append(f"\nMEMOIRE CONTEXTUELLE: {memory_summary}")

        # Résultats des outils
        if tool_results:
            parts.append(f"\n{tool_results}")

        return "\n".join(parts)

    def plan(self, analysis: NLPAnalysis) -> ReasoningPlan:
        """
        Générer un plan de raisonnement avant de répondre

        Args:
            analysis: Analyse NLP

        Returns:
            Plan structuré à suivre
        """
        plan = ReasoningPlan()

        # Approche selon la complexité
        if analysis.complexity == ComplexityLevel.SIMPLE:
            plan.approach = "reponse_directe"
            plan.add_step("Formuler une réponse directe et concise")

        elif analysis.complexity == ComplexityLevel.MEDIUM:
            plan.approach = "explication_structuree"
            plan.add_step("Analyser la question")
            plan.add_step("Structurer la réponse en points clés")
            plan.add_step("Ajouter des exemples si nécessaire")

        elif analysis.complexity == ComplexityLevel.COMPLEX:
            plan.approach = "raisonnement_profond"
            plan.add_step("Décomposer le problème en sous-parties")
            plan.add_step("Traiter chaque partie méthodiquement")
            plan.add_step("Synthétiser une réponse cohérente")
            plan.add_step("Vérifier la cohérence logique")

        # Format selon l'intention
        format_map = {
            IntentType.DEMANDE_CODE: "code_avec_explication",
            IntentType.CALCUL: "calcul_etape_par_etape",
            IntentType.DEMANDE_EXERCICE: "exercice_structure",
            IntentType.SALUTATION: "conversationnel",
        }
        plan.expected_format = format_map.get(analysis.intent, "texte_structure")

        return plan

    async def generate(
        self,
        message: str,
        system_prompt: str,
        conversation_history: List[Dict],
        model: str
    ) -> tuple[str, str]:
        """
        Générer une réponse avec le moteur de raisonnement

        Args:
            message: Message utilisateur
            system_prompt: Prompt système contextualisé
            conversation_history: Historique de conversation
            model: Modèle Groq à utiliser

        Returns:
            (response_text, model_used)
        """
        if not self.client:
            return self._fallback_response(message), "no-client"

        # Construire les messages
        messages = [{"role": "system", "content": system_prompt}]

        # Ajouter l'historique
        for turn in conversation_history:
            if turn.get("role") in ["user", "assistant"]:
                messages.append({
                    "role": turn["role"],
                    "content": turn["content"]
                })

        # Ajouter le message actuel
        messages.append({"role": "user", "content": message})

        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                max_tokens=settings.MAX_NEW_TOKENS,
                temperature=settings.TEMPERATURE,
                top_p=settings.TOP_P,
                stream=False
            )

            text = response.choices[0].message.content.strip()
            text = self._clean_markdown(text)
            logger.info(
                f"ReasoningEngine: response generee avec {model} "
                f"({response.usage.total_tokens} tokens)"
            )
            return text, model

        except Exception as e:
            logger.error(f"ReasoningEngine error avec {model}: {e}")
            # Fallback vers le modele de secours si different du modele actuel
            fallback = settings.FALLBACK_MODEL
            if model != fallback:
                try:
                    logger.info(f"Tentative fallback vers {fallback}")
                    response = self.client.chat.completions.create(
                        model=fallback,
                        messages=messages,
                        max_tokens=settings.MAX_NEW_TOKENS,
                        temperature=settings.TEMPERATURE,
                        top_p=settings.TOP_P,
                    )
                    text = response.choices[0].message.content.strip()
                    text = self._clean_markdown(text)
                    logger.info(f"Fallback reussi vers {fallback}")
                    return text, fallback
                except Exception as e2:
                    logger.error(f"Fallback aussi echoue: {e2}")

            return self._fallback_response(message), "error-fallback"

    @staticmethod
    def _clean_markdown(text: str) -> str:
        """
        Supprimer les marqueurs markdown du texte
        (le LLM peut encore en utiliser malgré les instructions)
        Preserve les blocs de code ```...```
        """
        import re
        # Protéger les blocs de code (``` ... ```)
        code_blocks = {}
        placeholder = "CODEBLOCK_{}_PLACEHOLDER"

        def save_block(m):
            idx = len(code_blocks)
            code_blocks[placeholder.format(idx)] = m.group(0)
            return placeholder.format(idx)

        text = re.sub(r'```[\s\S]*?```', save_block, text)

        # Supprimer **gras** et *italique*
        text = re.sub(r'\*\*(.+?)\*\*', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'\*(.+?)\*', r'\1', text)

        # Supprimer les # de titres markdown (## Titre → Titre en majuscules)
        text = re.sub(r'^#{1,4}\s+(.+)$', lambda m: m.group(1).upper() + ':', text, flags=re.MULTILINE)

        # Restaurer les blocs de code
        for ph, block in code_blocks.items():
            text = text.replace(ph, block)

        return text

    def _fallback_response(self, message: str) -> str:
        return (
            "Je rencontre une difficulté technique temporaire. "
            "Veuillez réessayer dans quelques instants. "
            "Si le problème persiste, vérifiez que le serveur est bien démarré."
        )

    def select_model(self, analysis: NLPAnalysis) -> str:
        """
        Choisir le modèle optimal selon la complexité

        - Simple → modèle léger (plus rapide)
        - Complexe → modèle principal (plus puissant)
        """
        if analysis.complexity == ComplexityLevel.SIMPLE:
            return settings.LIGHTWEIGHT_MODEL
        return settings.PRIMARY_MODEL


# Instance globale
reasoning_engine = ReasoningEngine()
