
import time
import json
import os

from dotenv import load_dotenv

from ai_provider import StockAnalysis
from gemini_provider import GeminiProvider
from openai_provider import OpenAIProvider
from groq_provider import GroqProvider

load_dotenv(override=True)


def benchmark_provider(provider, prompt, provider_name):
    """測試 AI 模型執行時間、成功狀態及輸出格式"""

    start_time = time.perf_counter()

    try:
        result = provider.analyze(prompt)

        elapsed_time = time.perf_counter() - start_time

        StockAnalysis.model_validate(result)

        return {
            "provider": provider_name,
            "success": True,
            "elapsed_seconds": round(elapsed_time, 3),
            "format_valid": True,
            "status": "成功",
            "error": None
        }

    except Exception as e:
        elapsed_time = time.perf_counter() - start_time

        return {
            "provider": provider_name,
            "success": False,
            "elapsed_seconds": round(elapsed_time, 3),
            "format_valid": False,
            "status": "失敗",
            "error": str(e)
        }


def save_benchmark_report(results):
    """儲存模型比較報告"""

    os.makedirs("docs", exist_ok=True)

    with open(
        "docs/benchmark.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            results,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\n模型效能比較報告已儲存至 docs/benchmark.json")


def print_benchmark_report(results):
    """顯示模型比較結果"""

    print("\n========== AI 模型效能比較 ==========")

    for result in results:
        print("模型：", result["provider"])
        print("狀態：", result["status"])
        print("執行成功：", result["success"])
        print("執行時間：", result["elapsed_seconds"], "秒")
        print("格式正確：", result["format_valid"])

        if result["error"]:
            print("錯誤訊息：", result["error"])

        print("--------------------------------")


def run_benchmark():
    """比較 Gemini、OpenAI 與 Groq"""

    prompt = """
你是一位股票資料分析助理。

以下是測試用的股票歷史資料：
日期：2026-11-27，收盤價：2200，成交量：100000
日期：2026-11-30，收盤價：2250，成交量：120000
日期：2026-12-01，收盤價：2280，成交量：110000

請根據資料分析趨勢、價格變化、風險與綜合摘要。

只能根據提供的資料分析，不可保證未來股價。
請回傳以下四個欄位：
trend、price_analysis、risk_analysis、summary。
"""

    providers = [
        (
            "Gemini",
            GeminiProvider,
            "GEMINI_API_KEY"
        ),
        (
            "OpenAI",
            OpenAIProvider,
            "OPENAI_API_KEY"
        ),
        (
            "Groq",
            GroqProvider,
            "GROQ_API_KEY"
        )
    ]

    results = []

    for name, provider_class, key_name in providers:

        print(f"\n準備測試 {name}...")

        # 檢查 Groq 模型名稱
        if name == "Groq" and not os.getenv("GROQ_MODEL"):
            print("Groq 沒有設定模型名稱，跳過測試。")

            results.append({
                "provider": name,
                "success": False,
                "elapsed_seconds": 0,
                "format_valid": False,
                "status": "未設定模型名稱",
                "error": "找不到 GROQ_MODEL"
            })

            continue

        # 檢查 API Key
        api_key = os.getenv(key_name)

        if not api_key:
            print(f"{name} 沒有設定 API Key，跳過測試。")

            results.append({
                "provider": name,
                "success": False,
                "elapsed_seconds": 0,
                "format_valid": False,
                "status": "未設定 API Key",
                "error": f"找不到 {key_name}"
            })

            continue

        print(f"開始測試 {name}...")

        provider = provider_class()

        result = benchmark_provider(
            provider,
            prompt,
            name
        )

        results.append(result)

    print_benchmark_report(results)
    save_benchmark_report(results)


if __name__ == "__main__":
    run_benchmark()
