"""
MongoDB collection models - models that are directly mapped to MongoDB collections
"""

from app.models.base import MongoBaseModel
from app.models.models import (
    AnalysisTask,
    AnalysisTaskExecution,
    FavorTicker,
    Portfolio,
    Project,
    ProjectInvite,
    ProjectMember,
    ProviderConfig,
    User,
    WatchStock,
    DataSource,
    Agent,
    Strategy,
)


class ProjectInviteStore(ProjectInvite, MongoBaseModel): ...


class ProjectMemberStore(ProjectMember, MongoBaseModel): ...


class UserStore(User, MongoBaseModel): ...


class ProjectStore(Project, MongoBaseModel): ...


class ProviderConfigStore(ProviderConfig, MongoBaseModel): ...


class WatchStockStore(WatchStock, MongoBaseModel): ...


class AnalysisTaskStore(AnalysisTask, MongoBaseModel): ...


class AnalysisTaskExecutionStore(AnalysisTaskExecution, MongoBaseModel): ...


class FavorTickerStore(FavorTicker, MongoBaseModel): ...


class PortfolioStore(Portfolio, MongoBaseModel): ...


class AgentStore(Agent, MongoBaseModel): ...


class DataSourceStore(DataSource, MongoBaseModel): ...


class StrategyStore(Strategy, MongoBaseModel): ...
