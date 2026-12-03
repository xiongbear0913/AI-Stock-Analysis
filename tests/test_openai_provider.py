
import json
from types import SimpleNamespace

import pytest
import openai_provider
from openai_provider import OpenAIProvider


def test_openai_provider_without_api_key(monkeypatch):
    """沒有 API Key 時，應該回報錯誤，不呼叫 API。"""

    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    provider = OpenAIProvider()

    with pytest.raises(ValueError, match="找不到 OPENAI_API_KEY"):
        provider.analyze("測試股票分析")


def test_openai_provider_with_mock_response(monkeypatch):
    """使用假回應測試 JSON 解析，不連接 OpenAI API。"""

    fake_result = {
        "trend": "測試趨勢",
        "price_analysis": "測試價格分析",
        "risk_analysis": "測試風險分析",
        "summary": "測試綜合摘要"
    }

    class FakeResponses:
        def create(self, **kwargs):
            return SimpleNamespace(
                output_text=json.dumps(fake_result)
            )

    class FakeOpenAI:
        def __init__(self, api_key):
            self.responses = FakeResponses()

    monkeypatch.setenv("OPENAI_API_KEY", "fake-test-key")
    monkeypatch.setattr(openai_provider, "OpenAI", FakeOpenAI)

    provider = OpenAIProvider()
    result = provider.analyze("測試股票分析")

    assert result == fake_result
    assert result["trend"] == "測試趨勢"
    assert result["summary"] == "測試綜合摘要"
