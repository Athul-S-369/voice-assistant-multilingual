"""
Language Detection and Text-to-Speech Handler
Supports 10 Indian regional languages
"""

import speech_recognition as sr
from gtts import gTTS
import os
import tempfile
from playsound import playsound
from langdetect import detect, DetectorFactory
import pyttsx3
from googletrans import Translator

# Optional imports for SYSPIN VITS
try:
    import numpy as np
    import soundfile as sf
    has_audio_libs = True
except ImportError:
    has_audio_libs = False
    np = None
    sf = None

# Try to import SYSPIN VITS
try:
    from syspin_tts import SYSPINTTS
    syspin_available = True
except ImportError:
    syspin_available = False
    SYSPINTTS = None

# Set seed for consistent language detection
DetectorFactory.seed = 0

class LanguageHandler:
    def __init__(self):
        self.supported_languages = {
            "hi": "hindi",
            "bn": "bengali", 
            "te": "telugu",
            "ta": "tamil",
            "mr": "marathi",
            "gu": "gujarati",
            "kn": "kannada",
            "ml": "malayalam",
            "pa": "punjabi",
            "ur": "urdu",
            "en": "english"
        }
        
        self.language_codes_tts = {
            "hindi": "hi",
            "bengali": "bn",
            "telugu": "te",
            "tamil": "ta",
            "marathi": "mr",
            "gujarati": "gu",
            "kannada": "kn",
            "malayalam": "ml",
            "punjabi": "pa",
            "urdu": "ur",
            "english": "en"
        }
        
        # Initialize pyttsx3 as fallback
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)  # Speed of speech
            self.engine.setProperty('volume', 0.9)  # Volume level
        except:
            self.engine = None
        
        # Initialize translator
        try:
            self.translator = Translator()
        except:
            self.translator = None
        
        # Initialize SYSPIN VITS TTS
        self.syspin_tts = None
        if syspin_available and SYSPINTTS:
            try:
                # Suppress warnings during initialization
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    self.syspin_tts = SYSPINTTS()
                    if self.syspin_tts.is_available():
                        print("SYSPIN VITS models loaded successfully!")
                    else:
                        # Don't print error if it's just version compatibility
                        pass
            except Exception as e:
                # Only print if it's not a known compatibility issue
                error_msg = str(e)
                if 'register_fake' not in error_msg and 'torch.library' not in error_msg:
                    print(f"Could not initialize SYSPIN VITS: {e}")
                self.syspin_tts = None
    
    def detect_language(self, text):
        """Detect the language of the input text (basic method)"""
        return self.detect_language_advanced(text)
    
    def detect_language_advanced(self, text):
        """Advanced language detection using multiple methods"""
        if not text or len(text.strip()) < 2:
            return "english"
        
        text = text.strip()
        scores = {}
        
        # Method 1: Character range detection (more precise) - highest priority
        char_detection = self._detect_by_unicode_ranges(text)
        if char_detection:
            scores[char_detection] = scores.get(char_detection, 0) + 5
        
        # Method 2: Character-based detection for Indian scripts
        script_detection = self._detect_by_script(text)
        if script_detection:
            scores[script_detection] = scores.get(script_detection, 0) + 4
        
        # Method 3: Keyword-based detection
        keyword_detection = self._detect_by_keywords(text)
        if keyword_detection:
            scores[keyword_detection] = scores.get(keyword_detection, 0) + 3
        
        # Method 4: langdetect library (lower priority, can be inaccurate for Indian languages)
        try:
            detected = detect(text)
            lang_name = self.supported_languages.get(detected, None)
            if lang_name:
                scores[lang_name] = scores.get(lang_name, 0) + 1
        except:
            pass
        
        # Return language with highest score
        if scores:
            detected_lang = max(scores, key=scores.get)
            # Lower threshold to catch more languages
            if scores[detected_lang] >= 1:
                return detected_lang
        
        # If no Indian language detected and text contains only English characters, return English
        if all(ord(c) < 128 for c in text):
            return "english"
        
        # Default to English if uncertain
        return "english"
    
    def _detect_by_script(self, text):
        """Detect language by script/characters"""
        # Unicode ranges for Indian scripts
        script_ranges = {
            "hindi": (0x0900, 0x097F),      # Devanagari
            "bengali": (0x0980, 0x09FF),     # Bengali
            "telugu": (0x0C00, 0x0C7F),      # Telugu
            "tamil": (0x0B80, 0x0BFF),      # Tamil
            "marathi": (0x0900, 0x097F),    # Devanagari (same as Hindi)
            "gujarati": (0x0A80, 0x0AFF),   # Gujarati
            "kannada": (0x0C80, 0x0CFF),    # Kannada
            "malayalam": (0x0D00, 0x0D7F),  # Malayalam
            "punjabi": (0x0A00, 0x0A7F),    # Gurmukhi
            "urdu": (0x0600, 0x06FF),       # Arabic script
        }
        
        # Count characters in each script range
        script_counts = {}
        for lang, (start, end) in script_ranges.items():
            count = sum(1 for char in text if ord(char) >= start and ord(char) <= end)
            if count > 0:
                script_counts[lang] = count
        
        if script_counts:
            # Return language with most characters
            return max(script_counts, key=script_counts.get)
        
        return None
    
    def _detect_by_unicode_ranges(self, text):
        """More precise Unicode range detection"""
        unicode_ranges = {
            # Devanagari (Hindi, Marathi, Sanskrit)
            "hindi": [(0x0900, 0x097F)],
            "marathi": [(0x0900, 0x097F)],
            # Bengali
            "bengali": [(0x0980, 0x09FF)],
            # Telugu
            "telugu": [(0x0C00, 0x0C7F)],
            # Tamil
            "tamil": [(0x0B80, 0x0BFF)],
            # Gujarati
            "gujarati": [(0x0A80, 0x0AFF)],
            # Kannada
            "kannada": [(0x0C80, 0x0CFF)],
            # Malayalam
            "malayalam": [(0x0D00, 0x0D7F)],
            # Punjabi (Gurmukhi)
            "punjabi": [(0x0A00, 0x0A7F)],
            # Urdu (Arabic)
            "urdu": [(0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF)],
        }
        
        lang_scores = {}
        for lang, ranges in unicode_ranges.items():
            score = 0
            for start, end in ranges:
                score += sum(1 for char in text if start <= ord(char) <= end)
            if score > 0:
                lang_scores[lang] = score
        
        if lang_scores:
            # If Hindi and Marathi both detected, prefer based on specific characters
            if "hindi" in lang_scores and "marathi" in lang_scores:
                # Check for Marathi-specific characters
                marathi_chars = ['ळ', 'ऴ', 'ऱ']
                if any(char in text for char in marathi_chars):
                    return "marathi"
                return "hindi"
            return max(lang_scores, key=lang_scores.get)
        
        return None
    
    def _detect_by_keywords(self, text):
        """Detect language by common keywords"""
        text_lower = text.lower()
        text_original = text  # Keep original for exact matching
        
        # Common words/phrases in each language (expanded list)
        language_keywords = {
            "hindi": ["क्या", "है", "में", "के", "को", "से", "पर", "नहीं", "हो", "कर", "रहे", "गया", "कैसे", "कब", "कहाँ", "क्यों", "मुझे", "आप", "यह", "वह"],
            "bengali": ["কী", "কি", "হয়", "এবং", "থেকে", "এর", "করে", "নয়", "হবে", "কিভাবে", "কখন", "কোথায়", "কেন", "আমাকে", "আপনি", "এটি"],
            "telugu": ["ఏమిటి", "అంటే", "లో", "కు", "నుండి", "చేస్తున్న", "కాదు", "ఎలా", "ఎప్పుడు", "ఎక్కడ", "ఎందుకు", "నాకు", "మీరు", "ఇది"],
            "tamil": ["என்ன", "ஆகும்", "இல்", "க்கு", "இருந்து", "செய்கிற", "இல்லை", "எப்படி", "எப்போது", "எங்கே", "ஏன்", "எனக்கு", "நீங்கள்", "இது"],
            "marathi": ["काय", "आहे", "मध्ये", "ला", "पासून", "करत", "नाही", "कसे", "कधी", "कुठे", "का", "मला", "तुम्ही", "हे"],
            "gujarati": ["શું", "છે", "માં", "ને", "થી", "કરે", "નથી", "કેવી", "ક્યારે", "ક્યાં", "શા માટે", "મને", "તમે", "આ"],
            "kannada": ["ಏನು", "ಆಗಿದೆ", "ಇಲ್ಲಿ", "ಗೆ", "ನಿಂದ", "ಮಾಡುತ್ತಿದ್ದಾರೆ", "ಅಲ್ಲ", "ಹೇಗೆ", "ಎಂದು", "ಎಲ್ಲಿ", "ಏಕೆ", "ನನಗೆ", "ನೀವು", "ಇದು"],
            "malayalam": ["എന്താണ്", "ആണ്", "ഇൽ", "എന്ന്", "ചെയ്യുന്നു", "അല്ല", "എങ്ങനെ", "എപ്പോൾ", "എവിടെ", "എന്തിന്", "എനിക്ക്", "നിങ്ങൾ", "ഇത്"],
            "punjabi": ["ਕੀ", "ਹੈ", "ਵਿੱਚ", "ਨੂੰ", "ਤੋਂ", "ਕਰ", "ਨਹੀਂ", "ਕਿਵੇਂ", "ਕਦੋਂ", "ਕਿੱਥੇ", "ਕਿਉਂ", "ਮੈਨੂੰ", "ਤੁਸੀਂ", "ਇਹ"],
            "urdu": ["کیا", "ہے", "میں", "کو", "سے", "کر", "نہیں", "کیسے", "کب", "کہاں", "کیوں", "مجھے", "آپ", "یہ"],
        }
        
        lang_scores = {}
        for lang, keywords in language_keywords.items():
            score = 0
            for keyword in keywords:
                # Check both lowercase and original text for better matching
                if keyword in text_original:
                    score += 2  # Exact match in original text
                elif keyword.lower() in text_lower:
                    score += 1  # Match in lowercase
            if score > 0:
                lang_scores[lang] = score
        
        if lang_scores:
            return max(lang_scores, key=lang_scores.get)
        
        return None
    
    def speak(self, text, language="english", use_syspin=True):
        """Convert text to speech in the specified language using SYSPIN VITS or gTTS"""
        try:
            # Try SYSPIN VITS first for Indian languages
            if use_syspin and self.syspin_tts and self.syspin_tts.is_available():
                if language in self.syspin_tts.supported_languages:
                    audio_data = self.syspin_tts.synthesize(text, language, speaker="female")
                    if audio_data is not None and has_audio_libs:
                        # Save and play audio
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                            temp_path = tmp_file.name
                        
                        # Normalize audio
                        audio_data = audio_data.astype(np.float32)
                        if audio_data.max() > 1.0:
                            audio_data = audio_data / np.max(np.abs(audio_data))
                        
                        # Save as WAV
                        sf.write(temp_path, audio_data, 22050)  # SYSPIN typically uses 22kHz
                        
                        # Play audio
                        playsound(temp_path)
                        
                        # Clean up
                        try:
                            os.unlink(temp_path)
                        except:
                            pass
                        return
            
            # Fallback to gTTS for Indian languages or if SYSPIN not available
            if language in self.language_codes_tts:
                lang_code = self.language_codes_tts[language]
                
                # Create temporary file for audio
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                    temp_path = tmp_file.name
                
                # Generate speech using gTTS
                tts = gTTS(text=text, lang=lang_code, slow=False)
                tts.save(temp_path)
                
                # Play the audio
                playsound(temp_path)
                
                # Clean up
                try:
                    os.unlink(temp_path)
                except:
                    pass
            else:
                # Fallback to pyttsx3 (English only, but works offline)
                if self.engine:
                    self.engine.say(text)
                    self.engine.runAndWait()
        except Exception as e:
            print(f"Error in TTS: {e}")
            # Fallback to pyttsx3
            if self.engine:
                try:
                    self.engine.say(text)
                    self.engine.runAndWait()
                except:
                    print("Could not speak the text")
    
    def recognize_speech(self, recognizer, microphone, timeout=5, phrase_time_limit=10):
        """Recognize speech from microphone input"""
        try:
            with microphone as source:
                print("Listening...")
                # Adjust for ambient noise
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Listen for audio
                audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            
            print("Processing...")
            # Recognize speech using Google's speech recognition
            text = recognizer.recognize_google(audio, language='hi-IN,en-IN,bn-IN,te-IN,ta-IN,mr-IN,gu-IN,kn-IN,ml-IN,pa-IN,ur-IN')
            return text.lower()
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"Could not request results from speech recognition service: {e}")
            return None
        except Exception as e:
            print(f"Error in speech recognition: {e}")
            return None
    
    def get_language_name(self, lang_code):
        """Get full language name from code"""
        return self.supported_languages.get(lang_code, "english")
    
    def translate_text(self, text, target_language="english"):
        """Translate text to target language"""
        if target_language == "english" or not self.translator:
            return text
        
        try:
            # Map language names to googletrans language codes
            lang_map = {
                "hindi": "hi",
                "bengali": "bn",
                "telugu": "te",
                "tamil": "ta",
                "marathi": "mr",
                "gujarati": "gu",
                "kannada": "kn",
                "malayalam": "ml",
                "punjabi": "pa",
                "urdu": "ur",
                "english": "en"
            }
            
            target_code = lang_map.get(target_language, "en")
            if target_code == "en":
                return text
            
            translated = self.translator.translate(text, dest=target_code)
            return translated.text
        except Exception as e:
            print(f"Translation error: {e}")
            return text  # Return original text if translation fails

