
from abc import ABC, abstractmethod
from pydantic import BaseModel, Field


class StockAnalysis(BaseModel):
    trend: str = Field(description="近期股價趨勢分析")
    price_analysis: str = Field(description="近期價格變化分析")
    risk_analysis: str = Field(description="可能的市場風險")
    summary: str = Field(description="股票綜合摘要")


class AIProvider(ABC):
    """所有 AI 模型共用的介面"""

    @abstractmethod
    def analyze(self, prompt):
        pass
