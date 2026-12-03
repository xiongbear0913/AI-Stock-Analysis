
import os
from dotenv import load_dotenv

from gemini_provider import GeminiProvider
from openai_provider import OpenAIProvider
from groq_provider import GroqProvider
from mock_provider import MockProvider
from ai_provider import StockAnalysis

load_dotenv(override=True)


def analyze_stock(stock_id, data):

    try:
        # 確認股票資料是否足夠
        if data is None or data.empty:
            raise ValueError("沒有可供分析的股票資料")

        required_columns = [
            "Open",
            "High",
            "Low",
            "Close",
            "Volume"
        ]

        for column in required_columns:
            if column not in data.columns:
                raise ValueError(f"缺少股票資料欄位：{column}")

        recent_data = (
            data.tail(10)[required_columns]
            .dropna()
            .round(2)
            .to_string()
        )

        if not recent_data.strip():
            raise ValueError("股票資料不足，無法進行分析")

        # 建立 AI 分析提示詞
        prompt = f"""
請分析台灣股票 {stock_id} 的歷史資料。

以下是最近十筆真實股票資料：

{recent_data}

請使用繁體中文分析。

請嚴格按照以下 JSON 格式回傳：

{{
    "trend": "近期股價趨勢分析",
    "price_analysis": "近期價格變化分析",
    "risk_analysis": "可能的市場風險",
    "summary": "股票綜合摘要"
}}

重要規定：
1. 必須包含 trend 欄位。
2. 必須包含 price_analysis 欄位。
3. 必須包含 risk_analysis 欄位。
4. 必須包含 summary 欄位。
5. 四個欄位的值都必須是字串。
6. 不可以使用 analysis 作為欄位名稱。
7. 不可以編造沒有提供的股價或市場消息。
8. 不可以保證未來股價漲跌。
9. 只能輸出 JSON，不要加入 Markdown。
"""

        # 選擇 AI 模型
        provider_name = os.getenv(
            "AI_PROVIDER",
            "gemini"
        ).strip().lower()

        if provider_name == "gemini":
            provider = GeminiProvider()

        elif provider_name == "openai":
            provider = OpenAIProvider()

        elif provider_name == "groq":
            provider = GroqProvider()

        elif provider_name == "mock":
            provider = MockProvider()

        else:
            raise ValueError(
                f"不支援的 AI 模型：{provider_name}"
            )

        print(f"\n目前使用的 AI 模型：{provider_name}")

        # 執行 AI 分析
        result = provider.analyze(prompt)

        # 驗證 AI 回傳格式
        validated_result = StockAnalysis.model_validate(result)

        result = validated_result.model_dump()

        # 顯示分析報告
        print("\n========== AI 分析報告 ==========")
        print("股價趨勢：", result["trend"])
        print("價格分析：", result["price_analysis"])
        print("風險分析：", result["risk_analysis"])
        print("綜合摘要：", result["summary"])

        return result

    except Exception as e:
        print(f"\nAI 分析失敗：{e}")
        return None
