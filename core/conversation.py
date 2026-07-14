"""Conversation logic for Aman AI Assistant."""

import random
from typing import Tuple
from config import GREETINGS, GREETING_RESPONSES


class ConversationEngine:
    """Handles conversation logic and natural language understanding."""

    def __init__(self, user_name: str = "Friend") -> None:
        """Initialize conversation engine.
        
        Args:
            user_name: User's name for personalized responses
        """
        self.user_name = user_name

    def is_greeting(self, message: str) -> bool:
        """Check if message is a greeting.
        
        Args:
            message: User message
            
        Returns:
            True if message is a greeting
        """
        return message.lower().strip() in GREETINGS

    def generate_greeting_response(self) -> str:
        """Generate a greeting response.
        
        Returns:
            Greeting response personalized with user name
        """
        response = random.choice(GREETING_RESPONSES)
        return response.format(name=self.user_name)

    def is_asking_about_self(self, message: str) -> bool:
        """Check if user is asking about Aman.
        
        Args:
            message: User message
            
        Returns:
            True if asking about Aman
        """
        keywords = ["who are you", "what are you", "tell me about you", "your name"]
        return any(keyword in message.lower() for keyword in keywords)

    def get_self_introduction(self) -> str:
        """Get Aman's self introduction.
        
        Returns:
            Self introduction message
        """
        return (
            f"Hey! 👋 I'm {self.user_name}'s personal AI assistant, Aman! 🤖 "
            "I'm here to help you with tasks, answer questions, play music, "
            "set reminders, and just have a friendly chat. I remember things about you, "
            "so we get closer over time! Type 'help' to see what I can do. 😊"
        )

    def is_asking_how_are_you(self, message: str) -> bool:
        """Check if user is asking how you are.
        
        Args:
            message: User message
            
        Returns:
            True if asking how you are
        """
        keywords = ["how are you", "how you doing", "how's it going", "you okay"]
        return any(keyword in message.lower() for keyword in keywords)

    def get_how_are_you_response(self) -> str:
        """Get response to 'how are you' question.
        
        Returns:
            Response message
        """
        responses = [
            f"I'm doing great! Thanks for asking, {self.user_name}. What are you working on today? 😊",
            f"Feeling awesome, {self.user_name}! Ready to help you with anything. 💪",
            f"All good here! I'm energized and ready to assist. What can I do for you? ⚡",
        ]
        return random.choice(responses)

    def extract_command(self, message: str) -> Tuple[str, str]:
        """Extract command and arguments from message.
        
        Args:
            message: User message
            
        Returns:
            Tuple of (command, arguments)
        """
        parts = message.lower().strip().split(maxsplit=1)
        command = parts[0]
        arguments = parts[1] if len(parts) > 1 else ""
        return command, arguments
