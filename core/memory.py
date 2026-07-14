"""Memory management for Aman AI Assistant."""

import json
from pathlib import Path
from typing import Any, Dict, Optional
from datetime import datetime


class Memory:
    """Manages user data and preferences persistently."""

    def __init__(self, memory_file: Path) -> None:
        """Initialize memory with file path.
        
        Args:
            memory_file: Path to JSON memory file
        """
        self.memory_file = memory_file
        self.data = self._load_memory()

    def _load_memory(self) -> Dict[str, Any]:
        """Load memory from JSON file.
        
        Returns:
            Dictionary containing user data, or empty dict if file doesn't exist
        """
        if self.memory_file.exists():
            try:
                with open(self.memory_file, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return self._get_default_memory()
        return self._get_default_memory()

    @staticmethod
    def _get_default_memory() -> Dict[str, Any]:
        """Get default memory structure.
        
        Returns:
            Default memory dictionary
        """
        return {
            "user_name": "Friend",
            "hobbies": [],
            "favorite_games": [],
            "favorite_food": [],
            "birthday": None,
            "goals": [],
            "notes": [],
            "reminders": [],
            "conversation_history": [],
            "created_at": datetime.now().isoformat(),
        }

    def save(self) -> None:
        """Save memory to JSON file."""
        self.memory_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.memory_file, "w") as f:
            json.dump(self.data, f, indent=2)

    def get(self, key: str, default: Any = None) -> Any:
        """Get value from memory.
        
        Args:
            key: Key to retrieve
            default: Default value if key doesn't exist
            
        Returns:
            Value from memory or default
        """
        return self.data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set value in memory.
        
        Args:
            key: Key to set
            value: Value to store
        """
        self.data[key] = value
        self.save()

    def add_to_list(self, key: str, item: Any) -> None:
        """Add item to a list in memory.
        
        Args:
            key: Key of the list
            item: Item to add
        """
        if key not in self.data:
            self.data[key] = []
        if isinstance(self.data[key], list):
            self.data[key].append(item)
            self.save()

    def add_to_history(self, user_message: str, assistant_response: str) -> None:
        """Add conversation to history.
        
        Args:
            user_message: User's message
            assistant_response: Assistant's response
        """
        history_entry = {
            "timestamp": datetime.now().isoformat(),
            "user": user_message,
            "assistant": assistant_response,
        }
        self.add_to_list("conversation_history", history_entry)

    def get_recent_history(self, limit: int = 5) -> list:
        """Get recent conversation history.
        
        Args:
            limit: Number of recent messages to return
            
        Returns:
            List of recent conversation entries
        """
        history = self.get("conversation_history", [])
        return history[-limit:]
