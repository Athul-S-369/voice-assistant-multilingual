# 🚀 Quick Start Guide - Menopause Care Voice Assistant

## Step 1: Install Dependencies

Open terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

**Note for Windows users:**
If PyAudio installation fails, use:
```bash
pip install pipwin
pipwin install pyaudio
```

## Step 2: Start the Voice Assistant

### Option 1: Using the launcher (Recommended)
```bash
python run_assistant.py
```

### Option 2: Direct start
```bash
python app.py
```

### Option 3: Desktop GUI (Alternative)
```bash
python gui_interface.py
```

## Step 3: Access the Web Interface

Once started, open your browser and go to:
```
http://localhost:5000
```

## Step 4: Use the Voice Assistant

1. **Click "🎤 Start Voice Assistant"** button
2. **Speak naturally** - The assistant will automatically detect when you speak
3. **Ask questions** about menopause in any supported language
4. **Get answers** in your language automatically

## Supported Languages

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

## Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### Microphone not working
- Check microphone permissions in system settings
- Ensure microphone is connected and enabled
- Try a different browser

### Port 5000 already in use
Change the port in `app.py`:
```python
app.run(host='127.0.0.1', port=5001, debug=False)
```

### Audio recognition issues
- Ensure good internet connection
- Speak clearly and reduce background noise
- Check microphone volume settings

## Testing the Installation

Run the test script to verify everything works:
```bash
python test_imports.py
```

## Features

✅ **Interactive Voice Assistant** - Just speak, no typing needed
✅ **Multi-language Support** - 10 Indian languages + English
✅ **Automatic Language Detection** - Detects your language automatically
✅ **Comprehensive Medical Knowledge** - Expert information about menopause
✅ **Natural Conversations** - Continuous listening and responding
✅ **Web Interface** - Access from any browser

## Need Help?

1. Check `README.md` for detailed documentation
2. Check `QUICK_START.md` for usage tips
3. Run `python test_imports.py` to diagnose issues

## Next Steps

- The assistant works with gTTS by default
- To use SYSPIN VITS models, see `README_SYSPIN.md`
- Customize knowledge base in `menopause_knowledge_base.py`

---

**Ready to start?** Run `python run_assistant.py` and open http://localhost:5000!

