#!/usr/bin/env python3
"""
Build script for creating PrivacyLens executable using PyInstaller.
"""

import os
import sys
import subprocess
from pathlib import Path

def build_executable():
    """Build the PrivacyLens executable."""
    print("🔨 Building PrivacyLens executable...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window (GUI app)
        "--name=PrivacyLens",          # Executable name
        "--icon=app/resources/icon.ico", # App icon (if you have one)
        "--add-data=app;app",          # Include app directory
        "--hidden-import=cv2",         # Ensure OpenCV is included
        "--hidden-import=pytesseract", # Ensure pytesseract is included
        "--hidden-import=PIL",         # Ensure Pillow is included
        "--hidden-import=PyQt6",       # Ensure PyQt6 is included
        "app/main.py"                  # Entry point
    ]
    
    # Remove icon parameter if icon doesn't exist
    if not Path("app/resources/icon.ico").exists():
        cmd = [c for c in cmd if not c.startswith("--icon")]
    
    try:
        subprocess.run(cmd, check=True)
        print("✅ Build successful!")
        print("📁 Executable created in: dist/PrivacyLens.exe")
        
        # Show file size
        exe_path = Path("dist/PrivacyLens.exe")
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"📊 File size: {size_mb:.1f} MB")
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    
    return True

def install_pyinstaller():
    """Install PyInstaller if not already installed."""
    try:
        import PyInstaller
        print("✅ PyInstaller already installed")
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)

if __name__ == "__main__":
    print("🔒 PrivacyLens Build Script")
    print("=" * 40)
    
    install_pyinstaller()
    
    if build_executable():
        print("\n🎉 Build complete!")
        print("You can now distribute dist/PrivacyLens.exe")
    else:
        print("\n💥 Build failed!")
        sys.exit(1)