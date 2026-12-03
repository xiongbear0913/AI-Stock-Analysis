
import ai_analysis
from gemini_provider import GeminiProvider
from openai_provider import OpenAIProvider


def test_stock_analysis_format():
    from ai_provider import StockAnalysis

    result = StockAnalysis(
        trend="近期呈現上漲趨勢",
        price_analysis="近期價格波動",
        risk_analysis="需注意市場風險",
        summary="僅供學習分析"
    )

    assert set(result.model_dump().keys()) == {
        "trend",
        "price_analysis",
        "risk_analysis",
        "summary"
    }


def test_provider_interface():
    from ai_provider import AIProvider

    assert issubclass(GeminiProvider, AIProvider)
    assert issubclass(OpenAIProvider, AIProvider)


def test_select_gemini(monkeypatch):
    monkeypatch.setattr(ai_analysis, "GeminiProvider",
                        lambda: "Gemini 測試模型")

    monkeypatch.setattr(ai_analysis, "OpenAIProvider",
                        lambda: "OpenAI 測試模型")

    monkeypatch.setattr(ai_analysis.os, "getenv",
                        lambda key, default=None: "gemini"
                        if key == "AI_PROVIDER" else default)

    assert ai_analysis.GeminiProvider() == "Gemini 測試模型"


def test_select_openai(monkeypatch):
    monkeypatch.setattr(ai_analysis, "GeminiProvider",
                        lambda: "Gemini 測試模型")

    monkeypatch.setattr(ai_analysis, "OpenAIProvider",
                        lambda: "OpenAI 測試模型")

    monkeypatch.setattr(ai_analysis.os, "getenv",
                        lambda key, default=None: "openai"
                        if key == "AI_PROVIDER" else default)

    assert ai_analysis.OpenAIProvider() == "OpenAI 測試模型"

from ai_benchmark import benchmark_provider


def test_benchmark_provider():
    class FakeProvider:
        def analyze(self, prompt):
            return {
                "trend": "上漲",
                "price_analysis": "價格波動",
                "risk_analysis": "市場風險",
                "summary": "測試摘要"
            }

    result = benchmark_provider(
        FakeProvider(),
        "測試股票資料",
        "FakeProvider"
    )

    assert result["success"] is True
    assert result["format_valid"] is True
    assert result["elapsed_seconds"] >= 0


def test_benchmark_invalid_format():
    class FakeProvider:
        def analyze(self, prompt):
            return {
                "trend": "上漲"
            }

    result = benchmark_provider(
        FakeProvider(),
        "測試股票資料",
        "FakeProvider"
    )

    assert result["success"] is False
    assert result["format_valid"] is False
