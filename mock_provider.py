
from ai_provider import AIProvider, StockAnalysis


class MockProvider(AIProvider):
    """本機測試用 AI，不會呼叫任何 API。"""

    def analyze(self, prompt):
        result = {
            "trend": "本機測試：近期股價呈現波動。",
            "price_analysis": "本機測試：可觀察收盤價與成交量變化。",
            "risk_analysis": "本機測試：股價可能受到市場環境影響。",
            "summary": "這是本機模擬結果，不是真實 AI 分析。"
        }

        return StockAnalysis.model_validate(result).model_dump()
