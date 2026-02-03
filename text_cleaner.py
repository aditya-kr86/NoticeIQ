from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def clean_ocr_text(raw_text: str) -> str:
    prompt = f"""
You are given raw OCR extracted text from an academic notice document.

The text may be:
- Hindi
- English
- Mixed Hindi and English

IMPORTANT RULES:
- Preserve the ORIGINAL language. Do NOT translate.
- Do NOT summarize.
- Do NOT add new information.
- Only clean OCR noise and formatting.

The OCR text may contain:
- Broken words
- Random symbols
- Incorrect line breaks
- Garbage characters
- Misaligned spacing

Your task:
1. Reconstruct the text into clean, readable, properly formatted notice text.
2. Fix broken words and spacing.
3. Restore proper paragraphs and line structure.
4. Preserve dates, names, numbers, headings exactly as they appear.
5. Keep the notice structure intact (titles, tables, sections).

Return ONLY the cleaned notice text.
No explanations. No extra comments.

OCR TEXT:
{raw_text}
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )

    return response.text.strip()
