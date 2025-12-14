# schemes for api

from typing import List, Optional, Dict

from pydantic import BaseModel, Field

from app.models.mixins import TimestampMixin
from app.models.models import (
    Agent,
    AnalysisTask,
    AnalysisTaskExecution,
    FavorTicker,
    MemberRole,
    Portfolio,
    PortfolioPosition,
    RealizedGain,
    Project,
    ProjectInvite,
    ProjectMember,
    ProviderConfig,
    SignalAction,
    TickerSignal,
    User,
    WatchStock,
    DataSource,
    Strategy,
)


class WithId:
    id: str


class WithTimestamp(TimestampMixin): ...


# user
class UserPublic(User, WithId): ...


class UserCreate(User): ...


class UserUpdate(User): ...


# project
class ProjectMemberPublic(BaseModel):
    role: MemberRole
    user: UserPublic


class ProjectWithMemberPublic(Project, WithTimestamp, WithId):
    members: Optional[List[ProjectMemberPublic]]


class ProjectCreate(Project): ...


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class ProjectInviteCreate(BaseModel):
    role: MemberRole


class ProjectInvitePublic(BaseModel):
    invite_link: str
    expires_at: int


# provider config
class ProviderConfigPublic(ProviderConfig, WithId, WithTimestamp): ...


class ProviderConfig(BaseModel):
    name: str = Field(default="", max_length=255)
    base_url: str = Field(default="", max_length=512)
    api_key: str = Field(default="", max_length=255)
    default_model: str = Field(default="", max_length=255)
    status: str = Field(default="active", max_length=63)

class WatchStockPublic(WatchStock, WithId):
    price: float = Field(default=0.0)
    change: float = Field(default=0.0)


class WatchStockCreate(BaseModel):
    symbol: str = Field(..., max_length=255)
    name: str = Field(default="", max_length=255)


class FavorTickerPublic(FavorTicker, WithId): ...


# analysis task (configuration)
class AnalysisTaskPublic(AnalysisTask, WithId, WithTimestamp): ...


class AnalysisTaskCreate(AnalysisTask): ...


class AnalysisTaskUpdate(BaseModel):
    task_type: Optional[str] = None
    cron: Optional[str] = None
    tickers: Optional[List[str]] = None
    portfolio_id: Optional[str] = None
    provider_id: Optional[str] = None
    model_name: Optional[str] = None
    prompt: Optional[str] = None
    status: Optional[str] = None
    agent_ids: Optional[List[str]] = None


# analysis task execution
class AnalysisTaskExecutionPublic(AnalysisTaskExecution, WithId, WithTimestamp): ...


class AnalysisTaskExecutionCreate(BaseModel):
    task_id: Optional[str] = None
    tickers: List[str] = Field(default_factory=list)
    portfolio_id: str = Field(default="")
    provider_id: str = Field(default="")
    model_name: str = Field(default="")
    prompt: Optional[str] = None
    agent_ids: List[str] = Field(default_factory=list)
    data_source_ids: List[str] = Field(default_factory=list)  # IDs of the data sources to use for MCP tools


class AnalysisTaskExecutionUpdate(BaseModel):
    status: Optional[str] = None
    context: Optional[dict] = None
    decision: Optional[dict] = None
    portfolio: Optional[dict] = None
    signals: Optional[List[TickerSignal]] = None  # Use proper TickerSignal objects


# signal schemas
class TickerSignalPublic(TickerSignal, WithId, WithTimestamp): ...


class TickerSignalCreate(TickerSignal): ...


class TickerSignalUpdate(BaseModel):
    signal: Optional[str] = None
    confidence: Optional[float] = None
    target_price: Optional[float] = None
    current_price: Optional[float] = None
    quantity: Optional[int] = None
    reasoning: Optional[str] = None


# portfolio
class RealizedGainSchema(BaseModel):
    """Realized gain schema for tracking gains by ticker"""
    ticker: str = ""
    long: float = 0.0
    short: float = 0.0


class PortfolioPublic(Portfolio, WithId, WithTimestamp):
    positions: List[PortfolioPosition] = []
    realized_gains: List[RealizedGain] = []
    status: str = "active"


class PortfolioCreate(BaseModel):
    name: str
    description: Optional[str] = ""
    cash: float = 0.0
    margin_requirement: float = 0.5
    margin_used: float = 0.0
    positions: List[PortfolioPosition] = []
    realized_gains: List[RealizedGain] = []


class PortfolioUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    cash: Optional[float] = None
    margin_requirement: Optional[float] = None
    margin_used: Optional[float] = None
    positions: Optional[List[PortfolioPosition]] = None
    realized_gains: Optional[List[RealizedGain]] = None
    status: Optional[str] = None


# strategy
class StrategyPublic(BaseModel):
    id: str
    project_id: str
    user_id: str
    name: str
    description: str
    config: dict
    is_active: bool
    created_at: str
    updated_at: str


class StrategyCreate(BaseModel):
    name: str
    description: str
    config: dict
    is_active: bool = True


class StrategyUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    config: Optional[dict] = None
    is_active: Optional[bool] = None


# agent


class AgentPublic(Agent, WithId, WithTimestamp): ...


class AgentCreate(Agent): ...


class AgentUpdate(Agent): ...


# data source


class DataSourcePublic(DataSource, WithId, WithTimestamp): ...


class DataSourceCreate(DataSource): ...


class DataSourceUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None
    config: Optional[dict] = None
    swagger_json: Optional[dict] = None
    extra_headers: Optional[dict] = None
    is_active: Optional[bool] = None
