# 🚀 NoticeIQ — WhatsApp-Driven Academic Notice Intelligence

> **Forward the notice. NoticeIQ does the rest.**

NoticeIQ is an AI-powered document ingestion system that turns unorganized academic notices (PDFs/images from WhatsApp) into **searchable, structured, and publish-ready content** — while safely archiving the **original document** for authenticity.

It removes the biggest friction in colleges and universities:

> No logins. No uploads. No admin work.  
> Just forward the notice to WhatsApp.

---

## 🎯 Problem

Academic authorities receive dozens of notices daily via WhatsApp/email:

- Exam schedules
- Form filling dates
- Session calendars
- Holiday lists
- General circulars

These PDFs/images get lost in chats and folders. Finding an old notice later is painful and time-consuming.

---

## 💡 Solution

NoticeIQ connects to WhatsApp via the official **WhatsApp Cloud API** and automatically:

1. Receives the document
2. Downloads and stores the original file
3. Extracts text (PDF/Image, Hindi/English)
4. Cleans OCR noise using Gemini
5. Extracts structured metadata (title, dates, course, type, etc.)
6. Stores everything for publishing and search

---

## 🧠 Core Idea

Every notice becomes **three assets**:

```

storage/{media_id}/
original.pdf / original.jpg   ← Legal proof
clean_text.txt                ← Readable content
metadata.json                 ← Machine intelligence

```

---

## 🏗️ Architecture

```

WhatsApp → Webhook → Download → OCR / Gemini Vision
→ Clean Text (Gemini) → Metadata (Gemini)
→ Stored for search & publishing

````

---

## ✨ Features

- ✅ WhatsApp as upload interface
- ✅ Works with PDF, JPG, PNG
- ✅ Hindi + English + Mixed notices
- ✅ Scanned documents supported
- ✅ Automatic OCR fallback using Gemini Vision
- ✅ AI-based text cleaning
- ✅ AI-based metadata extraction
- ✅ Original document preserved
- ✅ Background processing (no webhook delay)
- ✅ Duplicate webhook protection

---

## 🛠️ Tech Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI |
| WhatsApp Integration | WhatsApp Cloud API (Meta) |
| PDF/Text | PyMuPDF |
| OCR | Tesseract (light) + Gemini Vision |
| AI Cleaning | Gemini 2.0 Flash |
| Metadata Extraction | Gemini |
| Image Processing | OpenCV, Pillow |
| Storage | Local (S3 ready) |

---

## ⚙️ Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
sudo apt install tesseract-ocr tesseract-ocr-hin
````

### 2. `.env`

```
VERIFY_TOKEN=noticeiq_verify_123
ACCESS_TOKEN=YOUR_META_TOKEN
GEMINI_API_KEY=YOUR_GEMINI_KEY
```

### 3. Run

```bash
uvicorn main:app --reload --port 8000
ngrok http 8000
```

Add ngrok URL to Meta webhook.

---

## 🧪 How it works

Send any notice (PDF/Image) to the WhatsApp test number.

NoticeIQ will automatically create:

* `original.*`
* `clean_text.txt`
* `metadata.json`

inside `storage/`.

---

## 🧭 Current Status

✔️ WhatsApp webhook connected
✔️ PDF & image ingestion
✔️ Multilingual OCR
✔️ Gemini Vision for small text
✔️ AI text cleaning
✔️ AI metadata extraction
✔️ Background processing

---

## 🌐 Future Target (Roadmap)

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

## 🧠 Vision

NoticeIQ is not a notice portal.

It is a **Document Intelligence System powered by WhatsApp and AI**
for colleges, universities, and government institutions.

---

## 📌 Author

Built as a real-world AI automation product concept for academic institutions.

```
Forward the notice. NoticeIQ does the rest.
