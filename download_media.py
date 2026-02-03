from dotenv import load_dotenv
import httpx
import os

load_dotenv()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

async def download_whatsapp_media(media_id: str, mime_type: str):
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

    async with httpx.AsyncClient() as client:
        # Step 1: Get media URL
        meta_res = await client.get(
            f"https://graph.facebook.com/v24.0/{media_id}",
            headers=headers
        )
        meta_json = meta_res.json()
        media_url = meta_json.get("url")

        if not media_url:
            raise Exception(f"No media URL returned: {meta_json}")

        # Step 2: Download actual media WITH headers
        file_res = await client.get(media_url, headers=headers)

        if file_res.status_code != 200:
            raise Exception(file_res.text)

    # Decide extension
    if "pdf" in mime_type:
        ext = "pdf"
    elif "jpeg" in mime_type or "jpg" in mime_type:
        ext = "jpg"
    elif "png" in mime_type:
        ext = "png"
    else:
        ext = "bin"

    folder_path = f"storage/{media_id}"
    os.makedirs(folder_path, exist_ok=True)

    file_path = f"{folder_path}/original.{ext}"

    with open(file_path, "wb") as f:
        f.write(file_res.content)

    print(f"✅ Saved: {file_path}")
    return file_path
