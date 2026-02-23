"""
Quick start script for UVCI AI Assistant
Run this script to start the server quickly
"""
# -*- coding: utf-8 -*-
import os
import sys
from pathlib import Path

# Configure UTF-8 encoding for Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass


def check_environment():
    """Check if environment is properly configured"""
    print("[*] Checking environment...")

    # Check if .env exists
    if not Path(".env").exists():
        print("[!] Warning: .env file not found!")
        print("[*] Creating .env from .env.example...")
        try:
            with open(".env.example", "r", encoding="utf-8") as src:
                with open(".env", "w", encoding="utf-8") as dst:
                    dst.write(src.read())
            print("[+] .env file created!")
            print("[!] Please edit .env and add your HUGGINGFACE_API_KEY")
            return False
        except Exception as e:
            print(f"[ERROR] Error creating .env: {e}")
            return False

    print("[+] Environment checks passed!")
    return True


def create_directories():
    """Create necessary directories"""
    print("[*] Creating directories...")

    directories = [
        "logs",
        "data/interactions",
    ]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)

    print("[+] Directories created!")


def start_server():
    """Start the FastAPI server"""
    print("\n" + "="*50)
    print(" Starting UVCI AI Assistant Server...")
    print("="*50 + "\n")

    create_directories()

    # Skip environment check for now (venv not required)
    # if not check_environment():
    #     print("\n[ERROR] Environment check failed. Please fix the issues above.")
    #     return

    print("\n[*] Server will start on: http://localhost:8001")
    print("[*] API docs will be available at: http://localhost:8001/docs")
    print("\n[!] Press Ctrl+C to stop the server\n")

    # Start uvicorn
    import uvicorn
    from app.core.config import settings

    uvicorn.run(
        "app.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
        log_level=settings.LOG_LEVEL.lower()
    )


if __name__ == "__main__":
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n\n[*] Server stopped. Goodbye!")
    except Exception as e:
        print(f"\n[ERROR] Error starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
