"""
Interface d'Exécution (Agent Tools) - Module 4 de l'Architecture Agent IA Autonome UVCI
Auteur: BAKARY SINON | Fablab UVCI

Responsabilités:
- Fournir des outils concrets à l'agent pour agir
- Calculatrice scientifique
- Horodatage et calendrier académique
- Formateur de code
- Base de connaissances UVCI
- Générateur d'exercices structurés
- Analyseur de complexité algorithmique

Ces outils permettent à l'agent d'aller au-delà du simple texte
et d'AGIR comme décrit dans le rapport de recherche.
"""
import logging
import math
import re
from datetime import datetime
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)


class CalculatorTool:
    """Calculatrice scientifique pour l'agent"""

    def evaluate(self, expression: str) -> Dict[str, Any]:
        """
        Évaluer une expression mathématique de manière sécurisée

        Args:
            expression: Expression mathématique (ex: "2 + 3 * 4", "sqrt(16)")

        Returns:
            Dict avec résultat et étapes
        """
        try:
            # Nettoyer l'expression
            clean_expr = expression.strip()

            # Remplacements sécurisés pour les fonctions mathématiques courantes
            replacements = {
                "sqrt": "math.sqrt",
                "sin": "math.sin",
                "cos": "math.cos",
                "tan": "math.tan",
                "log": "math.log10",
                "ln": "math.log",
                "exp": "math.exp",
                "abs": "abs",
                "pi": "math.pi",
                "e": "math.e",
                "^": "**",
            }

            # Remplacement du ^ (puissance) - caractere special, pas de word boundary
            safe_expr = clean_expr.replace('^', '**')
            # Remplacements avec word boundaries pour les mots-cles
            word_replacements = {k: v for k, v in replacements.items() if k != '^'}
            for old, new in word_replacements.items():
                safe_expr = re.sub(r'\b' + re.escape(old) + r'\b', new, safe_expr)

            # Liste blanche de fonctions/modules autorisés
            allowed_names = {
                "math": math,
                "abs": abs,
                "round": round,
                "int": int,
                "float": float,
            }

            result = eval(safe_expr, {"__builtins__": {}}, allowed_names)

            return {
                "success": True,
                "expression": expression,
                "result": result,
                "formatted": f"{expression} = {result}",
            }

        except ZeroDivisionError:
            return {"success": False, "error": "Division par zéro", "expression": expression}
        except Exception as e:
            return {"success": False, "error": str(e), "expression": expression}


class DateTimeTool:
    """Outil de date et calendrier académique UVCI"""

    # Calendrier académique UVCI 2025-2026 (approximatif)
    ACADEMIC_CALENDAR = {
        "début_S1": "Octobre 2025",
        "fin_S1": "Janvier 2026",
        "examens_S1": "Janvier 2026",
        "début_S2": "Février 2026",
        "fin_S2": "Juin 2026",
        "examens_S2": "Juin 2026",
        "vacances_noël": "24 Décembre 2025 - 5 Janvier 2026",
        "vacances_pâques": "Avril 2026",
        "année_académique": "2025-2026",
    }

    def get_current_datetime(self) -> Dict[str, str]:
        """Retourner la date et heure courante"""
        now = datetime.now()
        return {
            "date": now.strftime("%d/%m/%Y"),
            "heure": now.strftime("%H:%M"),
            "jour": now.strftime("%A"),
            "formatted": now.strftime("le %d/%m/%Y à %H:%M"),
        }

    def get_academic_info(self) -> Dict[str, str]:
        """Retourner les infos du calendrier académique UVCI"""
        now = datetime.now()
        current_month = now.month

        # Déterminer le semestre en cours
        if 10 <= current_month <= 12 or current_month == 1:
            current_semester = "Semestre 1 (S1)"
        elif 2 <= current_month <= 6:
            current_semester = "Semestre 2 (S2)"
        else:
            current_semester = "Période de vacances"

        return {
            "semestre_actuel": current_semester,
            **self.ACADEMIC_CALENDAR,
        }


