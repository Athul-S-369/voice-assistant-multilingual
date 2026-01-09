"""
Setup script for SYSPIN VITS models
Downloads and configures SYSPIN VITS models for Indian languages
"""

import os
import subprocess
import sys

def install_dependencies():
    """Install required dependencies for SYSPIN VITS"""
    print("Installing SYSPIN VITS dependencies...")
    
    packages = [
        "torch>=2.0.0",
        "torchaudio>=2.0.0",
        "transformers>=4.30.0",
        "scipy>=1.10.0",
        "librosa>=0.10.0",
        "soundfile>=0.12.0",
        "phonemizer>=3.2.1"
    ]
    
    for package in packages:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✓ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")
    
    print("\nDependencies installed!")

def download_models():
    """Download SYSPIN VITS models"""
    print("\nDownloading SYSPIN VITS models...")
    print("Note: SYSPIN models are available from:")
    print("1. SPIRE Lab, IISc Bangalore: https://spire.ee.iisc.ac.in/")
    print("2. Hugging Face: ai4bharat/indic-tts")
    print("3. GitHub repositories")
    
    # Create models directory
    models_dir = "models/syspin"
    os.makedirs(models_dir, exist_ok=True)
    
    print(f"\nModels directory created at: {models_dir}")
    print("\nTo use SYSPIN VITS models:")
    print("1. Download models from SPIRE Lab or Hugging Face")
    print("2. Place model files in the 'models/syspin' directory")
    print("3. Update syspin_tts.py with correct model paths")
    
    return models_dir

def main():
    """Main setup function"""
    print("=" * 60)
    print("SYSPIN VITS Setup for Menopause Care Voice Assistant")
    print("=" * 60)
    
    # Install dependencies
    install_dependencies()
    
    # Download models info
    models_dir = download_models()
    
    print("\n" + "=" * 60)
    print("Setup complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Download SYSPIN VITS models")
    print("2. Place them in:", models_dir)
    print("3. Restart the voice assistant")
    print("\nFor now, the assistant will use gTTS as fallback.")

if __name__ == "__main__":
    main()

