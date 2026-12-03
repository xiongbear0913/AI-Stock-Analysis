
import os
import json

from dotenv import load_dotenv
from groq import Groq

from ai_provider import AIProvider, StockAnalysis

# 讀取 .env 設定
load_dotenv(override=True)


class GroqProvider(AIProvider):
    """使用 Groq API 進行 AI 股票分析"""

    def analyze(self, prompt):

        # 取得 API 設定
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL")

        if not api_key:
            raise ValueError("找不到 GROQ_API_KEY")

        if not model:
            raise ValueError("找不到 GROQ_MODEL，請確認模型設定")

        # 建立 Groq 用戶端
        client = Groq(api_key=api_key)

        # 要求 AI 使用指定 JSON 格式
        system_prompt = """
你是一位台灣股票分析助手。

請使用繁體中文分析提供的股票歷史資料。

只能輸出 JSON，不可以加入 Markdown、程式碼區塊或其他說明文字。

必須包含以下四個欄位，欄位名稱不可更改：

{
    "trend": "近期股價趨勢分析",
    "price_analysis": "近期價格變化分析",
    "risk_analysis": "可能的市場風險",
    "summary": "股票綜合摘要"
}

注意：
1. 四個欄位都必須存在。
2. 每個欄位的內容都必須是字串。
3. 不可以使用 analysis 作為欄位名稱。
4. 不要編造沒有提供的股票資料。
5. 風險分析應說明歷史資料的限制。
"""

        # 呼叫 Groq 模型
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            response_format={"type": "json_object"}
        )

        # 取得 AI 回傳內容
        content = response.choices[0].message.content

        if not content:
            raise ValueError("Groq 沒有回傳分析內容")

        # 將 JSON 轉換成 Python 字典
        try:
            result = json.loads(content)
        except json.JSONDecodeError as e:
            raise ValueError(f"Groq 回傳的 JSON 格式錯誤：{e}")

        # 驗證四個必要欄位
        validated_result = StockAnalysis.model_validate(result)

        # 回傳符合統一格式的分析結果
        return validated_result.model_dump()
