from typing import TYPE_CHECKING, Dict, Optional

from motor.motor_asyncio import AsyncIOMotorCollection, AsyncIOMotorDatabase

from app.core.db import get_mongo_db

if TYPE_CHECKING:
    from app.models.base import MongoBaseModel


class DatabaseManager:
    """Database manager for automatic collection access"""

    _db: Optional[AsyncIOMotorDatabase] = None
    _collection_names: Dict[str, str] = {}

    @classmethod
    def get_db(cls) -> AsyncIOMotorDatabase:
        """Get database connection"""
        if cls._db is None:
            cls._db = get_mongo_db()
        return cls._db

    @classmethod
    def register_collection(cls, model_class_name: str, collection_name: str):
        """Register a model class with its collection name"""
        cls._collection_names[model_class_name] = collection_name

    @classmethod
    def get_collection(cls, model_class_name: str) -> AsyncIOMotorCollection:
        """Get collection for a model class"""
        db = cls.get_db()
        collection_name = cls.get_collection_name(model_class_name)
        return db[collection_name]

    @classmethod
    def get_collection_name(cls, model_class_name: str) -> str:
        """Get collection name for a model class"""
        collection_name = cls._collection_names.get(model_class_name)
        if collection_name is None:
            collection_name = model_class_name.lower()
            cls.register_collection(model_class_name, collection_name)
        return collection_name


def init_collections():
    """Initialize collection names for all models"""
    DatabaseManager.register_collection("UserStore", "user")
    DatabaseManager.register_collection("ProjectStore", "project")
    DatabaseManager.register_collection("ProjectMemberStore", "project_member")
    DatabaseManager.register_collection("PortfolioStore", "portfolio")
    DatabaseManager.register_collection("ProviderConfigStore", "provider_config")
    DatabaseManager.register_collection("WatchStockStore", "watch_stock")
    DatabaseManager.register_collection("AnalysisTaskStore", "analysis_task")
    DatabaseManager.register_collection(
        "AnalysisTaskExecutionStore", "analysis_task_execution"
    )
    DatabaseManager.register_collection("FavorTickerStore", "favor_ticker")
    DatabaseManager.register_collection("AgentStore", "agent")
    DatabaseManager.register_collection("DataSourceStore", "data_source")


init_collections()
