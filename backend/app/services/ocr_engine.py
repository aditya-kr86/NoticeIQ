from google import genai
import io
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import cv2
import numpy as np
from dotenv import load_dotenv
import os

load_dotenv()  

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_text_pymupdf(pdf_path: str) -> str:
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    return text.strip()

def extract_text_with_gemini_vision(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)

    parts = []
    prompt = """
Read ALL text from this document image very accurately.
The text may be Hindi, English, or mixed.
Return only the extracted text exactly as seen.
Do not summarize. Do not translate.
"""

    parts.append(prompt)

    for page in doc:
        pix = page.get_pixmap(dpi=300)
        img_bytes = pix.tobytes("png")

        parts.append(
            genai.types.Part.from_bytes(
                data=img_bytes,
                mime_type="image/png"
            )
        )

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=parts
    )

    return response.text.strip()



def preprocess_image(img):
    gray = cv2.cvtColor(np.array(img), cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
    return Image.fromarray(gray)


def extract_text_ocr(pdf_path: str) -> str:
    text = ""
    doc = fitz.open(pdf_path)

    for page in doc:
        pix = page.get_pixmap(dpi=300)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img = preprocess_image(img)
        text += pytesseract.image_to_string(img, lang="eng+hin")

    return text.strip()


def extract_text_from_image(image_path: str) -> str:
    img = Image.open(image_path)
    img = preprocess_image(img)
    text = pytesseract.image_to_string(img, lang="eng+hin")
    return text.strip()


def extract_text_from_pdf(pdf_path: str) -> str:
    text = extract_text_pymupdf(pdf_path)

    if len(text) < 200:
        print("🔁 Using Gemini Vision OCR...")
        text = extract_text_with_gemini_vision(pdf_path)

    return text


