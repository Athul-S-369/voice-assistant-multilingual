# Menopause Care Voice Assistant

A comprehensive voice assistant designed to provide information and support about menopause. The assistant can communicate naturally in **10 Indian regional languages** plus English, with automatic language detection and human-like speech.

## Features

- 🖥️ **Modern GUI Interface**: Beautiful, user-friendly graphical interface with text and voice input
- 🎤 **Voice Recognition**: Understands spoken queries in multiple languages
- 🌍 **Multi-language Support**: Supports 10 Indian regional languages:
  - Hindi (हिंदी)
  - Bengali (বাংলা)
  - Telugu (తెలుగు)
  - Tamil (தமிழ்)
  - Marathi (मराठी)
  - Gujarati (ગુજરાતી)
  - Kannada (ಕನ್ನಡ)
  - Malayalam (മലയാളം)
  - Punjabi (ਪੰਜਾਬੀ)
  - Urdu (اردو)
  - English

- 🧠 **Advanced Language Detection**: Multi-method language detection using:
  - Unicode character range analysis
  - Keyword matching
  - Statistical language detection
  - Script-based identification
  - Provides highly accurate language identification

- 💬 **Natural Speech**: Human-like text-to-speech responses
- 📚 **Comprehensive Knowledge Base**: Expert information about:
  - What is menopause
  - Symptoms and signs
  - Treatment options
  - Diet and nutrition
  - Exercise recommendations
  - Mental health support
  - Sleep issues
  - Bone health
  - And much more!

## Installation

### Prerequisites

- Python 3.7 or higher
- Microphone connected to your computer
- Internet connection (for speech recognition and TTS)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install PyAudio (if needed)

**For Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**For macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**For Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

## Usage

### Starting the Voice Assistant

**Option 1: Web Interface on Localhost (Recommended)**
```bash
python app.py
```
Then open your browser and navigate to: **http://localhost:5000**

**Option 2: Desktop GUI Interface**
```bash
python gui_interface.py
```

**Option 3: Command Line Interface**
```bash
python voice_assistant.py
```

### Web Interface Features (Localhost)

The web interface provides:
- **Modern UI**: Beautiful, responsive design accessible from any browser
- **Text Input**: Type your questions directly
- **Voice Input**: Click the microphone button to record and speak
- **Chat History**: View all conversations in a scrollable chat window
- **Language Indicator**: See which language is currently detected
- **Real-time Status**: Monitor the assistant's status at the bottom
- **Multi-language Support**: Automatically detects and responds in your language
- **Cross-platform**: Works on Windows, Mac, Linux, and mobile devices

### Desktop GUI Features

The desktop GUI interface provides:
- **Text Input**: Type your questions directly
- **Voice Input**: Click the microphone button to speak
- **Chat History**: View all conversations in a scrollable chat window
- **Language Indicator**: See which language is currently detected
- **Real-time Status**: Monitor the assistant's status
- **Multi-language Support**: Automatically detects and responds in your language

### How to Use

1. **Start the application** - The assistant will greet you
2. **Speak naturally** - Ask questions about menopause in any supported language
3. **Examples of questions you can ask:**
   - "What is menopause?"
   - "What are the symptoms?"
   - "How to treat hot flashes?"
   - "What should I eat during menopause?"
   - "Tell me about exercise"
   - "मेनोपॉज क्या है?" (Hindi)
   - "মেনোপজের লক্ষণ কী?" (Bengali)
   - "మెనోపాజ్ లక్షణాలు ఏమిటి?" (Telugu)

4. **Exit** - Say "exit", "quit", "bye", or "goodbye" to stop

### Voice Commands

- **Start conversation**: Say "hello" or "hi"
- **Ask questions**: Speak naturally about menopause topics
- **Exit**: Say "exit", "quit", "bye", or "goodbye"

## Project Structure

```
voiceassistantmenocare/
├── app.py                      # Flask web application (localhost)
├── templates/
│   └── index.html             # Web interface HTML
├── gui_interface.py            # Desktop GUI application
├── voice_assistant.py          # Command-line application
├── language_handler.py          # Language detection and TTS
├── menopause_knowledge_base.py  # Knowledge base about menopause
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── QUICK_START.md              # Quick setup guide
```

## How It Works

1. **Speech Recognition**: Uses Google Speech Recognition API to convert your voice to text
2. **Language Detection**: Automatically detects which language you're speaking
3. **Query Processing**: Matches your question against the knowledge base
4. **Response Generation**: Provides accurate, helpful information
5. **Text-to-Speech**: Converts the response to natural-sounding speech in your language

## Troubleshooting

### Microphone Issues
- Ensure your microphone is connected and enabled
- Check system microphone permissions
- Try speaking louder or closer to the microphone

### Audio Playback Issues
- Ensure your speakers/headphones are working
- Check system audio settings
- On Windows, you may need to install additional audio codecs

### Internet Connection
- Speech recognition requires internet connection
- Text-to-speech (gTTS) requires internet connection
- If offline, the assistant will use limited offline TTS (English only)

### PyAudio Installation Issues
- On Windows, use `pipwin` instead of `pip` for PyAudio
- On Linux, install `portaudio19-dev` first
- On macOS, install via Homebrew

## Limitations

- Requires internet connection for full functionality
- Speech recognition accuracy may vary with accent and background noise
- Some languages may have limited TTS quality
- Knowledge base is pre-programmed (not AI-generated)

## Future Enhancements

- Integration with AI models for more natural conversations
- Expanded knowledge base
- Offline mode support
- Mobile app version
- Integration with healthcare providers

## Disclaimer

This voice assistant provides general information about menopause and should not replace professional medical advice. Always consult with healthcare providers for personalized medical guidance.

## License

This project is for educational and informational purposes.

## Support

For issues or questions, please check the troubleshooting section or create an issue in the repository.

---

**Note**: This assistant is designed to be a helpful resource for information about menopause. For medical concerns, always consult with qualified healthcare professionals.

