
import os
import json
from datetime import datetime

import yfinance as yf
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from ai_analysis import analyze_stock
from stock_utils import is_valid_stock_id


def plot_stock_chart(data, stock_id):
    """繪製股票價格與成交量圖表"""

    plt.rcParams["font.sans-serif"] = [
        "Microsoft JhengHei",
        "Arial"
    ]
    plt.rcParams["axes.unicode_minus"] = False

    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(12, 8),
        sharex=True,
        gridspec_kw={"height_ratios": [3, 1]}
    )

    # 收盤價走勢
    ax1.plot(
        data.index,
        data["Close"],
        label="每日收盤價",
        linewidth=2
    )

    ax1.set_title(
        f"{stock_id} 股票價格走勢圖",
        fontsize=16
    )
    ax1.set_ylabel("價格（元）")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 成交量
    ax2.bar(
        data.index,
        data["Volume"],
        label="每日成交量"
    )

    ax2.set_ylabel("成交量")
    ax2.set_xlabel("日期")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    ax2.xaxis.set_major_formatter(
        mdates.DateFormatter("%Y-%m-%d")
    )

    fig.autofmt_xdate()
    plt.tight_layout()
    plt.show()


def get_stock_data(stock_id):
    """取得台灣上市股票歷史資料"""

    ticker = stock_id + ".TW"

    print("\n正在查詢股票資料，請稍候...")

    try:
        stock = yf.Ticker(ticker)

        data = stock.history(
            period="3mo",
            interval="1d",
            auto_adjust=False
        )

        if data.empty:
            print("查無股票資料，請確認股票代號。")
            return

        # 移除無效資料
        required_columns = [
            "Open",
            "High",
            "Low",
            "Close",
            "Volume"
        ]

        data = data.dropna(
            subset=required_columns
        )

        if len(data) < 2:
            print("有效股票資料不足，無法進行分析。")
            return

        # 最近收盤價
        latest = data.iloc[-1]
        previous = data.iloc[-2]

        latest_close = latest["Close"]
        previous_close = previous["Close"]

        print("\n========== 股票查詢結果 ==========")
        print(f"股票代號：{stock_id}")
        print(f"股票名稱：{stock_id}（台灣上市股票）")
        print(
            f"資料日期：{data.index[-1].strftime('%Y-%m-%d')}"
        )
        print(f"最近收盤價：{latest_close:.2f} 元")

        change = latest_close - previous_close

        if previous_close != 0:
            change_percent = change / previous_close * 100
        else:
            change_percent = 0

        print(f"前一筆收盤價：{previous_close:.2f} 元")
        print(f"漲跌金額：{change:+.2f} 元")
        print(f"漲跌幅：{change_percent:+.2f}%")

        print(
            f"三個月最高價：{data['High'].max():.2f} 元"
        )
        print(
            f"三個月最低價：{data['Low'].min():.2f} 元"
        )

        print("\n========== 最近五筆歷史資料 ==========")

        print(
            data[required_columns]
            .tail(5)
            .round(2)
            .to_string()
        )

        print("\n股票資料查詢完成！")

        # 執行 AI 分析
        print("\n正在進行 AI 股票分析...")

        analysis_result = analyze_stock(
            stock_id,
            data
        )

        # 儲存真正成功的 AI 分析結果
        if analysis_result:

            os.makedirs("docs", exist_ok=True)

            provider_name = os.getenv(
                "AI_PROVIDER",
                "gemini"
            ).lower()

            output_data = {
                "stock_id": stock_id,
                "provider": provider_name,
                "generated_at": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "analysis": analysis_result
            }

            with open(
                "docs/analysis.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    output_data,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            print(
                "\nAI 分析結果已儲存至 docs/analysis.json"
            )

        else:
            print("\nAI 分析未成功。")
            print("沒有更新 docs/analysis.json。")
            print("網站可能仍顯示先前儲存的分析結果，請留意日期。")

        # 繪製股價圖表
        plot_stock_chart(data, stock_id)

    except Exception as e:
        print("\n查詢過程發生錯誤：", e)


def main():

    print("==============================")
    print("       AI 智慧股票分析系統")
    print("==============================")

    print("目前支援：台灣上市股票")

    stock_id = input(
        "\n請輸入股票代號（例如 2330）："
    ).strip()

    if not is_valid_stock_id(stock_id):
        print(
            "股票代號格式不正確，請輸入 4 至 6 位數字。"
        )
        return

    get_stock_data(stock_id)


if __name__ == "__main__":
    main()
