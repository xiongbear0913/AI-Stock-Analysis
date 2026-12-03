
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from ai_provider import AIProvider, StockAnalysis

load_dotenv()


class GeminiProvider(AIProvider):

    def analyze(self, prompt):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("找不到 GEMINI_API_KEY")

        client = genai.Client(api_key=api_key)
        model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_json_schema=StockAnalysis.model_json_schema()
            )
        )

        result = StockAnalysis.model_validate_json(response.text)
        return result.model_dump()
