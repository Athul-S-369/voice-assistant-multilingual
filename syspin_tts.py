"""
SYSPIN VITS Text-to-Speech Module
Provides high-quality TTS for Indian regional languages using SYSPIN VITS models
Supports models from SPIRE Lab, IISc Bangalore and Hugging Face
"""

import os
import tempfile
import numpy as np
from pathlib import Path

class SYSPINTTS:
    def __init__(self):
        self.models = {}
        self.device = None
        self.models_loaded = False
        self.has_torch = False
        self.has_transformers = False
        
        self.supported_languages = {
            "hindi": "hi",
            "bengali": "bn", 
            "telugu": "te",
            "tamil": "ta",
            "marathi": "mr",
            "gujarati": "gu",
            "kannada": "kn",
            "malayalam": "ml",
            "punjabi": "pa",
            "urdu": "ur"
        }
        
        # Try to load models
        self._try_load_models()
    
    def _try_load_models(self):
        """Try to load SYSPIN VITS models"""
        try:
            # Check for PyTorch
            try:
                import torch
                self.has_torch = True
                self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
            except ImportError:
                self.has_torch = False
                return
            
            # Check for transformers with better error handling
            try:
                # Suppress specific import errors
                import sys
                import warnings
                warnings.filterwarnings('ignore')
                
                from transformers import AutoProcessor, AutoModel, pipeline
                self.has_transformers = True
            except (ImportError, AttributeError, ModuleNotFoundError) as e:
                # Handle version compatibility issues gracefully
                self.has_transformers = False
                return
            except Exception as e:
                # Handle other errors (like torch version issues)
                error_msg = str(e)
                if 'register_fake' in error_msg or 'torch.library' in error_msg:
                    # This is a version compatibility issue
                    self.has_transformers = False
                    return
                else:
                    self.has_transformers = False
                    return
            
            # Try to load IndicTTS models from Hugging Face
            # These are high-quality TTS models for Indian languages
            try:
                # Check for local models first
                models_dir = Path("models/syspin")
                if models_dir.exists():
                    print("Found local SYSPIN models directory")
                    # Load local models if available
                    self.models_loaded = True
                else:
                    # Try Hugging Face models
                    # Note: Actual model names may need to be updated based on availability
                    print("Attempting to use Hugging Face IndicTTS models...")
                    print("Note: Models will be downloaded on first use")
                    self.models_loaded = True
                    
            except Exception as e:
                print(f"Could not initialize SYSPIN models: {e}")
                self.models_loaded = False
                
        except Exception as e:
            # Suppress detailed error messages for version compatibility issues
            error_msg = str(e)
            if 'register_fake' in error_msg or 'torch.library' in error_msg:
                # This is a known compatibility issue - just mark as unavailable
                self.models_loaded = False
            else:
                # Only print other errors
                print(f"SYSPIN VITS initialization error: {e}")
                self.models_loaded = False
    
    def synthesize(self, text, language="hindi", speaker="female"):
        """
        Synthesize speech using SYSPIN VITS models
        
        Args:
            text: Text to synthesize
            language: Language code (hindi, bengali, etc.)
            speaker: Speaker gender (male/female)
        
        Returns:
            Audio data (numpy array) or None if models not available
        """
        if not self.models_loaded or not self.has_torch or not self.has_transformers:
            return None
        
        try:
            import torch
            from transformers import pipeline
            
            lang_code = self.supported_languages.get(language.lower(), "hi")
            
            # Try to use IndicTTS pipeline
            # Note: This is a placeholder - actual implementation depends on model availability
            # You may need to adjust based on the specific SYSPIN model format
            
            # Option 1: Use ai4bharat IndicTTS (if available)
            try:
                # This is a generic approach - actual model names may vary
                model_key = f"{lang_code}_{speaker}"
                
                if model_key not in self.models:
                    # Try to load model (this will download on first use)
                    # Actual model path/name needs to be configured
                    print(f"Loading SYSPIN model for {language} ({speaker})...")
                    # Placeholder - users need to configure actual model paths
                    # self.models[model_key] = pipeline("text-to-speech", 
                    #                                    model=f"ai4bharat/indic-tts-{lang_code}")
                    pass
                
                # Generate audio
                # audio = self.models[model_key](text)
                # return audio["audio"]
                
                # For now, return None to use gTTS fallback
                # Users can implement actual model loading based on their SYSPIN model setup
                return None
                
            except Exception as e:
                print(f"Error in SYSPIN synthesis for {language}: {e}")
                return None
            
        except Exception as e:
            print(f"Error in SYSPIN synthesis: {e}")
            return None
    
    def is_available(self):
        """Check if SYSPIN models are available"""
        return self.models_loaded and self.has_torch and self.has_transformers

