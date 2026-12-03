
import json
from types import SimpleNamespace

import pytest
import groq_provider
from groq_provider import GroqProvider


def test_groq_provider_without_api_key(monkeypatch):
    """沒有 API Key 時，應正確回報錯誤。"""

    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    provider = GroqProvider()

    with pytest.raises(ValueError, match="找不到 GROQ_API_KEY"):
        provider.analyze("測試股票分析")


def test_groq_provider_with_mock_response(monkeypatch):
    """使用假回應測試 Groq JSON 解析，不連接 API。"""

    fake_result = {
        "trend": "測試股價趨勢",
        "price_analysis": "測試價格分析",
        "risk_analysis": "測試風險分析",
        "summary": "測試綜合摘要"
    }

    class FakeCompletions:
        def create(self, **kwargs):
            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(
                            content=json.dumps(fake_result)
                        )
                    )
                ]
            )

    class FakeChat:
        completions = FakeCompletions()

    class FakeGroq:
        def __init__(self, api_key):
            self.chat = FakeChat()

    monkeypatch.setenv("GROQ_API_KEY", "fake-test-key")
    monkeypatch.setenv("GROQ_MODEL", "fake-test-model")
    monkeypatch.setattr(groq_provider, "Groq", FakeGroq)

    provider = GroqProvider()
    result = provider.analyze("測試股票分析")

    assert result == fake_result
    assert result["trend"] == "測試股價趨勢"
    assert result["summary"] == "測試綜合摘要"
