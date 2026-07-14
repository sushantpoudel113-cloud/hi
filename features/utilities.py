"""Utility commands for Aman AI Assistant."""

import subprocess
import os
from datetime import datetime
from typing import Union
import random
import string


class Utilities:
    """Utility commands like time, date, calculator."""

    @staticmethod
    def get_time() -> str:
        """Get current time.
        
        Returns:
            Current time in HH:MM:SS format
        """
        return datetime.now().strftime("%H:%M:%S")

    @staticmethod
    def get_date() -> str:
        """Get current date.
        
        Returns:
            Current date in full format
        """
        return datetime.now().strftime("%A, %B %d, %Y")

    @staticmethod
    def calculate(expression: str) -> Union[str, float]:
        """Evaluate a mathematical expression.
        
        Args:
            expression: Mathematical expression
            
        Returns:
            Result or error message
        """
        try:
            # Safe evaluation - only basic math
            result = eval(expression, {"__builtins__": {}}, {})
            return result
        except Exception as e:
            return f"Error calculating: {str(e)}"

    @staticmethod
    def generate_password(length: int = 12) -> str:
        """Generate a random password.
        
        Args:
            length: Password length
            
        Returns:
            Random password
        """
        characters = string.ascii_letters + string.digits + string.punctuation
        return "".join(random.choice(characters) for _ in range(length))

    @staticmethod
    def generate_random_number(start: int = 1, end: int = 100) -> int:
        """Generate a random number.
        
        Args:
            start: Start range
            end: End range
            
        Returns:
            Random number in range
        """
        return random.randint(start, end)

    @staticmethod
    def tell_joke() -> str:
        """Tell a joke.
        
        Returns:
            A random joke
        """
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything! 😄",
            "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why did the coffee file a police report? It got mugged! ☕",
            "What's the best thing about Switzerland? I don't know, but their flag is a big plus! 🇨🇭",
        ]
        return random.choice(jokes)

    @staticmethod
    def get_quote() -> str:
        """Get an inspirational quote.
        
        Returns:
            An inspirational quote
        """
        quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Believe you can and you're halfway there. - Theodore Roosevelt",
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "It is during our darkest moments that we must focus to see the light. - Aristotle",
            "The only impossible journey is the one you never begin. - Tony Robbins",
        ]
        return random.choice(quotes)

    @staticmethod
    def open_application(app_name: str) -> str:
        """Open an application.
        
        Args:
            app_name: Name of application to open
            
        Returns:
            Success or error message
        """
        from config import APPLICATIONS

        if app_name.lower() not in APPLICATIONS:
            return f"I don't know how to open {app_name}. 😕"

        try:
            if os.name == "nt":  # Windows
                subprocess.Popen(APPLICATIONS[app_name.lower()])
            else:  # Linux/Mac
                subprocess.Popen([APPLICATIONS[app_name.lower()]])
            return f"Opening {app_name}! 🚀"
        except Exception as e:
            return f"Error opening {app_name}: {str(e)}"
