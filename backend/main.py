from fastapi import FastAPI, Request, BackgroundTasks
import json
import os
from dotenv import load_dotenv

from app.services.ocr_engine import extract_text_from_pdf, extract_text_from_image
from app.services.text_cleaner import clean_ocr_text
from app.services.metadata_extractor import extract_notice_metadata
from app.services.download_media import download_whatsapp_media

load_dotenv()

app = FastAPI()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")

# In-memory dedup (later DB se karenge)
PROCESSED = set()


# ------------------ BACKGROUND PROCESS ------------------ #
async def process_notice(msg: dict):
    try:
        msg_type = msg["type"]
        media_obj = msg[msg_type]

        media_id = media_obj["id"]
        mime_type = media_obj["mime_type"]

        print(f"📥 Processing media: {media_id}")

        # Step 1 — Download file
        file_path = await download_whatsapp_media(media_id, mime_type)

        # Step 2 — Extract text
        if file_path.endswith(".pdf"):
            raw_text = extract_text_from_pdf(file_path)
        else:
            raw_text = extract_text_from_image(file_path)

        # Step 3 — Clean text via Gemini
        clean_text = clean_ocr_text(raw_text)

        folder_path = os.path.dirname(file_path)

        text_file_path = os.path.join(folder_path, "clean_text.txt")
        with open(text_file_path, "w", encoding="utf-8") as f:
            f.write(clean_text)

        print(f"🧹 Clean text saved: {text_file_path}")

        # Step 4 — Extract metadata
        metadata = extract_notice_metadata(clean_text)

        meta_file_path = os.path.join(folder_path, "metadata.json")
        with open(meta_file_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)

        print(f"📦 Metadata saved: {meta_file_path}")

    except Exception as e:
        print("❌ Background Error:", e)


# ------------------ WEBHOOK VERIFY ------------------ #
@app.get("/webhook/whatsapp")
async def verify(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)

    return {"error": "Verification failed"}


# ------------------ WEBHOOK RECEIVE ------------------ #
@app.post("/webhook/whatsapp")
async def receive_webhook(request: Request, background_tasks: BackgroundTasks):
    data = await request.json()

    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        msg_type = msg["type"]

        if msg_type in ["document", "image"]:
            media_id = msg[msg_type]["id"]

            # Dedup check
            if media_id in PROCESSED:
                print("⚠️ Duplicate ignored:", media_id)
                return {"status": "duplicate"}

            PROCESSED.add(media_id)

            # 🔥 Heavy work in background
            background_tasks.add_task(process_notice, msg)

    except Exception as e:
        print("❌ Webhook Error:", e)

    # Immediate response to Meta
    return {"status": "received"}

# @app.post("/webhook/whatsapp")
# async def receive_webhook(request: Request):
#     data = await request.json()

#     try:
#         msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
#         msg_type = msg["type"]

#         if msg_type in ["document", "image"]:

#             media_obj = msg[msg_type]  # document OR image

#             media_id = media_obj["id"]

#             if media_id in PROCESSED:
#                 print("⚠️ Duplicate event ignored:", media_id)
#                 return {"status": "duplicate"}

#             PROCESSED.add(media_id)

#             # filename only exists for document
#             filename = media_obj.get("filename", f"{media_id}.jpg")

#             file_path = await download_whatsapp_media(media_id, filename)

#             if file_path.endswith(".pdf"):
#                 raw_text = extract_text_from_pdf(file_path)
#             else:
#                 from ocr_engine import extract_text_from_image
#                 raw_text = extract_text_from_image(file_path)

#             folder_path = os.path.dirname(file_path)
#             clean_text = clean_ocr_text(raw_text)

#             text_file_path = os.path.join(folder_path, "clean_text.txt")

#             with open(text_file_path, "w", encoding="utf-8") as f:
#                 f.write(clean_text)

#             print(f"🧹 Clean text saved: {text_file_path}")


#             # We are Saving Metadata of Notice
#             metadata = extract_notice_metadata(clean_text)

#             meta_file_path = os.path.join(folder_path, "metadata.json")

#             with open(meta_file_path, "w", encoding="utf-8") as f:
#                 json.dump(metadata, f, indent=2, ensure_ascii=False)

#             print("📦 Metadata saved:", meta_file_path)



#     except Exception as e:
#         print("Error:", e)

#     return {"status": "received"}



