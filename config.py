"""Configuration and constants for Aman AI Assistant."""

import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
MEMORY_FILE = DATA_DIR / "user_memory.json"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

# Assistant personality
ASSISTANT_NAME = "Aman"
VERSION = "1.0.0"

# Voice settings
VOICE_RATE = 150  # Words per minute
VOICE_VOLUME = 0.9  # 0.0 to 1.0

# API Endpoints
WEATHER_API = "https://api.open-meteo.com/v1/forecast"
QUOTES_API = "https://api.quotable.io/random"
DICTIONARY_API = "https://api.dictionaryapi.dev/api/v2/entries/en"
CURRENCY_API = "https://api.coingecko.com/api/v3"
DUCKDUCKGO_API = "https://api.duckduckgo.com/"

# Greetings
GREETINGS = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "good night"]

# Responses
GREETING_RESPONSES = [
    "Hey {name}! 😊 How's your day going?",
    "Hello {name}! 👋 What's up?",
    "Hi {name}! 😄 How can I help you today?",
    "Hey there, {name}! What's on your mind?",
]

# Error messages
ERROR_MESSAGES = {
    "network_error": "Sorry, I couldn't connect to the internet. Let me help with what I can do locally! 🌐",
    "invalid_input": "I didn't quite understand that. Can you rephrase? 🤔",
    "file_error": "Oops! I had trouble with that file operation. 📁",
    "command_not_found": "I don't know that command yet. Try 'help' to see what I can do! 💡",
}

# Applications to open
APPLICATIONS = {
    "notepad": "notepad.exe" if os.name == "nt" else "gedit",
    "calculator": "calc.exe" if os.name == "nt" else "gnome-calculator",
    "paint": "mspaint.exe" if os.name == "nt" else "kolourpaint",
    "vscode": "code",
    "chrome": "chrome" if os.name != "nt" else "chrome.exe",
    "firefox": "firefox",
}
