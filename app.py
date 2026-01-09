"""
Flask Web Application for Menopause Care Voice Assistant
Runs on localhost
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import speech_recognition as sr
import base64
import io
import tempfile
import os
import warnings

# Suppress pydub warnings about ffmpeg
warnings.filterwarnings('ignore', category=RuntimeWarning, module='pydub')

# Try to import pydub, but handle gracefully if ffmpeg is missing
try:
    from pydub import AudioSegment
    HAS_PYDUB = True
except ImportError:
    HAS_PYDUB = False
    AudioSegment = None

from language_handler import LanguageHandler
from menopause_knowledge_base import MenopauseKnowledgeBase

# Try to import NLTM-LID handler (optional)
try:
    from nltm_lid_handler import NLTM_LID_Handler
    nltm_lid_available = True
except ImportError:
    nltm_lid_available = False
    NLTM_LID_Handler = None

app = Flask(__name__)
CORS(app)

# Initialize components
language_handler = LanguageHandler()
knowledge_base = MenopauseKnowledgeBase()
current_language = "english"

# Initialize NLTM-LID handler (optional - for audio-based language detection)
nltm_lid_handler = None
if nltm_lid_available and NLTM_LID_Handler:
    try:
        nltm_lid_handler = NLTM_LID_Handler()
        if nltm_lid_handler.is_available():
            print("✓ NLTM-LID model loaded successfully!")
        else:
            print("NLTM-LID models not available, using text-based language detection")
    except Exception as e:
        print(f"Could not initialize NLTM-LID: {e}")
        nltm_lid_handler = None

# Initialize NLTM-LID handler (optional)
nltm_lid_handler = None
if nltm_lid_available and NLTM_LID_Handler:
    try:
        nltm_lid_handler = NLTM_LID_Handler()
        if nltm_lid_handler.is_available():
            print("NLTM-LID model loaded successfully!")
    except Exception as e:
        print(f"Could not initialize NLTM-LID: {e}")
        nltm_lid_handler = None

# Initialize microphone (optional)
microphone_available = False
recognizer = None
microphone = None

try:
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
    microphone_available = True
except:
    microphone_available = False

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/query', methods=['POST'])
def process_query():
    """Process text query"""
    global current_language
    
    try:
        data = request.json
        user_input = data.get('query', '').strip()
        
        if not user_input:
            return jsonify({'error': 'Empty query'}), 400
        
        # Detect language from user input
        detected_lang = language_handler.detect_language_advanced(user_input)
        # Always update current language based on what user typed/spoke
        current_language = detected_lang
        
        # Get response from knowledge base (always in English first)
        response = knowledge_base.get_answer(user_input, current_language)
        
        # Always translate response to the detected language
        translated_response = response
        if current_language != "english":
            translated_response = language_handler.translate_text(response, current_language)
        
        return jsonify({
            'response': translated_response,  # Response in user's language
            'english_response': response if current_language != "english" else None,
            'language': current_language.capitalize(),
            'detected_language': detected_lang,  # Add detected language for confirmation
            'success': True
        })
    
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/api/audio', methods=['POST'])
def process_audio():
    """Process audio file for speech recognition"""
    global current_language
    
    # Note: Microphone is handled by browser, server just processes the audio file
    if not recognizer:
        return jsonify({'error': 'Speech recognition not available', 'success': False}), 400
    
    try:
        # Get audio file from request
        if 'audio' not in request.files:
            print("ERROR: No 'audio' key in request.files")
            return jsonify({'error': 'No audio file provided', 'success': False}), 400
        
        audio_file = request.files['audio']
        
        # Check if file is empty
        audio_file.seek(0, os.SEEK_END)
        file_size = audio_file.tell()
        audio_file.seek(0)
        
        if audio_file.filename == '' or file_size == 0:
            print(f"ERROR: Empty audio file - filename: {audio_file.filename}, size: {file_size}")
            return jsonify({
                'error': 'No audio file received', 
                'success': False,
                'helpful_tips': [
                    'Check microphone permissions',
                    'Ensure microphone is connected',
                    'Try speaking louder',
                    'Make sure you clicked the microphone button'
                ]
            }), 400
        
        print(f"Received audio file: {audio_file.filename}, size: {file_size} bytes")
        
        # Determine file extension from filename or content type
        file_ext = '.webm'  # default
        if audio_file.filename:
            if '.wav' in audio_file.filename.lower():
                file_ext = '.wav'
            elif '.ogg' in audio_file.filename.lower():
                file_ext = '.ogg'
            elif '.mp3' in audio_file.filename.lower():
                file_ext = '.mp3'
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as tmp_file:
            audio_file.save(tmp_file.name)
            input_path = tmp_file.name
        
        print(f"Saved audio to: {input_path}")
        
        # Convert audio to WAV format for speech recognition
        wav_path = input_path
        
        # Try to convert using pydub if available
        if HAS_PYDUB and AudioSegment and not input_path.endswith('.wav'):
            try:
                print("Attempting audio conversion with pydub...")
                # Try to load and convert the audio
                audio_data = AudioSegment.from_file(input_path)
                
                # Convert to WAV format with proper settings
                wav_path = input_path.rsplit('.', 1)[0] + '.wav'
                audio_data = audio_data.set_frame_rate(16000).set_channels(1).set_sample_width(2)
                audio_data.export(wav_path, format="wav")
                print(f"Successfully converted to: {wav_path}")
                
                # Clean up original file
                try:
                    os.unlink(input_path)
                except:
                    pass
                    
            except Exception as e:
                # If pydub conversion fails, we need to handle this differently
                print(f"Audio conversion failed: {e}")
                # Try using raw audio data with speech_recognition
                wav_path = input_path
                # We'll handle this in the recognition step
        
        try:
            # Recognize speech with improved settings
            # Try to open the audio file
            try:
                print(f"Attempting to open audio file: {wav_path}")
                
                # Verify file exists and has content
                if not os.path.exists(wav_path):
                    raise FileNotFoundError(f"Audio file not found: {wav_path}")
                
                file_size = os.path.getsize(wav_path)
                if file_size == 0:
                    raise ValueError("Audio file is empty")
                
                print(f"Audio file size: {file_size} bytes")
                
                # Try to open with speech_recognition
                with sr.AudioFile(wav_path) as source:
                    # Get audio file info
                    print(f"Audio file info - duration: {source.DURATION:.2f}s, sample_rate: {source.SAMPLE_RATE}Hz")
                    
                    # Adjust for ambient noise
                    recognizer.adjust_for_ambient_noise(source, duration=0.3)
                    # Record audio
                    audio = recognizer.record(source)
                print("Audio file loaded successfully")
            except Exception as e:
                # If AudioFile fails, the file might not be in the right format
                error_msg = str(e)
                print(f"ERROR opening audio file: {error_msg}")
                
                # Try to fix WAV format issues using Python's wave module
                if ('PCM WAV' in error_msg or 'corrupted' in error_msg.lower() or 'format' in error_msg.lower()) and wav_path.endswith('.wav'):
                    try:
                        import wave
                        import struct
                        # Read the problematic WAV file
                        with wave.open(wav_path, 'rb') as wav_file:
                            frames = wav_file.readframes(wav_file.getnframes())
                            sample_rate = wav_file.getframerate()
                            channels = wav_file.getnchannels()
                            sample_width = wav_file.getsampwidth()
                            print(f"Original WAV: {wav_file.getnframes()} frames, {sample_rate}Hz, {channels}ch, {sample_width*8}bit")
                            
                            # Create a proper PCM WAV file
                            fixed_wav_path = wav_path.replace('.wav', '_fixed.wav')
                            with wave.open(fixed_wav_path, 'wb') as out_wav:
                                out_wav.setnchannels(1)  # Mono
                                out_wav.setsampwidth(2)  # 16-bit
                                out_wav.setframerate(16000)  # 16kHz
                                
                                # Convert frames if needed
                                if channels == 2:
                                    # Convert stereo to mono
                                    mono_frames = []
                                    for i in range(0, len(frames), sample_width * 2):
                                        if sample_width == 2:
                                            left = struct.unpack('<h', frames[i:i+2])[0]
                                            right = struct.unpack('<h', frames[i+2:i+4])[0]
                                        else:
                                            left = struct.unpack('<i', frames[i:i+sample_width])[0] >> (32 - sample_width * 8)
                                            right = struct.unpack('<i', frames[i+sample_width:i+sample_width*2])[0] >> (32 - sample_width * 8)
                                        mono = (left + right) // 2
                                        mono_frames.append(struct.pack('<h', mono))
                                    frames = b''.join(mono_frames)
                                
                                out_wav.writeframes(frames)
                            
                            # Try again with fixed file
                            with sr.AudioFile(fixed_wav_path) as source:
                                recognizer.adjust_for_ambient_noise(source, duration=0.2)
                                audio = recognizer.record(source)
                            
                            wav_path = fixed_wav_path
                            print("✓ Fixed WAV file and loaded successfully")
                    except Exception as fix_error:
                        print(f"Could not fix WAV file: {fix_error}")
                        return jsonify({
                            'error': 'Audio file format issue. Please try recording again.',
                            'success': False,
                            'helpful_tips': [
                                'Try speaking for 3-5 seconds',
                                'Ensure good microphone quality',
                                'Check browser console (F12) for details',
                                'Try using Chrome or Edge browser'
                            ]
                        }), 400
                elif not wav_path.endswith('.wav'):
                    return jsonify({
                        'error': 'Audio format conversion failed.',
                        'success': False,
                        'helpful_tips': [
                            'Try using Chrome or Edge browser',
                            'Check microphone permissions',
                            'Ensure audio format is supported'
                        ]
                    }), 400
                else:
                    return jsonify({
                        'error': f'Could not process audio file: {error_msg}',
                        'success': False,
                        'helpful_tips': [
                            'Try recording again',
                            'Check if audio file is valid',
                            'Ensure microphone is working',
                            'Speak for at least 3-5 seconds'
                        ]
                    }), 400
            
            # Try multiple recognition attempts with different language settings
            # Google Speech Recognition works better when trying languages individually
            text = None
            
            # List of all supported Indian languages with their Google Speech Recognition codes
            indian_languages = [
                ('hi-IN', 'hindi'),      # Hindi
                ('bn-IN', 'bengali'),    # Bengali
                ('te-IN', 'telugu'),     # Telugu
                ('ta-IN', 'tamil'),      # Tamil
                ('mr-IN', 'marathi'),    # Marathi
                ('gu-IN', 'gujarati'),   # Gujarati
                ('kn-IN', 'kannada'),    # Kannada
                ('ml-IN', 'malayalam'),  # Malayalam
                ('pa-IN', 'punjabi'),    # Punjabi
                ('ur-IN', 'urdu'),       # Urdu
                ('en-US', 'english'),    # English
                ('en-IN', 'english'),    # English (India)
            ]
            
            # Try each language individually for better accuracy
            for lang_code, lang_name in indian_languages:
                try:
                    print(f"Trying speech recognition with {lang_name} ({lang_code})...")
                    text = recognizer.recognize_google(audio, language=lang_code)
                    if text and len(text.strip()) > 0:
                        print(f"✓ Recognized text in {lang_name}: {text[:50]}...")
                        break
                except sr.UnknownValueError:
                    # Could not understand audio in this language, try next
                    continue
                except sr.RequestError as e:
                    # API error, try next language
                    print(f"API error for {lang_name}: {e}")
                    continue
                except Exception as e:
                    # Other error, try next language
                    continue
            
            # If still no text, try without language hint (auto-detect)
            if not text or len(text.strip()) == 0:
                try:
                    print("Trying speech recognition with auto-detect...")
                    text = recognizer.recognize_google(audio)
                    if text and len(text.strip()) > 0:
                        print(f"✓ Recognized text (auto-detect): {text[:50]}...")
                except:
                    pass
            
            if not text or len(text.strip()) == 0:
                return jsonify({'error': 'Could not understand audio. Please speak clearly and try again.', 'success': False}), 400
            
            # Try NLTM-LID first for audio-based language detection (more accurate)
            detected_lang = None
            if nltm_lid_handler and nltm_lid_handler.is_available():
                detected_lang = nltm_lid_handler.detect_language_from_audio(wav_path)
                if detected_lang:
                    print(f"✓ NLTM-LID detected language: {detected_lang}")
            
            # Fall back to text-based detection if NLTM-LID not available or failed
            if not detected_lang:
                detected_lang = language_handler.detect_language_advanced(text)
                print(f"Text-based detection: {detected_lang}")
            
            # Always update current language based on what user spoke
            current_language = detected_lang
            
            # Get response from knowledge base (always in English first)
            response = knowledge_base.get_answer(text, current_language)
            
            # Always translate response to the detected language
            translated_response = response
            if current_language != "english":
                translated_response = language_handler.translate_text(response, current_language)
            
            return jsonify({
                'text': text,
                'response': translated_response,  # Response in user's language
                'english_response': response if current_language != "english" else None,
                'language': current_language.capitalize(),  # For display
                'language_code': current_language.lower(),  # For TTS (lowercase)
                'detected_language': detected_lang,  # Add detected language for confirmation
                'success': True
            })
        
        finally:
            # Clean up temporary files
            try:
                if 'wav_path' in locals():
                    os.unlink(wav_path)
            except:
                pass
            try:
                if 'input_path' in locals() and os.path.exists(input_path):
                    os.unlink(input_path)
            except:
                pass
    
    except sr.UnknownValueError:
        return jsonify({
            'error': 'Could not understand the audio. Please try speaking more clearly, reduce background noise, or speak closer to the microphone.', 
            'success': False,
            'helpful_tips': [
                'Speak clearly and at a normal pace',
                'Reduce background noise',
                'Speak closer to the microphone',
                'Ensure good internet connection',
                'Try speaking in a quieter environment'
            ]
        }), 400
    except FileNotFoundError as e:
        return jsonify({
            'error': 'Audio file not found. Please try recording again.',
            'success': False
        }), 400
    except ValueError as e:
        # This often happens with audio format issues
        error_msg = str(e).lower()
        if 'could not find' in error_msg or 'unable to' in error_msg:
            return jsonify({
                'error': 'Audio format not supported. Please try using Chrome or Edge browser.',
                'success': False,
                'helpful_tips': [
                    'Use Chrome or Edge browser for best compatibility',
                    'Check microphone permissions',
                    'Try recording again'
                ]
            }), 400
        else:
            return jsonify({
                'error': f'Audio processing error: {str(e)}',
                'success': False
            }), 400
    except sr.RequestError as e:
        return jsonify({
            'error': f'Speech recognition service error. Please check your internet connection and try again.', 
            'success': False,
            'details': str(e)
        }), 500
    except Exception as e:
        return jsonify({
            'error': f'An error occurred processing audio: {str(e)}', 
            'success': False,
            'helpful_tips': [
                'Try recording again',
                'Check microphone permissions',
                'Ensure audio format is supported'
            ]
        }), 500

@app.route('/api/tts', methods=['POST'])
def text_to_speech():
    """Generate text-to-speech audio using SYSPIN VITS or gTTS"""
    try:
        data = request.json
        text = data.get('text', '')
        language = data.get('language', 'english')
        
        if not text:
            return jsonify({'error': 'No text provided', 'success': False}), 400
        
        # Try SYSPIN VITS first for Indian languages
        audio_path = None
        use_syspin = language.lower() in ['hindi', 'bengali', 'telugu', 'tamil', 'marathi', 
                                         'gujarati', 'kannada', 'malayalam', 'punjabi', 'urdu']
        
        if use_syspin and language_handler.syspin_tts and language_handler.syspin_tts.is_available():
            try:
                audio_data = language_handler.syspin_tts.synthesize(text, language.lower(), speaker="female")
                if audio_data is not None:
                    # Save SYSPIN audio
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                        audio_path = tmp_file.name
                    
                    try:
                        import numpy as np
                        import soundfile as sf
                        audio_data = audio_data.astype(np.float32)
                        if audio_data.max() > 1.0:
                            audio_data = audio_data / np.max(np.abs(audio_data))
                        sf.write(audio_path, audio_data, 22050)
                    except ImportError:
                        # Fallback if soundfile not available
                        raise Exception("SYSPIN audio processing requires soundfile library")
            except Exception as e:
                print(f"SYSPIN synthesis failed: {e}, using gTTS fallback")
                audio_path = None
        
        # Fallback to gTTS
        if audio_path is None:
            lang_code = language_handler.language_codes_tts.get(language.lower(), 'en')
            print(f"TTS: Using gTTS for language '{language}' (code: {lang_code})")
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                audio_path = tmp_file.name
            
            try:
                from gtts import gTTS
                tts = gTTS(text=text, lang=lang_code, slow=False)
                tts.save(audio_path)
                print(f"TTS: gTTS audio saved to {audio_path}, size: {os.path.getsize(audio_path)} bytes")
            except Exception as e:
                print(f"TTS: gTTS error: {e}")
                raise
        
        # Read file and encode to base64
        with open(audio_path, 'rb') as f:
            audio_data = f.read()
        
        audio_base64 = base64.b64encode(audio_data).decode('utf-8')
        
        # Determine MIME type
        mime_type = 'audio/wav' if audio_path.endswith('.wav') else 'audio/mpeg'
        
        return jsonify({
            'audio': audio_base64,
            'mime_type': mime_type,
            'tts_engine': 'syspin' if use_syspin and audio_path.endswith('.wav') else 'gtts',
            'success': True
        })
    
    except Exception as e:
        print(f"TTS Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'success': False}), 500
    finally:
        # Clean up
        if 'audio_path' in locals() and audio_path:
            try:
                os.unlink(audio_path)
            except:
                pass

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get application status"""
    return jsonify({
        'microphone_available': microphone_available,
        'current_language': current_language.capitalize(),
        'success': True
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("MENOPAUSE CARE VOICE ASSISTANT - WEB INTERFACE")
    print("="*60)
    print("\nStarting server on http://localhost:5000")
    print("Open your browser and navigate to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        app.run(host='127.0.0.1', port=5000, debug=False)
    except OSError as e:
        if "Address already in use" in str(e) or "address is already in use" in str(e).lower():
            print(f"\n❌ Error: Port 5000 is already in use.")
            print("\nSolutions:")
            print("1. Close any other applications using port 5000")
            print("2. Or use: python run_assistant.py (which handles this automatically)")
            print("3. Or change the port in app.py line 319")
        else:
            print(f"\n❌ Error starting server: {e}")
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check if Python version is 3.7 or higher")
        print("3. Run: python test_imports.py to check for missing modules")

