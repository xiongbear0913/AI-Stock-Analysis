
import os
from dotenv import load_dotenv
from openai import OpenAI

from ai_provider import AIProvider, StockAnalysis

load_dotenv()


class OpenAIProvider(AIProvider):

    def analyze(self, prompt):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("找不到 OPENAI_API_KEY")

        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

        schema = {
            "type": "object",
            "properties": {
                "trend": {"type": "string"},
                "price_analysis": {"type": "string"},
                "risk_analysis": {"type": "string"},
                "summary": {"type": "string"}
            },
            "required": [
                "trend",
                "price_analysis",
                "risk_analysis",
                "summary"
            ],
            "additionalProperties": False
        }

        response = client.responses.create(
            model=model,
            input=prompt,
            text={
                "format": {
                    "type": "json_schema",
                    "name": "stock_analysis",
                    "strict": True,
                    "schema": schema
                }
            }
        )

        result = StockAnalysis.model_validate_json(
            response.output_text
        )

        return result.model_dump()
