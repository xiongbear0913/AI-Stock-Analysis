
import os
import time
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field
from google.genai import types

# 讀取環境變數
load_dotenv()


# 定義 AI 分析報告格式
class StockAnalysis(BaseModel):
    trend: str = Field(description="近期股價趨勢分析")
    price_analysis: str = Field(description="近期價格變化分析")
    risk_analysis: str = Field(description="可能的市場風險")
    summary: str = Field(description="股票綜合摘要")


def analyze_stock(stock_id, data):

    # 取得 API 金鑰
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("找不到 Gemini API 金鑰，請檢查 .env 檔案。")
        return None

    # 建立 Gemini 客戶端
    client = genai.Client(api_key=api_key)

    # 整理最近十筆股票資料
    recent_data = data.tail(10)[
        ["Open", "High", "Low", "Close", "Volume"]
    ].round(2).to_string()

    # 建立分析提示詞
    prompt = f"""
    你是一位股票資料分析助理。

    請根據以下真實歷史資料，
    分析台灣股票 {stock_id}。

    最近十筆股票資料：
    {recent_data}

    請注意：
    1. 只能根據提供的資料進行分析。
    2. 不可以編造股價或市場消息。
    3. 說明近期價格變化。
    4. 提醒使用者可能的投資風險。
    5. 不可以保證未來股價漲跌。
    6. 如果資料不足，請明確說明。
    """

    print("\n========== Gemini AI 股票分析 ==========")

    # 最多嘗試三次
    max_attempts = 3
    full_response = ""

    for attempt in range(max_attempts):

        try:
            print(f"\nAI 正在分析，第 {attempt + 1} 次嘗試...")

            # 使用 Structured Output + Streaming
            response_stream = client.models.generate_content_stream(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=StockAnalysis.model_json_schema()
                )
            )

            # 接收串流內容
            full_response = ""

            for chunk in response_stream:
                if chunk.text:
                    full_response += chunk.text

            # 確認是否收到完整內容
            if not full_response.strip():
                raise ValueError("Gemini 沒有回傳分析內容")

            # 成功取得完整回應就離開重試迴圈
            break

        except Exception as e:

            error_message = str(e).upper()

            # 判斷是否為暫時性服務錯誤
            temporary_error = (
                "503" in error_message
                or "429" in error_message
                or "UNAVAILABLE" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            )

            if temporary_error and attempt < max_attempts - 1:

                wait_time = 10 * (2 ** attempt)

                print(f"Gemini 暫時無法使用：{e}")
                print(f"等待 {wait_time} 秒後重新嘗試...")

                time.sleep(wait_time)

            else:
                print("\nGemini AI 分析發生錯誤：", e)
                return None

    # 顯示完整串流輸出
    print("\n========== AI 串流輸出 ==========")
    print(full_response)

    try:
        # 驗證 AI 是否符合指定格式
        result = StockAnalysis.model_validate_json(full_response)

        print("\n========== AI 分析報告 ==========")

        print("\n【股價趨勢】")
        print(result.trend)

        print("\n【價格分析】")
        print(result.price_analysis)

        print("\n【風險分析】")
        print(result.risk_analysis)

        print("\n【綜合摘要】")
        print(result.summary)

        return result.model_dump()

    except Exception as e:
        print("\nAI 分析資料格式驗證失敗：", e)
        return None