class CodeFormatterTool:
    """Outil de formatage et analyse de code"""

    LANGUAGE_TEMPLATES = {
        "python": {
            "hello_world": 'print("Hello, World!")',
            "function": "def nom_fonction(parametre):\n    # Votre code ici\n    return resultat",
            "class": "class NomClasse:\n    def __init__(self):\n        pass",
        },
        "javascript": {
            "hello_world": 'console.log("Hello, World!");',
            "function": "function nomFonction(parametre) {\n    // Votre code ici\n    return resultat;\n}",
            "class": "class NomClasse {\n    constructor() {\n    }\n}",
        },
        "java": {
            "hello_world": 'System.out.println("Hello, World!");',
        },
    }

    def format_code_response(self, code: str, language: str = "python") -> str:
        """Formater un bloc de code pour la réponse"""
        lang = language.lower()
        return f"```{lang}\n{code}\n```"

    def detect_language(self, code: str) -> str:
        """Détecter le langage d'un extrait de code"""
        code_lower = code.lower()
        if "def " in code_lower or "import " in code_lower or "print(" in code_lower:
            return "python"
        elif "function" in code_lower or "const " in code_lower or "let " in code_lower:
            return "javascript"
        elif "class " in code_lower and "{" in code_lower:
            return "java"
        elif "SELECT" in code or "FROM" in code:
            return "sql"
        return "text"

    def analyze_complexity(self, description: str) -> str:
        """
        Retourner une analyse de complexité algorithmique basique
        basée sur des mots-clés dans la description
        """
        desc_lower = description.lower()

        if any(w in desc_lower for w in ["trier", "tri", "sort", "parcourir", "chercher"]):
            analyses = {
                "bubble sort": "O(n²) temporelle, O(1) spatiale - algorithme de tri basique",
                "tri rapide": "O(n log n) en moyenne, O(n²) pire cas - tri rapide (quicksort)",
                "recherche binaire": "O(log n) - très efficace pour les tableaux triés",
                "parcours simple": "O(n) - linéaire, proportionnel à la taille des données",
            }
            for algo, complexity in analyses.items():
                if algo in desc_lower:
                    return complexity
            return "O(n) à O(n log n) selon l'algorithme choisi"

        return "Complexité dépendante de l'implémentation"


class UVCIKnowledgeBase:
    """Base de connaissances sur l'UVCI"""

    KNOWLEDGE = {
        "description": (
            "L'Université Virtuelle de Côte d'Ivoire (UVCI) est une institution "
            "d'enseignement supérieur en ligne en Côte d'Ivoire, offrant des formations "
            "diplômantes à distance accessibles via internet."
        ),
        "contact": (
            "Pour contacter l'UVCI, visitez le site officiel uvci.edu.ci ou "
            "envoyez un email à contact@uvci.edu.ci."
        ),
        "formations": (
            "L'UVCI propose des formations en Licence et Master dans plusieurs domaines: "
            "Big Data Analytics, Informatique, Sciences de l'Education, Droit, et plus encore."
        ),
        "fablab": (
            "Le Fablab UVCI est un espace d'innovation et de fabrication numérique "
            "qui explore les technologies de pointe dont l'intelligence artificielle. "
            "Le présent agent IA a été développé par BAKARY SINON au sein du Fablab UVCI."
        ),
        "plateforme": (
            "Les cours sont accessibles sur la plateforme Moodle de l'UVCI. "
            "Les étudiants peuvent accéder aux ressources, soumettre des devoirs "
            "et interagir avec les enseignants en ligne."
        ),
        "inscription": (
            "Pour s'inscrire à l'UVCI, rendez-vous sur le site officiel uvci.edu.ci "
            "et suivez les instructions de la plateforme d'inscription en ligne."
        ),
    }

    def query(self, topic: str) -> Optional[str]:
        """Rechercher une information dans la base de connaissances"""
        topic_lower = topic.lower()

        for key, value in self.KNOWLEDGE.items():
            if key in topic_lower or topic_lower in key:
                return value

        # Recherche par mots-clés
        if any(w in topic_lower for w in ["contacter", "contact", "email", "telephone"]):
            return self.KNOWLEDGE["contact"]
        if any(w in topic_lower for w in ["formation", "cours", "programme", "étude"]):
            return self.KNOWLEDGE["formations"]
        if any(w in topic_lower for w in ["fablab", "innovation", "bakary"]):
            return self.KNOWLEDGE["fablab"]
        if any(w in topic_lower for w in ["moodle", "plateforme", "accès"]):
            return self.KNOWLEDGE["plateforme"]
        if any(w in topic_lower for w in ["s'inscrire", "inscription", "candidature"]):
            return self.KNOWLEDGE["inscription"]

        return self.KNOWLEDGE["description"]


