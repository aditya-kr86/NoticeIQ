# NoticeIQ - Quick Start Guide

## Prerequisites
- Python 3.8+ installed
- Linux/macOS with terminal access
- WhatsApp Business Account (Meta)
- Gemini API Key (Google)

---

## Quick Setup (5 minutes)

### Step 1: Navigate to Backend
```bash
cd "whatsapp webhook/backend"
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Install Tesseract
**Linux:**
```bash
sudo apt update && sudo apt install tesseract-ocr tesseract-ocr-hin -y
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

### Step 5: Configure Environment
```bash
cp .env.example .env
nano .env  # Or use your preferred editor
```

**Required values:**
- `VERIFY_TOKEN` - Keep as `noticeiq_verify_123` or change
- `ACCESS_TOKEN` - Get from Meta Developer Console
- `GEMINI_API_KEY` - Get from Google AI Studio

### Step 6: Verify Setup
```bash
python verify_setup.py
```

### Step 7: Run Server
```bash
uvicorn main:app --reload --port 8000
```

### Step 8: Expose with ngrok (New Terminal)
```bash
ngrok http 8000
```

### Step 9: Configure WhatsApp Webhook
1. Go to https://developers.facebook.com/
2. Select your app → WhatsApp → Configuration
3. Webhook URL: `https://YOUR_NGROK_URL/webhook/whatsapp`
4. Verify Token: Same as `VERIFY_TOKEN` in .env
5. Subscribe to: `messages`

---

## Test It!

1. Send a PDF or image to your WhatsApp test number
2. Check terminal logs
3. View results in `backend/storage/{media_id}/`

---

## Troubleshooting

### Import Errors
- Make sure virtual environment is activated: `source .venv/bin/activate`
- Reinstall packages: `pip install -r requirements.txt`

### Tesseract Not Found
- Verify installation: `tesseract --version`
- Install language packs: `sudo apt install tesseract-ocr-hin`

### Webhook Not Receiving
- Check ngrok is running and URL is correct
- Verify ACCESS_TOKEN in .env
- Check Meta webhook subscription is active

### Gemini API Errors
- Verify GEMINI_API_KEY is correct
- Check API quota at https://aistudio.google.com/

---

## File Structure After Setup

```
backend/
├── .venv/                  # Virtual environment (created)
├── .env                    # Your environment variables (created)
├── storage/                # Media storage (auto-created)
├── main.py                 # FastAPI app
├── requirements.txt        # Dependencies
├── verify_setup.py         # Setup verification script
└── app/
    ├── __init__.py
    └── services/
        ├── __init__.py
        ├── download_media.py
        ├── ocr_engine.py
        ├── text_cleaner.py
        └── metadata_extractor.py
```

---

## Common Commands

**Activate venv:**
```bash
source .venv/bin/activate
```

**Deactivate venv:**
```bash
deactivate
```

**Run server:**
```bash
uvicorn main:app --reload --port 8000
```

**Check logs:**
- Terminal shows real-time processing logs
- Look for: ✅, 📥, 🧹, 📦 emojis

**Stop server:**
- Press `Ctrl+C`

---

## Next Steps

✓ System is running
✓ Webhook is connected
✓ Test document sent

Now you can:
1. Send more documents to test
2. Explore `storage/` folders to see outputs
3. Check `metadata.json` for structured data
4. Review `clean_text.txt` for cleaned content

---

## Need Help?

- Check README.md for detailed documentation
- Run `python verify_setup.py` to diagnose issues
- Review terminal logs for specific errors
