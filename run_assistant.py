"""
Main launcher script for Menopause Care Voice Assistant
Checks dependencies and starts the web interface
"""

import sys
import os

def check_dependencies():
    """Check if required dependencies are installed"""
    required = [
        'speech_recognition',
        'gtts',
        'langdetect',
        'googletrans',
        'flask',
        'flask_cors',
        'pydub'
    ]
    
    missing = []
    for module in required:
        try:
            __import__(module)
        except ImportError:
            missing.append(module)
    
    if missing:
        print("=" * 60)
        print("Missing required dependencies:")
        for m in missing:
            print(f"  - {m}")
        print("\nPlease install dependencies:")
        print("  pip install -r requirements.txt")
        print("=" * 60)
        return False
    
    return True

def main():
    """Main entry point"""
    print("=" * 60)
    print("Menopause Care Voice Assistant")
    print("=" * 60)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Try to import and run the app
    try:
        print("\nStarting web server...")
        print("Server will be available at: http://localhost:5000")
        print("Press Ctrl+C to stop the server\n")
        
        from app import app
        app.run(host='127.0.0.1', port=5000, debug=False)
        
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError starting server: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check if port 5000 is available")
        print("3. Ensure microphone permissions are granted")
        sys.exit(1)

if __name__ == "__main__":
    main()

