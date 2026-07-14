"""Internet-based features for Aman AI Assistant."""

import requests
from typing import Dict, Optional, Any
from config import (
    WEATHER_API,
    QUOTES_API,
    DICTIONARY_API,
    CURRENCY_API,
    DUCKDUCKGO_API,
)


class InternetFeatures:
    """Handles internet-based commands and API calls."""

    @staticmethod
    def _make_request(url: str, params: Optional[Dict] = None, timeout: int = 5) -> Optional[Dict]:
        """Make HTTP request with error handling.
        
        Args:
            url: API endpoint
            params: Query parameters
            timeout: Request timeout in seconds
            
        Returns:
            JSON response or None if error
        """
        try:
            response = requests.get(url, params=params, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None

    @classmethod
    def get_weather(cls, latitude: float = 40.7128, longitude: float = -74.0060) -> str:
        """Get weather information.
        
        Args:
            latitude: Location latitude (default: New York)
            longitude: Location longitude
            
        Returns:
            Weather information or error message
        """
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,weather_code,wind_speed_10m",
        }
        data = cls._make_request(WEATHER_API, params)

        if data and "current" in data:
            current = data["current"]
            temp = current.get("temperature_2m", "N/A")
            wind = current.get("wind_speed_10m", "N/A")
            return f"🌤️ Current weather: {temp}°C, Wind speed: {wind} km/h"
        return "Sorry, I couldn't fetch the weather right now. 🌐"

    @classmethod
    def get_quote(cls) -> str:
        """Get a random inspirational quote.
        
        Returns:
            Quote or error message
        """
        data = cls._make_request(QUOTES_API)

        if data and "content" in data:
            quote = data["content"]
            author = data.get("author", "Unknown").replace(", type.fit", "")
            return f'📝 "{quote}" - {author}'
        return "Couldn't fetch a quote right now. 🌐"

    @classmethod
    def get_word_definition(cls, word: str) -> str:
        """Get word definition from dictionary.
        
        Args:
            word: Word to look up
            
        Returns:
            Definition or error message
        """
        url = f"{DICTIONARY_API}/{word}"
        data = cls._make_request(url)

        if data and len(data) > 0:
            entry = data[0]
            meanings = entry.get("meanings", [])
            if meanings:
                definitions = meanings[0].get("definitions", [])
                if definitions:
                    definition = definitions[0].get("definition", "No definition found")
                    return f"📖 {word}: {definition}"
        return f"Sorry, I couldn't find a definition for '{word}'. 🤔"

    @classmethod
    def search_google(cls, query: str) -> str:
        """Search Google (using DuckDuckGo as fallback).
        
        Args:
            query: Search query
            
        Returns:
            Search results summary
        """
        params = {"q": query, "format": "json", "no_redirect": 1}
        data = cls._make_request(DUCKDUCKGO_API, params)

        if data:
            abstract = data.get("AbstractText", "")
            if abstract:
                return f"🔍 {abstract}"
            return f"🔍 Searching for '{query}'... Visit https://duckduckgo.com/?q={query}"
        return "Couldn't search right now. 🌐"

    @classmethod
    def convert_currency(cls, amount: float, from_currency: str, to_currency: str) -> str:
        """Convert currency.
        
        Args:
            amount: Amount to convert
            from_currency: Source currency code
            to_currency: Target currency code
            
        Returns:
            Conversion result or error message
        """
        url = f"{CURRENCY_API}/simple/price"
        params = {
            "ids": from_currency.lower(),
            "vs_currencies": to_currency.lower(),
        }
        data = cls._make_request(url, params)

        if data:
            rate = data.get(from_currency.lower(), {}).get(to_currency.lower())
            if rate:
                result = amount * rate
                return f"💱 {amount} {from_currency} = {result:.2f} {to_currency}"
        return f"Couldn't convert {from_currency} to {to_currency}. 🌐"
