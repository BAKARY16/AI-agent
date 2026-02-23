"""
Module NLP - Module 1 de l'Architecture Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI

Responsabilités:
- Déchiffrer les demandes et intentions formulées par les utilisateurs
- Classifier l'intention (question, tâche, clarification, feedback...)
- Extraire les entités clés (sujet, concepts, actions demandées)
- Évaluer la complexité pour router vers le bon moteur
- Détecter la langue et le ton
"""
import logging
import re
from typing import Dict, List, Optional, Tuple
from enum import Enum

logger = logging.getLogger(__name__)


class IntentType(str, Enum):
    """Types d'intentions possibles"""
    QUESTION_SIMPLE = "question_simple"          # Question factuelle courte
    QUESTION_COMPLEXE = "question_complexe"      # Question nécessitant raisonnement
    DEMANDE_EXPLICATION = "demande_explication"  # Demande d'explication pédagogique
    DEMANDE_EXERCICE = "demande_exercice"        # Demande d'exercice ou devoir
    DEMANDE_RESOLUTION = "demande_resolution"   # Résoudre un problème précis
    DEMANDE_CODE = "demande_code"               # Demande de code/programmation
    CALCUL = "calcul"                           # Calcul mathématique
    SALUTATION = "salutation"                   # Bonjour, merci, etc.
    FEEDBACK = "feedback"                       # Retour sur une réponse
    NAVIGATION = "navigation"                   # Où trouver quelque chose à l'UVCI
    AUTRE = "autre"                             # Cas non classifiés


class ComplexityLevel(str, Enum):
    """Niveau de complexité du traitement requis"""
    SIMPLE = "simple"       # Réponse directe possible
    MEDIUM = "medium"       # Raisonnement léger
    COMPLEX = "complex"     # Raisonnement profond + décomposition


class AcademicDomain(str, Enum):
    """Domaines académiques détectés"""
    INFORMATIQUE = "informatique"
    MATHEMATIQUES = "mathematiques"
    PHYSIQUE = "physique"
    CHIMIE = "chimie"
    BIOLOGIE = "biologie"
    IA_ML = "ia_et_machine_learning"
    BIG_DATA = "big_data"
    LANGUES = "langues"
    ADMINISTRATION = "administration_uvci"
    AUTRE = "autre"


class NLPAnalysis:
    """Résultat de l'analyse NLP"""

    def __init__(self):
        self.intent: IntentType = IntentType.AUTRE
        self.complexity: ComplexityLevel = ComplexityLevel.MEDIUM
        self.domain: AcademicDomain = AcademicDomain.AUTRE
        self.entities: List[str] = []
        self.keywords: List[str] = []
        self.requires_tools: List[str] = []  # Outils requis
        self.language: str = "fr"
        self.is_followup: bool = False       # Question de suivi ?
        self.confidence: float = 0.0

    def to_dict(self) -> Dict:
        return {
            "intent": self.intent.value,
            "complexity": self.complexity.value,
            "domain": self.domain.value,
            "entities": self.entities,
            "keywords": self.keywords,
            "requires_tools": self.requires_tools,
            "language": self.language,
            "is_followup": self.is_followup,
        }


