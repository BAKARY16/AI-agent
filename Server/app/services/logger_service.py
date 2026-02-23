"""
Interaction logging service
Stores conversations and feedback for analytics and training
"""
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any
from app.core.config import settings
import threading

logger = logging.getLogger(__name__)


class InteractionLogger:
    """Thread-safe interaction logging service"""

    def __init__(self):
        """Initialize logger"""
        self.interactions_dir = Path(settings.INTERACTIONS_DIR)
        self.interactions_dir.mkdir(parents=True, exist_ok=True)

        self.stats_file = self.interactions_dir / "stats.json"
        self.lock = threading.Lock()

        # Initialize stats file if not exists
        if not self.stats_file.exists():
            self._init_stats()

    def _init_stats(self):
        """Initialize statistics file"""
        initial_stats = {
            "total_conversations": 0,
            "total_messages": 0,
            "positive_feedback": 0,
            "negative_feedback": 0,
            "models_usage": {},
            "last_updated": datetime.utcnow().isoformat()
        }
        self._save_stats(initial_stats)

    def _load_stats(self) -> Dict[str, Any]:
        """Load statistics from file"""
        try:
            with open(self.stats_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading stats: {e}")
            return {
                "total_conversations": 0,
                "total_messages": 0,
                "positive_feedback": 0,
                "negative_feedback": 0,
                "models_usage": {},
                "last_updated": datetime.utcnow().isoformat()
            }

    def _save_stats(self, stats: Dict[str, Any]):
        """Save statistics to file"""
        try:
            stats["last_updated"] = datetime.utcnow().isoformat()
            with open(self.stats_file, 'w', encoding='utf-8') as f:
                json.dump(stats, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Error saving stats: {e}")

    def log_interaction(
        self,
        conversation_id: str,
        message_id: str,
        user_message: str,
        ai_response: str,
        model_used: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Log a chat interaction

        Args:
            conversation_id: Unique conversation identifier
            message_id: Unique message identifier
            user_message: User's message
            ai_response: AI's response
            model_used: Model that generated the response
            metadata: Additional metadata

        Returns:
            True if logged successfully
        """
        with self.lock:
            try:
                # Create daily interaction file
                today = datetime.utcnow().strftime("%Y-%m-%d")
                interaction_file = self.interactions_dir / f"interactions_{today}.jsonl"

                # Prepare interaction data
                interaction_data = {
                    "conversation_id": conversation_id,
                    "message_id": message_id,
                    "user_message": user_message,
                    "ai_response": ai_response,
                    "model_used": model_used,
                    "timestamp": datetime.utcnow().isoformat(),
                    "metadata": metadata or {}
                }

                # Append to JSONL file
                with open(interaction_file, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(interaction_data, ensure_ascii=False) + '\n')

                # Update stats
                stats = self._load_stats()
                stats["total_messages"] += 1

                # Track model usage
                if model_used not in stats["models_usage"]:
                    stats["models_usage"][model_used] = 0
                stats["models_usage"][model_used] += 1

                self._save_stats(stats)

                logger.info(f"Interaction logged: {message_id}")
                return True

            except Exception as e:
                logger.error(f"Error logging interaction: {e}")
                return False

    def log_feedback(
        self,
        conversation_id: str,
        message_id: str,
        feedback_type: str,
        comment: Optional[str] = None
    ) -> bool:
        """
        Log user feedback

        Args:
            conversation_id: Conversation ID
            message_id: Message ID being rated
            feedback_type: "positive" or "negative"
            comment: Optional comment

        Returns:
            True if logged successfully
        """
        with self.lock:
            try:
                # Create feedback file
                feedback_file = self.interactions_dir / "feedback.jsonl"

                # Prepare feedback data
                feedback_data = {
                    "conversation_id": conversation_id,
                    "message_id": message_id,
                    "feedback_type": feedback_type,
                    "comment": comment,
                    "timestamp": datetime.utcnow().isoformat()
                }

                # Append to JSONL file
                with open(feedback_file, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(feedback_data, ensure_ascii=False) + '\n')

                # Update stats
                stats = self._load_stats()
                if feedback_type == "positive":
                    stats["positive_feedback"] += 1
                else:
                    stats["negative_feedback"] += 1

                self._save_stats(stats)

                # If positive feedback, add to training dataset
                if feedback_type == "positive":
                    self._add_to_training_dataset(conversation_id, message_id)

                logger.info(f"Feedback logged: {message_id} - {feedback_type}")
                return True

            except Exception as e:
                logger.error(f"Error logging feedback: {e}")
                return False

    def _add_to_training_dataset(self, conversation_id: str, message_id: str):
        """Add positively-rated interaction to training dataset"""
        try:
            # Find the interaction
            interaction = self._find_interaction(conversation_id, message_id)
            if not interaction:
                logger.warning(f"Interaction not found: {message_id}")
                return

            # Add to training dataset
            training_file = self.interactions_dir / "training_dataset.jsonl"

            training_data = {
                "instruction": interaction["user_message"],
                "response": interaction["ai_response"],
                "model_used": interaction["model_used"],
                "timestamp": interaction["timestamp"]
            }

            with open(training_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(training_data, ensure_ascii=False) + '\n')

            logger.info(f"Added to training dataset: {message_id}")

        except Exception as e:
            logger.error(f"Error adding to training dataset: {e}")

    def _find_interaction(self, conversation_id: str, message_id: str) -> Optional[Dict[str, Any]]:
        """Find an interaction by ID"""
        try:
            # Search through all interaction files
            for interaction_file in self.interactions_dir.glob("interactions_*.jsonl"):
                with open(interaction_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        data = json.loads(line)
                        if data["message_id"] == message_id and data["conversation_id"] == conversation_id:
                            return data
            return None

        except Exception as e:
            logger.error(f"Error finding interaction: {e}")
            return None

    def get_stats(self) -> Dict[str, Any]:
        """Get current statistics"""
        stats = self._load_stats()

        # Calculate satisfaction rate
        total_feedback = stats["positive_feedback"] + stats["negative_feedback"]
        if total_feedback > 0:
            satisfaction_rate = stats["positive_feedback"] / total_feedback
        else:
            satisfaction_rate = 0.0

        return {
            "total_conversations": stats.get("total_conversations", 0),
            "total_messages": stats["total_messages"],
            "positive_feedback": stats["positive_feedback"],
            "negative_feedback": stats["negative_feedback"],
            "satisfaction_rate": round(satisfaction_rate, 2),
            "models_usage": stats["models_usage"]
        }

    def increment_conversations(self):
        """Increment conversation counter"""
        with self.lock:
            stats = self._load_stats()
            stats["total_conversations"] += 1
            self._save_stats(stats)


# Global logger instance
interaction_logger = InteractionLogger()
