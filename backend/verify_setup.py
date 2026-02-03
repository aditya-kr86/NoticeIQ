#!/usr/bin/env python3
"""
NoticeIQ Setup Verification Script
Checks all dependencies, environment variables, and system components
"""

import sys
import subprocess
import os
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def check_python_version():
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    return True

def check_python_packages():
    print_header("Checking Python Packages")
    packages = [
        'fastapi',
        'uvicorn',
        'dotenv',
        'httpx',
        'google.genai',
        'fitz',  # PyMuPDF
        'pytesseract',
        'PIL',  # Pillow
        'cv2',  # opencv-python
        'numpy'
    ]
    
    all_ok = True
    for package in packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"❌ {package} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_system_commands():
    print_header("Checking System Commands")
    commands = ['tesseract', 'ngrok']
    
    all_ok = True
    for cmd in commands:
        try:
            result = subprocess.run([cmd, '--version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            if result.returncode == 0:
                print(f"✓ {cmd}")
            else:
                print(f"⚠ {cmd} - Found but version check failed")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            if cmd == 'tesseract':
                print(f"❌ {cmd} - NOT FOUND (Required)")
                all_ok = False
            else:
                print(f"⚠ {cmd} - NOT FOUND (Optional, needed for webhook)")
    
    return all_ok

def check_environment_file():
    print_header("Checking Environment File")
    env_path = Path('.env')
    
    if not env_path.exists():
        print("❌ .env file NOT FOUND")
        print("   Copy .env.example to .env and fill in your tokens")
        return False
    
    print("✓ .env file exists")
    
    # Load and check variables
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = ['VERIFY_TOKEN', 'ACCESS_TOKEN', 'GEMINI_API_KEY']
    all_ok = True
    
    for var in required_vars:
        value = os.getenv(var)
        if not value or 'YOUR_' in value:
            print(f"❌ {var} - Not configured")
            all_ok = False
        else:
            print(f"✓ {var} - Configured")
    
    return all_ok

def check_directory_structure():
    print_header("Checking Directory Structure")
    
    required_dirs = [
        'app/services',
        'storage'
    ]
    
    all_ok = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✓ {dir_path}/")
        else:
            print(f"❌ {dir_path}/ - NOT FOUND")
            all_ok = False
    
    required_files = [
        'main.py',
        'requirements.txt',
        'app/__init__.py',
        'app/services/__init__.py',
        'app/services/download_media.py',
        'app/services/ocr_engine.py',
        'app/services/text_cleaner.py',
        'app/services/metadata_extractor.py'
    ]
    
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"✓ {file_path}")
        else:
            print(f"❌ {file_path} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_imports():
    print_header("Checking Service Imports")
    
    try:
        from app.services.download_media import download_whatsapp_media
        print("✓ download_media")
    except Exception as e:
        print(f"❌ download_media - {str(e)}")
        return False
    
    try:
        from app.services.ocr_engine import extract_text_from_pdf, extract_text_from_image
        print("✓ ocr_engine")
    except Exception as e:
        print(f"❌ ocr_engine - {str(e)}")
        return False
    
    try:
        from app.services.text_cleaner import clean_ocr_text
        print("✓ text_cleaner")
    except Exception as e:
        print(f"❌ text_cleaner - {str(e)}")
        return False
    
    try:
        from app.services.metadata_extractor import extract_notice_metadata
        print("✓ metadata_extractor")
    except Exception as e:
        print(f"❌ metadata_extractor - {str(e)}")
        return False
    
    return True

def main():
    print("\n" + "🚀 " + "="*58)
    print("  NoticeIQ - Setup Verification")
    print("="*60 + "\n")
    
    checks = [
        ("Python Version", check_python_version),
        ("Directory Structure", check_directory_structure),
        ("Python Packages", check_python_packages),
        ("System Commands", check_system_commands),
        ("Environment File", check_environment_file),
        ("Service Imports", check_imports)
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n❌ Error checking {name}: {str(e)}")
            results[name] = False
    
    # Summary
    print_header("Summary")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for name, result in results.items():
        status = "✓ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    print(f"\n{'='*60}")
    print(f"  Results: {passed}/{total} checks passed")
    print(f"{'='*60}\n")
    
    if all(results.values()):
        print("✅ All checks passed! Ready to run:")
        print("   uvicorn main:app --reload --port 8000")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