class NLPModule:
    """
    Module de Traitement du Langage Naturel
    Analyse légère et rapide sans appel LLM pour les cas simples,
    enrichie par le LLM pour les cas complexes.
    """

    # Patterns de détection d'intention
    INTENT_PATTERNS = {
        IntentType.SALUTATION: [
            r"^(bonjour|bonsoir|salut|hello|hi|hey|coucou|bonne (journée|soirée|nuit))",
            r"^(merci|thank|au revoir|goodbye|bye)",
            r"^(comment (tu vas|vous allez|ça va))",
        ],
        IntentType.CALCUL: [
            r"\d+\s*[\+\-\*\/\^]\s*\d+",
            r"(calculer?|calcule|combien fait|résous?|solve)\s+[\d\+\-\*\/\(\)\s]+",
            r"(intégral|dérivée|limite)\s+de",
        ],
        IntentType.DEMANDE_CODE: [
            r"(écris?|génère|crée|donne-moi|montre)\s+(un|une|du|le|la)?\s*(code|programme|script|fonction|class|algorithme)",
            r"(comment\s+(coder|programmer|implémenter))",
            r"(python|javascript|java|c\+\+|typescript|sql)\s+(code|programme|exemple)",
            r"(bug|erreur|fix|déboguer|corriger)\s+(ce|mon|le)?\s*(code|programme)",
        ],
        IntentType.DEMANDE_EXERCICE: [
            r"(donne-moi|proposer?|génère)\s+(un|des)\s+(exercice|problème|qcm|quiz|question)",
            r"(exercice|problème|qcm|examen|devoir)\s+(sur|de|en)",
            r"(practice|entrainement|révision)",
        ],
        IntentType.DEMANDE_EXPLICATION: [
            r"(explique|expliquer?|qu'est-ce (que|qui)|c'est quoi|keskon|ksa veut dire)",
            r"(comment\s+(fonctionne|marche|ça\s+fonctionne))",
            r"(définition|définir|définit|definition)\s+(de|du|d')",
            r"(pourquoi|pour quelle raison)",
        ],
        IntentType.DEMANDE_RESOLUTION: [
            r"(résous?|résoudre|solve|trouver? la solution|aide-moi\s+(a|à))",
            r"(j'ai\s+un\s+(problème|bug|erreur))",
            r"(comment\s+(résoudre|faire|corriger))",
        ],
        IntentType.NAVIGATION: [
            r"(uvci|université virtuelle|fablab)",
            r"(inscription|cours|programme|calendrier|examen\s+de\s+l'uvci)",
            r"(contacter?|contact|email|adresse)\s+(l'uvci|uvci|université)",
        ],
    }

    # Mots-clés par domaine
    DOMAIN_KEYWORDS = {
        AcademicDomain.INFORMATIQUE: [
            "programmation", "code", "python", "javascript", "java", "c++", "typescript",
            "sql", "base de données", "algorithme", "structure de données", "réseau",
            "système d'exploitation", "compilateur", "api", "web", "backend", "frontend",
            "git", "linux", "docker", "cloud", "serveur", "client"
        ],
        AcademicDomain.IA_ML: [
            "machine learning", "deep learning", "neural network", "intelligence artificielle",
            "ia", "modèle", "entraînement", "prédiction", "classification", "clustering",
            "régression", "cnn", "rnn", "lstm", "transformer", "llm", "nlp", "gpt",
            "random forest", "gradient", "backpropagation", "overfitting", "underfitting"
        ],
        AcademicDomain.BIG_DATA: [
            "big data", "hadoop", "spark", "kafka", "hive", "hdfs", "mapreduce",
            "données massives", "analytics", "data lake", "pipeline", "etl",
            "streaming", "batch", "nosql", "mongodb", "cassandra"
        ],
        AcademicDomain.MATHEMATIQUES: [
            "mathématiques", "algèbre", "analyse", "géométrie", "probabilité", "statistique",
            "matrice", "vecteur", "intégrale", "dérivée", "limite", "suite", "série",
            "équation", "inégalité", "fonction", "trigonométrie", "logarithme"
        ],
        AcademicDomain.PHYSIQUE: [
            "physique", "mécanique", "thermodynamique", "électricité", "magnétisme",
            "optique", "quantum", "relativité", "force", "énergie", "vitesse", "accélération",
            "onde", "fréquence", "amplitude", "champ"
        ],
        AcademicDomain.CHIMIE: [
            "chimie", "molécule", "atome", "réaction", "acide", "base", "ion",
            "liaison", "solution", "concentration", "ph", "oxydation", "réduction"
        ],
        AcademicDomain.BIOLOGIE: [
            "biologie", "cellule", "adn", "arn", "protéine", "enzyme", "génétique",
            "évolution", "écosystème", "photosynthèse", "respiration", "mitose", "méiose"
        ],
        AcademicDomain.LANGUES: [
            "grammaire", "conjugaison", "orthographe", "rédaction", "francais", "anglais",
            "traduction", "vocabulaire", "syntaxe", "texte", "essai", "dissertation"
        ],
        AcademicDomain.ADMINISTRATION: [
            "uvci", "inscription", "scolarité", "cours en ligne", "plateforme", "moodle",
            "devoir", "note", "résultat", "certificat", "diplôme", "fablab"
        ],
    }

    # Indicateurs de complexité
    COMPLEXITY_SIGNALS = {
        ComplexityLevel.SIMPLE: [
            "c'est quoi", "définition", "bonjour", "merci", "quelle est la",
            "qui est", "en quelle année"
        ],
        ComplexityLevel.COMPLEX: [
            "compare", "analyse", "explique en détail", "démontre", "prouve",
            "implémente", "conçois", "architecture", "optimise", "comment fonctionne en profondeur",
            "différence entre", "avantages et inconvénients"
        ],
    }

    def analyze(self, message: str, has_history: bool = False) -> NLPAnalysis:
        """
        Analyser un message et retourner une NLPAnalysis

        Args:
            message: Message utilisateur
            has_history: Si une conversation est déjà en cours

        Returns:
            NLPAnalysis avec tous les champs remplis
        """
        analysis = NLPAnalysis()
        msg_lower = message.lower().strip()

        # 1. Détection de l'intention
        analysis.intent = self._detect_intent(msg_lower)

        # 2. Détection du domaine
        analysis.domain = self._detect_domain(msg_lower)

        # 3. Évaluation de la complexité
        analysis.complexity = self._evaluate_complexity(message, msg_lower, analysis.intent)

        # 4. Extraction des mots-clés
        analysis.keywords = self._extract_keywords(msg_lower, analysis.domain)

        # 5. Détection des outils requis
        analysis.requires_tools = self._detect_required_tools(analysis.intent, msg_lower)

        # 6. Question de suivi ?
        analysis.is_followup = has_history and self._is_followup(msg_lower)

        # 7. Extraction d'entités simples
        analysis.entities = self._extract_entities(message)

        # 8. Confiance
        analysis.confidence = 0.85 if analysis.intent != IntentType.AUTRE else 0.5

        logger.debug(
            f"NLP Analysis: intent={analysis.intent}, "
            f"domain={analysis.domain}, complexity={analysis.complexity}"
        )
        return analysis

    def _detect_intent(self, msg_lower: str) -> IntentType:
        """Détecter l'intention principale"""
        for intent, patterns in self.INTENT_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, msg_lower, re.IGNORECASE):
                    return intent

        # Fallback sur des heuristiques simples
        if "?" in msg_lower or msg_lower.startswith(("comment", "pourquoi", "qui", "quoi", "quand", "où")):
            # Question simple vs complexe selon longueur
            if len(msg_lower.split()) < 10:
                return IntentType.QUESTION_SIMPLE
            return IntentType.QUESTION_COMPLEXE

        return IntentType.AUTRE

    def _detect_domain(self, msg_lower: str) -> AcademicDomain:
        """Détecter le domaine académique"""
        domain_scores: Dict[AcademicDomain, int] = {}

        for domain, keywords in self.DOMAIN_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in msg_lower)
            if score > 0:
                domain_scores[domain] = score

        if not domain_scores:
            return AcademicDomain.AUTRE

        return max(domain_scores.items(), key=lambda x: x[1])[0]

    def _evaluate_complexity(self, message: str, msg_lower: str,
                              intent: IntentType) -> ComplexityLevel:
        """Évaluer la complexité du traitement requis"""
        # Intentions toujours simples
        if intent in [IntentType.SALUTATION, IntentType.CALCUL]:
            return ComplexityLevel.SIMPLE

        # Intentions toujours complexes
        if intent in [IntentType.DEMANDE_CODE, IntentType.DEMANDE_RESOLUTION]:
            return ComplexityLevel.COMPLEX

        # Signaux de complexité dans le texte
        for signal in self.COMPLEXITY_SIGNALS[ComplexityLevel.COMPLEX]:
            if signal in msg_lower:
                return ComplexityLevel.COMPLEX

        for signal in self.COMPLEXITY_SIGNALS[ComplexityLevel.SIMPLE]:
            if signal in msg_lower:
                return ComplexityLevel.SIMPLE

        # Longueur comme indicateur
        word_count = len(message.split())
        if word_count > 30:
            return ComplexityLevel.COMPLEX
        elif word_count < 8:
            return ComplexityLevel.SIMPLE

        return ComplexityLevel.MEDIUM

    def _detect_required_tools(self, intent: IntentType, msg_lower: str) -> List[str]:
        """Détecter quels outils agent sont nécessaires"""
        tools = []

        if intent == IntentType.CALCUL:
            tools.append("calculator")

        if any(w in msg_lower for w in ["date", "aujourd'hui", "heure", "maintenant"]):
            tools.append("datetime")

        if intent in [IntentType.DEMANDE_CODE, IntentType.DEMANDE_RESOLUTION]:
            tools.append("code_formatter")

        if intent == IntentType.NAVIGATION:
            tools.append("uvci_knowledge_base")

        return tools

    def _is_followup(self, msg_lower: str) -> bool:
        """Détecter si c'est une question de suivi"""
        followup_signals = [
            "et", "aussi", "de plus", "en plus", "encore", "donc",
            "alors", "c'est tout ?", "autre chose", "continue", "suite",
            "peux-tu", "peut-on", "dis m'en plus", "développe"
        ]
        return any(msg_lower.startswith(s) or msg_lower == s for s in followup_signals)

    def _extract_entities(self, message: str) -> List[str]:
        """Extraction légère d'entités (mots capitalisés, termes techniques)"""
        entities = []

        # Mots commençant par une majuscule (sauf début de phrase)
        words = message.split()
        for i, word in enumerate(words):
            clean_word = re.sub(r'[^a-zA-ZÀ-ÿ]', '', word)
            if (i > 0 and clean_word and clean_word[0].isupper()
                    and len(clean_word) > 2):
                entities.append(clean_word)

        # Termes entre guillemets ou backticks
        quoted = re.findall(r'["`\'](.*?)["`\']', message)
        entities.extend(quoted)

        return list(set(entities))[:5]

    def _extract_keywords(self, msg_lower: str, domain: AcademicDomain) -> List[str]:
        """Extraire les mots-clés pertinents"""
        keywords = []
        if domain in self.DOMAIN_KEYWORDS:
            keywords = [kw for kw in self.DOMAIN_KEYWORDS[domain]
                        if kw in msg_lower]
        return keywords[:5]

    def build_intent_context(self, analysis: NLPAnalysis,
                              memory_summary: str = "") -> str:
        """
        Construire un contexte NLP à injecter dans le prompt du moteur de raisonnement
        """
        lines = ["=== CONTEXTE NLP AGENT ==="]

        intent_descriptions = {
            IntentType.QUESTION_SIMPLE: "Question factuelle simple",
            IntentType.QUESTION_COMPLEXE: "Question nécessitant un raisonnement approfondi",
            IntentType.DEMANDE_EXPLICATION: "Demande d'explication pédagogique",
            IntentType.DEMANDE_EXERCICE: "Demande de génération d'exercice",
            IntentType.DEMANDE_RESOLUTION: "Demande de résolution de problème",
            IntentType.DEMANDE_CODE: "Demande d'aide en programmation",
            IntentType.CALCUL: "Demande de calcul",
            IntentType.SALUTATION: "Salutation ou politesse",
            IntentType.NAVIGATION: "Navigation/information sur l'UVCI",
            IntentType.FEEDBACK: "Retour utilisateur",
            IntentType.AUTRE: "Demande générale",
        }
        lines.append(f"Intention detectee: {intent_descriptions.get(analysis.intent, 'Autre')}")

        if analysis.domain != AcademicDomain.AUTRE:
            lines.append(f"Domaine: {analysis.domain.value}")

        complexity_map = {
            ComplexityLevel.SIMPLE: "Réponse directe et concise",
            ComplexityLevel.MEDIUM: "Explication structurée",
            ComplexityLevel.COMPLEX: "Raisonnement approfondi étape par étape",
        }
        lines.append(f"Mode: {complexity_map[analysis.complexity]}")

        if analysis.requires_tools:
            lines.append(f"Outils a utiliser: {', '.join(analysis.requires_tools)}")

        if analysis.is_followup:
            lines.append("Note: Question de suivi - maintenir la cohérence avec la réponse précédente")

        if memory_summary:
            lines.append(f"Contexte utilisateur: {memory_summary}")

        lines.append("=========================")
        return "\n".join(lines)


# Instance globale
nlp_module = NLPModule()
