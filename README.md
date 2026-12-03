# AI 智慧股票分析系統

## 一、專案介紹

本專案使用 Python 開發，提供台灣上市股票歷史資料查詢、股價圖表與 AI 分析功能。

使用者輸入股票代號後，系統會透過 yfinance 取得歷史股價資料，並使用不同 AI 模型分析股票趨勢、價格變化及可能風險。

本專案採用模組化 AI Provider 架構，能夠切換不同 AI 模型，並比較各模型的執行效能與輸出格式。

本系統僅供學習與歷史資料分析，不構成投資建議。

## 二、功能特色

- 查詢台灣上市股票歷史資料
- 顯示近期收盤價與價格變化
- 使用 Matplotlib 繪製股價及成交量圖表
- 使用 AI 模型分析股票趨勢
- 支援 Gemini、Groq、OpenAI 及 Mock Provider
- 使用 Structured Output 整理 AI 分析結果
- 支援 Streaming 技術測試
- 將 AI 分析結果儲存為 JSON
- 比較不同 AI 模型的執行時間與輸出格式
- 使用 pytest 進行自動化測試
- 使用 GitHub Actions 自動部署 GitHub Pages
- 使用 GitHub Pages 展示專案成果

## 三、使用技術

- Python
- yfinance
- Pandas
- Matplotlib
- Google Gemini API
- Groq API
- OpenAI API
- Pydantic
- pytest
- uv
- HTML
- CSS
- JavaScript
- GitHub Actions
- GitHub Pages

## 四、系統架構

本專案使用 AI Provider 架構，將 AI 分析功能與各模型的 API 呼叫分開。

目前支援以下 Provider：

| Provider | 功能 |
|---|---|
| GeminiProvider | 使用 Google Gemini 進行分析 |
| GroqProvider | 使用 Groq 進行分析 |
| OpenAIProvider | 使用 OpenAI 進行分析 |
| MockProvider | 使用模擬資料進行本機測試 |

可透過 `.env` 中的 `AI_PROVIDER` 設定切換使用的模型。

## 五、如何執行

### 環境需求

- Python 3.14 或相容版本
- uv 套件管理工具

### 安裝與設定

1. 安裝 Python 與 uv。
2. 在專案根目錄建立 `.env` 檔案。
3. 依照要使用的 Provider 設定環境變數。

例如，使用 Groq：

```env
AI_PROVIDER=groq
GROQ_API_KEY=你的_API_KEY
GROQ_MODEL=openai/gpt-oss-20b
```

4. 開啟終端機，輸入以下指令安裝套件：

```bash
uv sync
```

5. 執行 Python 程式：

```bash
uv run main.py
```

6. 輸入台灣上市股票代號，例如 `2330`。
7. 等待系統取得歷史股價資料並進行 AI 分析。

注意：
- 使用不同 Provider 時，需設定對應的環境變數與模型名稱。
- Mock Provider 可用於不連接外部 AI API 的本機測試。
- 外部 AI API 可能受到服務負載或使用額度限制。
- 請勿將 `.env` 或 API Key 上傳至 GitHub。

## 六、自動化測試

本專案使用 pytest 進行自動化測試。

執行測試：

```bash
uv run pytest -v
```

測試內容包含：

- AI Provider 介面測試
- AI 分析資料格式測試
- Groq Provider 測試
- OpenAI Provider 測試
- 股票代號格式測試

## 七、AI 模型效能比較

本專案提供 AI Benchmark 功能，用於比較不同 AI Provider 的執行結果。

比較項目包含：

- 模型執行狀態
- 執行時間
- 輸出格式是否正確

比較結果儲存於 `docs/benchmark.json`，並可於 GitHub Pages 網站查看。

模型比較結果會受到 API 可用性、網路狀況及服務負載影響。

## 八、執行結果

系統可以顯示：

- 股票歷史資料
- 股價與成交量圖表
- AI 分析結果
- 不同 AI 模型的效能比較

AI 分析結果儲存於 `docs/analysis.json`，網站會讀取 JSON 檔案展示分析內容。

GitHub Pages：

https://xiongbear0913.github.io/AI-Stock-Analysis/

GitHub Repository：

https://github.com/xiongbear0913/AI-Stock-Analysis

## 九、注意事項

- 股票資料可能有延遲或缺漏。
- AI 分析結果可能存在誤差，應自行檢查。
- 外部 AI API 可能因服務負載或使用額度限制而無法使用。
- 請勿將 `.env` 或 API Key 上傳至 GitHub。
- 本系統僅供學習與歷史資料分析，不構成投資建議。