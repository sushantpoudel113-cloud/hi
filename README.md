# Aman - AI Personal Assistant 🤖

A friendly, Python-based personal AI assistant that behaves like a close friend. Aman combines conversational AI, system commands, voice support, and internet capabilities to create an interactive and helpful companion.

## Features

✨ **Personality & Conversation**
- Greets you by name
- Natural, friendly conversation
- Remembers your preferences and history
- Emoji support for warmth

🧠 **Memory System**
- Learns and remembers user name, hobbies, goals
- Persists data in JSON for persistence across sessions
- Stores notes, reminders, and personal preferences

⚡ **Commands**
- Time & Date
- Calculator
- Weather & News
- Reminders & Alarms
- Stopwatch & Timer
- Password Generator
- Jokes, Quotes & Facts
- Dictionary & Translation
- Currency Conversion

🌐 **Internet Capabilities**
- Google Search
- YouTube Search
- Wikipedia Search
- Free Public APIs (Quotes, Weather, Dictionary, etc.)
- Graceful offline handling

🎙️ **Voice Support**
- Voice input recognition
- Text-to-speech output
- Toggle between text and voice modes
- Natural speech synthesis

🚀 **Application Launcher**
- Open Notepad, Calculator, Paint
- Launch VS Code, Chrome
- File Explorer access

📝 **Productivity**
- Create notes
- To-do lists
- Daily planner
- Task management

🎮 **Entertainment**
- Jokes & Riddles
- Fun Facts
- Inspirational Quotes
- Music playback from YouTube

## Project Structure

```
aman-assistant/
├── main.py                 # Entry point
├── config.py              # Configuration & constants
├── core/
│   ├── __init__.py
│   ├── assistant.py       # Main Aman class
│   ├── memory.py          # User data persistence
│   └── conversation.py    # Chat logic & NLP
├── features/
│   ├── __init__.py
│   ├── commands.py        # Commands handler
│   ├── utilities.py       # Time, date, calculator
│   ├── internet.py        # API calls & web search
│   ├── voice.py           # Speech recognition & TTS
│   └── apps.py            # App launcher
├── data/
│   └── user_memory.json   # Persisted user data
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/sushantpoudel113-cloud/hi.git
cd hi
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Then interact with Aman:
- **Text Mode**: Type your messages
- **Voice Mode**: Speak your commands
- **Commands**: Use `help` to see available commands

## Example Interactions

```
You: Hi
Aman: Hey Sushant! 😊 How's your day going?

You: What's the weather today?
Aman: Let me check the weather for you...

You: Tell me a joke
Aman: Why don't scientists trust atoms? Because they make up everything! 😄
```

## Dependencies

- `pyttsx3` - Text-to-speech
- `speech_recognition` - Voice input
- `requests` - HTTP requests for APIs
- `python-dotenv` - Environment variables
- `pyperclip` - Clipboard operations

## API Integrations

- **Open-Meteo** - Weather data
- **quotable.io** - Inspirational quotes
- **Free Dictionary API** - Word definitions
- **CoinGecko** - Cryptocurrency & currency rates
- **DuckDuckGo** - Search results

## Code Quality

- Object-oriented design with classes
- Modular architecture for easy extension
- Type hints for better code clarity
- Comprehensive error handling
- PEP 8 compliant

## Future Enhancements

- Machine learning for better NLP
- Database support for larger memory
- Multi-language support
- Integration with calendars and email
- Advanced reminder system
- Smart home automation

## License

MIT License

## Author

Created with ❤️ by Sushant Poudel
