from google import genai
import json
import os
import re
from dotenv import load_dotenv

load_dotenv()  

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_notice_metadata(clean_text: str) -> dict:
    prompt = f"""
Extract structured metadata from this academic notice.

Return ONLY pure JSON. No explanation.

Fields:
- title
- organization
- course
- session
- academic_year
- notice_type
- important_dates (list)
- summary

Notice Text:
{clean_text}
"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )

    raw = response.text.strip()

    # 🔥 Extract JSON safely from Gemini output
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in Gemini response")

    json_str = match.group(0)
    return json.loads(json_str)
