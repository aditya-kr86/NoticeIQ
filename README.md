# NoticeIQ — WhatsApp-Driven Academic Notice Intelligence

> **Forward the notice. NoticeIQ does the rest.**

NoticeIQ is an AI-powered document ingestion system that turns unorganized academic notices (PDFs/images from WhatsApp) into **searchable, structured, and publish-ready content** — while safely archiving the **original document** for authenticity.

It removes the biggest friction in colleges and universities:

> No logins. No uploads. No admin work.  
> Just forward the notice to WhatsApp.

---

## Problem

Academic authorities receive dozens of notices daily via WhatsApp/email:

- Exam schedules
- Form filling dates
- Session calendars
- Holiday lists
- General circulars

These PDFs/images get lost in chats and folders. Finding an old notice later is painful and time-consuming.

---

## Solution

NoticeIQ connects to WhatsApp via the official **WhatsApp Cloud API** and automatically:

1. Receives the document
2. Downloads and stores the original file
3. Extracts text (PDF/Image, Hindi/English)
4. Cleans OCR noise using Gemini
5. Extracts structured metadata (title, dates, course, type, etc.)
6. Stores everything for publishing and search

---

## Core Idea

Every notice becomes **three assets**:

```
storage/{media_id}/
├── original.pdf / original.jpg   ← Legal proof
├── clean_text.txt                ← Readable content
└── metadata.json                 ← Machine intelligence
```

---

## Architecture

```
WhatsApp Message (PDF/Image)
    ↓
[FastAPI Webhook] /webhook/whatsapp
    ↓
[Background Task] - Async Processing
    ↓
1. Download Media (WhatsApp Cloud API)
    ↓
2. OCR Processing:
   • PDF → PyMuPDF (text extraction)
   • If text < 200 chars → Gemini Vision OCR
   • Images → Tesseract + Preprocessing (OpenCV)
    ↓
3. Text Cleaning (Gemini 2.0 Flash)
   • Fix OCR noise
   • Restore formatting
   • Preserve original language
    ↓
4. Metadata Extraction (Gemini 2.0 Flash)
   • Title, dates, course, session
   • Notice type, summary
    ↓
5. Storage
   storage/{media_id}/
   ├── original.{pdf|jpg|png}
   ├── clean_text.txt
   └── metadata.json
```

---

## Features

- WhatsApp as upload interface
- Works with PDF, JPG, PNG
- Hindi + English + Mixed notices
- Scanned documents supported
- Automatic OCR fallback using Gemini Vision
- AI-based text cleaning
- AI-based metadata extraction
- Original document preserved
- Background processing (no webhook delay)
- Duplicate webhook protection

---

## Tech Stack

| Layer | Tech |
|---|---|
| Backend Framework | FastAPI |
| WhatsApp Integration | WhatsApp Cloud API (Meta) |
| PDF Text Extraction | PyMuPDF (fitz) |
| OCR Engine | Tesseract (pytesseract) + Gemini Vision |
| AI Text Cleaning | Gemini 2.0 Flash |
| AI Metadata Extraction | Gemini 2.0 Flash |
| Image Processing | OpenCV, Pillow |
| HTTP Client | httpx (async) |
| Environment Config | python-dotenv |
| Storage | Local filesystem (S3 ready) |

---

## Setup

### 1. Clone and Navigate

```bash
cd NoticeIQ
```

### 2. Backend Environment Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**requirements.txt includes:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `python-dotenv` - Environment variables
- `httpx` - Async HTTP client
- `google-genai` - Gemini API SDK
- `PyMuPDF` - PDF text extraction
- `pytesseract` - OCR wrapper
- `Pillow` - Image processing
- `opencv-python` - Image preprocessing
- `numpy` - Array operations

### 4. Install System Dependencies (Linux)

```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-hin -y
```

**For macOS:**
```bash
brew install tesseract tesseract-lang
```

### 5. Configure Environment Variables

Create `.env` file in `backend/` directory:

```bash
VERIFY_TOKEN=noticeiq_verify_123
ACCESS_TOKEN=YOUR_WHATSAPP_CLOUD_API_TOKEN
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

**Get your tokens:**
- **WhatsApp Token**: [Meta Developer Console](https://developers.facebook.com/) → WhatsApp → API Setup
- **Gemini API Key**: [Google AI Studio](https://aistudio.google.com/app/apikey)

### 6. Create Required Directories

```bash
mkdir -p storage
```

### 7. Run the Server

```bash
uvicorn main:app --reload --port 8000
```

### 8. Expose with ngrok (for WhatsApp webhook)

In a new terminal:

```bash
ngrok http 8000
```

Copy the ngrok HTTPS URL (e.g., `https://abc123.ngrok.io`).