class ExerciseGeneratorTool:
    """Générateur structuré d'exercices académiques"""

    TEMPLATES = {
        "qcm": (
            "**Exercice QCM - {subject}**\n\n"
            "**Question**: {question}\n\n"
            "A) {option_a}\n"
            "B) {option_b}\n"
            "C) {option_c}\n"
            "D) {option_d}\n\n"
            "*(Réponse correcte: {correct_answer})*\n\n"
            "**Explication**: {explanation}"
        ),
        "pratique": (
            "**Exercice Pratique - {subject}**\n\n"
            "**Objectif**: {objective}\n\n"
            "**Énoncé**:\n{statement}\n\n"
            "**Contraintes**:\n{constraints}\n\n"
            "**Indice**: {hint}"
        ),
    }

    def generate_structure(self, domain: str, level: str = "intermédiaire") -> Dict[str, str]:
        """Générer la structure d'un exercice (remplie par le LLM)"""
        return {
            "type": "structure_exercice",
            "domain": domain,
            "level": level,
            "instructions": (
                f"Génère un exercice de niveau {level} sur {domain}. "
                "L'exercice doit être clair, précis et accompagné d'une correction détaillée. "
                "Format: titre, énoncé, données, questions numérotées, correction."
            )
        }


class AgentTools:
    """
    Interface d'Exécution - Registre de tous les outils de l'agent
    Permet à l'agent d'agir au-delà du simple texte
    """

    def __init__(self):
        self.calculator = CalculatorTool()
        self.datetime_tool = DateTimeTool()
        self.code_formatter = CodeFormatterTool()
        self.uvci_kb = UVCIKnowledgeBase()
        self.exercise_generator = ExerciseGeneratorTool()
        logger.info("AgentTools initialises - interface d'execution prete")

    def execute(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """
        Exécuter un outil par nom

        Args:
            tool_name: Nom de l'outil
            **kwargs: Arguments de l'outil

        Returns:
            Résultat de l'exécution
        """
        tools_map = {
            "calculator": self._run_calculator,
            "datetime": self._run_datetime,
            "code_formatter": self._run_code_formatter,
            "uvci_knowledge_base": self._run_uvci_kb,
            "exercise_generator": self._run_exercise_generator,
        }

        if tool_name not in tools_map:
            return {"success": False, "error": f"Outil inconnu: {tool_name}"}

        try:
            return tools_map[tool_name](**kwargs)
        except Exception as e:
            logger.error(f"Erreur outil {tool_name}: {e}")
            return {"success": False, "error": str(e)}

    def _run_calculator(self, expression: str = "", **kwargs) -> Dict:
        return self.calculator.evaluate(expression)

    def _run_datetime(self, include_academic: bool = True, **kwargs) -> Dict:
        result = self.datetime_tool.get_current_datetime()
        if include_academic:
            result["academic"] = self.datetime_tool.get_academic_info()
        return {"success": True, **result}

    def _run_code_formatter(self, code: str = "", language: str = "python", **kwargs) -> Dict:
        return {
            "success": True,
            "formatted": self.code_formatter.format_code_response(code, language)
        }

    def _run_uvci_kb(self, topic: str = "", **kwargs) -> Dict:
        info = self.uvci_kb.query(topic)
        if info:
            return {"success": True, "info": info}
        return {"success": False, "error": "Information non trouvée"}

    def _run_exercise_generator(self, domain: str = "", level: str = "intermédiaire",
                                  **kwargs) -> Dict:
        structure = self.exercise_generator.generate_structure(domain, level)
        return {"success": True, **structure}

    def get_tool_results_for_prompt(self, tool_names: List[str],
                                     message: str) -> str:
        """
        Exécuter les outils pertinents et retourner les résultats
        formatés pour injection dans le prompt
        """
        if not tool_names:
            return ""

        results = []

        if "calculator" in tool_names:
            # Extraire l'expression du message
            expr_match = re.search(
                r'[\d\.\s\+\-\*\/\(\)\^]+(?:sqrt|sin|cos|log)?[\d\.\s\+\-\*\/\(\)\^]+',
                message
            )
            if expr_match:
                calc_result = self.execute("calculator", expression=expr_match.group().strip())
                if calc_result.get("success"):
                    results.append(f"[CALCUL]: {calc_result['formatted']}")

        if "datetime" in tool_names:
            dt_result = self.execute("datetime")
            if dt_result.get("success"):
                results.append(f"[DATE/HEURE]: Nous sommes {dt_result.get('formatted', '')}")

        if "uvci_knowledge_base" in tool_names:
            kb_result = self.execute("uvci_knowledge_base", topic=message)
            if kb_result.get("success"):
                results.append(f"[INFO UVCI]: {kb_result.get('info', '')}")

        if results:
            return "\n=== DONNÉES OUTILS ===\n" + "\n".join(results) + "\n=====================\n"

        return ""


# Instance globale
agent_tools = AgentTools()
