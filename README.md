# J.A.R.V.I.S - Personal Voice Assistant

A Python-based personal voice assistant that can perform various tasks through voice commands or text input. The assistant uses speech recognition, text-to-speech, and multiple APIs to provide intelligent assistance.

## Features

✨ **Voice & Text Input Support**
- Speech recognition via Google Speech Recognition API
- Text input fallback when microphone is unavailable
- Natural language processing for command understanding

🎤 **Audio Capabilities**
- Text-to-speech with multiple voice options
- Sounddevice integration for microphone input
- PyAudio support with graceful fallbacks

📰 **Information Services**
- Latest news headlines from multiple sources
- Current weather reports with location detection
- Random jokes and advice
- Trending movies information

🌐 **Web Integration**
- Wikipedia searches
- Google searches
- YouTube video playback
- IP address lookup

💬 **Communication**
- Send WhatsApp messages
- Send emails
- Device interaction

🛠️ **System Operations**
- Open applications (Notepad, Calculator, Camera, Discord, CMD)
- Execute system commands

## System Requirements

- **Python 3.8+**
- **Windows OS** (for SAPI5 text-to-speech support)
- **Microphone** (optional - text input fallback available)
- **Internet Connection** (for API calls and web services)

## Installation

### Step 1: Clone or Download the Project
```bash
cd "path/to/J.A.R.V.I.S Persnal Voice Assistant No LLM"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create or edit `.env` file in the project root directory:

```env
USER=YourName
BOTNAME=JARVIS
EMAIL=your_email@gmail.com
PASSWORD=your_app_password
NEWS_API_KEY=your_newsapi_key
OPENWEATHER_APP_ID=your_openweather_key
TMDB_API_KEY=your_tmdb_key
```

#### API Key Setup Instructions:

1. **NEWS_API_KEY** - Get from https://newsapi.org/
   - Sign up for a free account
   - Copy your API key from the dashboard

2. **OPENWEATHER_APP_ID** - Get from https://openweathermap.org/
   - Create an account
   - Go to API keys section
   - Copy the default API key

3. **TMDB_API_KEY** - Get from https://www.themoviedb.org/
   - Create an account
   - Go to settings > API
   - Request an API key
   - Copy the API key

4. **EMAIL & PASSWORD** - For email functionality
   - Use your Gmail address
   - Generate an App Password (not your regular password)
   - Steps: Gmail Settings > Security > App passwords

## Usage

### Running the Assistant

```bash
.\.venv\Scripts\python main.py
```

### Voice Commands

Once the bot greets you, you can say:

**System Operations:**
- "open calculator"
- "open notepad"
- "open camera"
- "open command prompt"
- "open discord"

**Information:**
- "weather" - Get current weather for your location
- "news" - Get latest news headlines
- "joke" - Get a random joke
- "advice" - Get random advice
- "trending movies" - Get trending movies

**Web Search:**
- "search on google" - Search Google
- "wikipedia [topic]" - Search Wikipedia
- "youtube [video]" - Play video on YouTube

**IP Address:**
- "ip address" - Get your public IP address

**Communication:**
- "send email" - Send an email
- "send whatsapp message" - Send WhatsApp message

**Exit:**
- "exit" or "stop" - Exit the program

### Text Input Mode

If your microphone is not working or unavailable, the bot will automatically fall back to text input mode. Simply type your commands instead of speaking them.

## File Structure

```
J.A.R.V.I.S Persnal Voice Assistant No LLM/
│
├── main.py                 # Main application file
├── audio_handler.py        # Audio input handling
├── utils.py                # Utility functions
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (create this)
├── README.md               # This file
│
├── functions/
│   ├── online_ops.py       # API calls (news, weather, jokes, etc.)
│   └── os_ops.py           # System operations (open apps, etc.)
│
└── __pycache__/            # Cached Python files
```

## Troubleshooting

### PyAudio DLL Error
```
ImportError: DLL load failed while importing _portaudio
```
**Solution:** This is handled automatically. The bot will:
1. Try to use PyAudio first
2. Fall back to Sounddevice
3. Fall back to text input if audio fails

### Microphone Not Working
- Check Windows audio settings
- Ensure microphone is not muted
- Run `sounddevice` test: `python -c "import sounddevice as sd; print(sd.query_devices())"`

### API Key Errors
- Verify all API keys in `.env` file are correct
- Check that API services are active and not rate-limited
- Ensure you have an active internet connection

### Text-to-Speech Not Working
- Verify Windows SAPI5 is available
- Check system volume is not muted
- Try different voice: Edit `main.py` to use `voices[0]` instead of `voices[1]`

### News Not Fetching
- Verify NEWS_API_KEY is valid and active
- Check API rate limits haven't been exceeded
- Try a different news source by modifying `functions/online_ops.py`

## Configuration Options

### Adjust Voice Speed
In `main.py`, modify the rate (default is 190):
```python
engine.setProperty('rate', 190)  # Range: 0-300
```

### Adjust Voice Volume
In `main.py`, modify the volume (default is 1.0):
```python
engine.setProperty('volume', 1.0)  # Range: 0.0-1.0
```

### Change Voice Gender
In `main.py`, change voice index:
```python
engine.setProperty('voice', voices[1].id)  # 0=Male, 1=Female
```

## API Rate Limits

Be aware of these API rate limits:

| Service | Free Tier Limit |
|---------|-----------------|
| NewsAPI | 100 requests/day |
| OpenWeatherMap | 1,000 calls/day |
| TMDB | 40 requests/10 seconds |
| Google Speech Recognition | Unlimited (with Google account) |

## Dependencies

- **pyttsx3** - Text-to-speech
- **SpeechRecognition** - Speech-to-text
- **sounddevice** - Audio input device
- **pyaudio** - Audio processing
- **numpy, scipy** - Audio processing
- **requests** - HTTP requests
- **wikipedia** - Wikipedia API
- **pywhatkit** - Google search, YouTube, WhatsApp
- **python-decouple** - Environment variables

See `requirements.txt` for complete list.

## Known Limitations

1. ⚠️ **Windows Only** - Text-to-speech uses SAPI5 (Windows-specific)
2. ⚠️ **Internet Required** - Most features need active internet connection
3. ⚠️ **API Keys** - Some features require valid API keys
4. ⚠️ **Microphone** - Some systems may have audio hardware compatibility issues
5. ⚠️ **English Only** - Currently configured for English language only

## Future Enhancements

- [ ] Multi-language support
- [ ] Cross-platform compatibility (Linux, macOS)
- [ ] GUI interface
- [ ] Local LLM integration
- [ ] More command options
- [ ] Database for command history
- [ ] Custom command creation

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available for personal and educational use.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all environment variables are set correctly
3. Ensure all dependencies are installed: `pip install -r requirements.txt`
4. Check that API keys are valid and active

## Changelog

### Version 1.0 (December 2025)
- Initial release
- Voice and text input support
- Multiple API integrations
- Sounddevice audio fallback
- Comprehensive error handling

---

**Created with ❤️ for intelligent voice assistance**

Enjoy using J.A.R.V.I.S! 🎤🤖