### 9. Configure WhatsApp Webhook

1. Go to [Meta Developer Console](https://developers.facebook.com/)
2. Navigate to WhatsApp → Configuration
3. Set webhook URL: `https://your-ngrok-url.ngrok.io/webhook/whatsapp`
4. Set verify token: `noticeiq_verify_123` (same as in .env)
5. Subscribe to `messages` webhook field

### 10. Verify Setup (Optional but Recommended)

Run the verification script to check all components:

```bash
python verify_setup.py
```

This will check:
- Python version and packages
- System dependencies (Tesseract)
- Environment variables
- Directory structure
- Service imports

---

## How it Works

### Test the System

1. Send any notice (PDF/JPG/PNG) to your WhatsApp test number
2. NoticeIQ processes it in the background
3. Check the `backend/storage/{media_id}/` folder

**You'll find:**
- `original.pdf` or `original.jpg/png` - Original document
- `clean_text.txt` - AI-cleaned, formatted text
- `metadata.json` - Structured metadata

### Example Output Structure

```
backend/storage/1213064924363240/
├── original.jpg
├── clean_text.txt
└── metadata.json (contains: title, organization, course, 
                            session, academic_year, notice_type, 
                            important_dates, summary)
```

### Processing Flow

1. **Webhook receives** document/image from WhatsApp
2. **Deduplication check** (in-memory set)
3. **Background task** starts processing
4. **Download** media from WhatsApp CDN
5. **Text extraction:**
   - PDF: PyMuPDF → if text < 200 chars → Gemini Vision
   - Image: OpenCV preprocessing → Tesseract OCR
6. **AI text cleaning** via Gemini (preserves original language)
7. **AI metadata extraction** via Gemini (structured JSON)
8. **Save** all three assets to storage folder

---

## Current Status

### Completed Features

- ✔️ **WhatsApp Cloud API Integration** - Webhook receive & verify
- ✔️ **Media Download** - Async download from WhatsApp CDN
- ✔️ **Multi-format Support** - PDF, JPG, PNG
- ✔️ **Intelligent OCR**:
  - PyMuPDF for digital PDFs
  - Gemini Vision for scanned/low-quality PDFs
  - Tesseract + OpenCV for images
  - Hindi + English support
- ✔️ **AI Text Cleaning** - Gemini removes OCR noise, preserves language
- ✔️ **AI Metadata Extraction** - Structured JSON output
- ✔️ **Background Processing** - Non-blocking webhook response
- ✔️ **Duplicate Prevention** - In-memory deduplication
- ✔️ **Original Document Archive** - Safe storage of source files

### Project Structure

```
whatsapp webhook/
├── backend/
│   ├── main.py                    # FastAPI app & webhook handlers
│   ├── requirements.txt           # Python dependencies
│   ├── .env                       # Environment variables
│   ├── app/
│   │   └── services/
│   │       ├── download_media.py      # WhatsApp media downloader
│   │       ├── ocr_engine.py          # OCR: PyMuPDF, Tesseract, Gemini
│   │       ├── text_cleaner.py        # AI text cleaning
│   │       └── metadata_extractor.py  # AI metadata extraction
│   └── storage/
│       └── {media_id}/
│           ├── original.{ext}
│           ├── clean_text.txt
│           └── metadata.json
├── frontend/                      # (Future web dashboard)
└── README.md
```

---

## Future Target (Roadmap)

### Phase 1 — Database & Search

* PostgreSQL schema for notices
* Full-text search
* Filters by course, session, type, dates

### Phase 2 — Web Dashboard

* Notice listing page
* PDF preview
* Metadata display
* Search UI for staff/students

### Phase 3 — Auto Publishing

* Auto-generate notice web pages
* “View Original PDF” link
* Tag-based navigation

### Phase 4 — WhatsApp Bot Replies

* “Notice received” reply
* “Notice published under X category” reply with link

### Phase 5 — Cloud Storage

* Move from local storage to Amazon S3
* Versioning and backup

### Phase 6 — RAG / AI Query

* Ask: *“Show exam notices for 2023 batch”*
* Natural language search over notices

### Phase 7 — Role-based Access

* Admin / Staff / Student roles

### Phase 8 — Production Deployment

* Custom WhatsApp number
* Business verification
* College-wide deployment

---

## Vision

NoticeIQ is not a notice portal.

It is a **Document Intelligence System powered by WhatsApp and AI**
for colleges, universities, and government institutions.

---

## Author

Built as a real-world AI automation product concept for academic institutions.

```
Forward the notice. NoticeIQ does the rest.
