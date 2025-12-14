from enum import Enum
from typing import Any, List, Optional, Type, TypeVar, Union, Dict

from pydantic import BaseModel, Field


class MemberRole(str, Enum):
    admin = "admin"
    member = "member"


class AnalysisTaskStatus(str, Enum):
    active = "active"
    suspended = "suspended"


class AnalysisTaskExecutionStatus(str, Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"
    cancelled = "cancelled"


class SignalAction(str, Enum):
    buy = "buy"
    sell = "sell"
    hold = "hold"
    strong_buy = "strong_buy"
    strong_sell = "strong_sell"


class TickerSignal(BaseModel):
    ticker: str = Field(default="", max_length=255)
    signal: SignalAction = Field(default=SignalAction.hold)
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)  # 0-1 confidence score
    target_price: Optional[float] = Field(default=None)
    current_price: Optional[float] = Field(default=None)
    quantity: Optional[int] = Field(default=None)
    reasoning: Optional[str] = Field(default="")


class ProjectMember(BaseModel):
    project_id: str
    user_id: str
    role: MemberRole = Field(default=MemberRole.member)


class ProjectInvite(BaseModel):
    project_id: str
    role: MemberRole = Field(default=MemberRole.member)
    token: str = Field(default="", max_length=255)
    expires_at: int = Field(default=0)


class User(BaseModel):
    name: str = Field(default="", max_length=255)
    avatar: str = Field(default="", max_length=1048576)  # 1MB for base64 avatar
    email: str = Field(default="", max_length=255)
    phone: str = Field(default="", max_length=50)
    bio: str = Field(default="", max_length=500)
    first_name: str = Field(default="", max_length=100)
    last_name: str = Field(default="", max_length=100)
    country: str = Field(default="", max_length=100)
    city_state: str = Field(default="", max_length=200)
    postal_code: str = Field(default="", max_length=20)
    facebook_url: str = Field(default="", max_length=500)
    twitter_url: str = Field(default="", max_length=500)
    linkedin_url: str = Field(default="", max_length=500)
    instagram_url: str = Field(default="", max_length=500)


class Project(BaseModel):
    name: str = Field(default="", max_length=255)
    description: str = Field(default="")


class ProviderConfig(BaseModel):
    name: str = Field(default="", max_length=255)
    base_url: str = Field(default="", max_length=512)
    api_key: str = Field(default="", max_length=255)
    default_model: str = Field(default="", max_length=255)
    status: str = Field(default="active", max_length=63)


class WatchStock(BaseModel):
    symbol: str = Field(default="", max_length=255)
    name: str = Field(default="", max_length=255)
    project_id: Optional[str] = None
    user_id: Optional[str] = None


class AnalysisTask(BaseModel):
    task_type: str = Field(default="cron")
    cron: Optional[str] = Field(default="")
    tickers: List[str] = Field()
    portfolio_id: str = Field(default="")
    provider_id: str = Field(default="")
    model_name: str = Field(default="")
    prompt: Optional[str] = Field(default="")
    status: Optional[AnalysisTaskStatus] = Field(default=AnalysisTaskStatus.suspended)
    agent_ids: List[str] = Field()
    project_id: Optional[str] = None


class AnalysisTaskExecution(BaseModel):
    task_id: Optional[str] = Field(default="")
    tickers: List[str] = Field()
    portfolio_id: str = Field(default="")
    portfolio: Optional[dict] = Field(default_factory=dict)
    provider_id: str = Field(default="")
    model_name: str = Field(default="")
    prompt: Optional[str] = Field(default="")
    status: Optional[AnalysisTaskExecutionStatus] = Field(
        default=AnalysisTaskExecutionStatus.pending
    )
    context: Optional[dict] = Field(default_factory=dict)
    decision: Optional[dict] = Field(default_factory=dict)
    signals: List[TickerSignal] = Field(default_factory=list)  # Structured trading signals
    agent_ids: List[str] = Field()
    project_id: Optional[str] = None
    data_source_ids: List[str] = Field(default_factory=list)  # IDs of the data sources to use for MCP tools


class FavorTicker(BaseModel):
    ticker: str = Field(default="", max_length=255)
    portfolio: str = Field(default="")
    model_name: str = Field(default="")
    model_provider: str = Field(default="")
    decision: dict = Field(default_factory=dict)
    order_action: str = Field(default="")
    order_quanlity: str = Field(default="")
    order_result: str = Field(default="")
    project_id: Optional[str] = None


class RealizedGain(BaseModel):
    """Realized gain model for tracking gains by ticker"""
    ticker: str = Field(default="", description="Ticker symbol")
    long: float = Field(default=0.0, description="Realized gains from long positions")
    short: float = Field(default=0.0, description="Realized gains from short positions")


class PortfolioPosition(BaseModel):
    """Portfolio position model for tracking long/short positions"""
    ticker: str = Field(default="", description="Ticker symbol")
    long: int = Field(default=0, description="Number of shares held long")
    short: int = Field(default=0, description="Number of shares held short")
    long_cost_basis: float = Field(default=0.0, description="Average cost basis for long positions")
    short_cost_basis: float = Field(default=0.0, description="Average price at which shares were sold short")
    short_margin_used: float = Field(default=0.0, description="Dollars of margin used for this ticker's short positions")


class Portfolio(BaseModel):
    name: str = Field(default="", max_length=255, description="Portfolio name")
    description: Optional[str] = Field(default="", description="Portfolio description")
    cash: float = Field(default=0.0, description="Cash balance")
    margin_requirement: float = Field(default=0.5, description="Margin requirement")
    margin_used: float = Field(default=0.0, description="Total margin used")
    positions: Optional[List[PortfolioPosition]] = Field(default_factory=list, description="Portfolio positions")
    realized_gains: Optional[List[RealizedGain]] = Field(default_factory=list, description="Realized gains by ticker")
    status: str = Field(default="active", description="Portfolio status: active, paused, closed")
    project_id: Optional[str] = None


class Agent(BaseModel):
    name: str = Field(default="", max_length=255)
    description: str = Field(default="")
    prompt: str = Field(default="")
    project_id: Optional[str] = None


class DataSource(BaseModel):
    project_id: str = Field(default="", max_length=64)
    name: str = Field(default="", max_length=255)
    type: str = Field(default="api", max_length=50)  # api, database, file, webhook
    description: str = Field(default="", max_length=500)
    config: dict = Field(default_factory=dict)  # Connection config (url, credentials, etc.)
    swagger_json: dict = Field(default_factory=dict)  # API documentation/schema
    extra_headers: dict = Field(default_factory=dict)  # Additional HTTP headers
    is_active: bool = Field(default=True)  # Status of the data source


class Strategy(BaseModel):
    name: str = Field(default="", max_length=255)
    description: str = Field(default="")
    strategy: str = Field(default="")
    risk_tolerance: str = Field(default="medium", max_length=20)
    is_active: bool = Field(default=True)
    config: dict = Field(default_factory=dict)
    project_id: Optional[str] = None
    user_id: Optional[str] = None
