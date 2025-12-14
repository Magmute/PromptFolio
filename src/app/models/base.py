import time
from datetime import datetime
from typing import Any, List, Optional, Type, TypeVar, Union

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection
from pydantic import BaseModel, Field

from app.core.db_manager import DatabaseManager
from app.models.mixins import IdMixin, OperatorMixin, TimestampMixin
from app.utils.logger import MongoLogger

T = TypeVar("T", bound="MongoBaseModel")


class Pager(BaseModel):
    page: Optional[int] = 1
    page_size: Optional[int] = 10
    total_count: Optional[int] = 0
    total_page: Optional[int] = 0

    def skip(self):
        return (self.page - 1) * self.page_size

    def limit(self):
        return self.page_size


class Sorter(BaseModel):
    order_by: Optional[str] = "_id"
    sort: Optional[str] = "desc"  # or "asc"

    def to_mongo(self):
        return [(self.order_by, -1 if self.sort == "desc" else 1)]


class MongoBaseModel(IdMixin, OperatorMixin, TimestampMixin, BaseModel):

    # def model_dump(self, *args, **kwargs):
    #     d = super().model_dump(*args, **kwargs)
    #     if self._id:
    #         d["_id"] = self._id
    #     return d

    @classmethod
    def _get_collection(cls) -> AsyncIOMotorCollection:
        """Get collection for this model class"""
        return DatabaseManager.get_collection(cls.__name__)

    @classmethod
    def _get_collection_name(cls) -> str:
        """Get collection name for this model class"""
        return DatabaseManager.get_collection_name(cls.__name__)

    @classmethod
    async def create(cls: Type[T], data: dict) -> T:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            now = datetime.utcnow()
            data.setdefault("created_at", now)
            data.setdefault("updated_at", now)

            # Log the insert operation
            MongoLogger.log_operation(
                operation="INSERT", collection=collection_name, insert_data=data
            )

            result = await collection.insert_one(data)
            data["_id"] = result.inserted_id

            execution_time = time.time() - start_time
            MongoLogger.log_insert(
                collection=collection_name,
                insert_data=data,
                inserted_id=str(result.inserted_id),
                execution_time=execution_time,
            )

            return cls(**data)
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="INSERT", collection=collection_name, error=str(e)
            )
            raise

    @classmethod
    async def delete(cls, filter: dict) -> int:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            # Log the delete operation
            MongoLogger.log_operation(
                operation="DELETE", collection=collection_name, filter_query=filter
            )

            result = await collection.delete_many(filter)

            execution_time = time.time() - start_time
            MongoLogger.log_delete(
                collection=collection_name,
                filter_query=filter,
                deleted_count=result.deleted_count,
                execution_time=execution_time,
            )

            return result.deleted_count
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="DELETE",
                collection=collection_name,
                error=str(e),
                filter_query=filter,
            )
            raise

    @classmethod
    async def get_all(
        cls: Type[T],
        filter: Optional[dict] = None,
        pager: Optional[Pager] = None,
        sorter: Optional[Sorter] = None,
    ) -> List[T]:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            filter = filter or {}

            # Log the query operation
            MongoLogger.log_operation(
                operation="QUERY", collection=collection_name, filter_query=filter
            )

            cursor = collection.find(filter)
            if sorter:
                cursor = cursor.sort(sorter.to_mongo())
            if pager:
                cursor = cursor.skip(pager.skip()).limit(pager.limit())

            items = []
            async for doc in cursor:
                items.append(cls(**doc))

            execution_time = time.time() - start_time
            MongoLogger.log_query(
                collection=collection_name,
                filter_query=filter,
                result_count=len(items),
                execution_time=execution_time,
            )

            return items
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="QUERY",
                collection=collection_name,
                error=str(e),
                filter_query=filter or {},
            )
            raise

    @classmethod
    async def get_one(cls: Type[T], filter: dict = None) -> Optional[T]:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            filter = filter or {}

            # Log the query operation
            MongoLogger.log_operation(
                operation="QUERY", collection=collection_name, filter_query=filter
            )

            doc = await collection.find_one(filter)

            execution_time = time.time() - start_time
            MongoLogger.log_query(
                collection=collection_name,
                filter_query=filter,
                result_count=1 if doc else 0,
                execution_time=execution_time,
            )

            if doc:
                return cls(**doc)
            return None
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="QUERY",
                collection=collection_name,
                error=str(e),
                filter_query=filter or {},
            )
            raise

    @classmethod
    async def get_by_id(cls: Type[T], id: str) -> Optional[T]:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            object_id = ObjectId(id)
            filter = {"_id": object_id}

            # Log the query operation
            MongoLogger.log_operation(
                operation="QUERY", collection=collection_name, filter_query=filter
            )

            doc = await collection.find_one(filter)

            execution_time = time.time() - start_time
            MongoLogger.log_query(
                collection=collection_name,
                filter_query=filter,
                result_count=1 if doc else 0,
                execution_time=execution_time,
            )

            if doc:
                return cls(**doc)
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="QUERY",
                collection=collection_name,
                error=str(e),
                filter_query={"id": id},
            )
        return None

    @classmethod
    async def update_one(cls, filter: dict, update_data: dict) -> bool:
        start_time = time.time()
        collection = cls._get_collection()
        collection_name = cls._get_collection_name()

        try:
            # Log the update operation
            MongoLogger.log_operation(
                operation="UPDATE",
                collection=collection_name,
                filter_query=filter,
                update_data=update_data,
            )

            result = await collection.update_one(filter, {"$set": update_data})

            execution_time = time.time() - start_time
            MongoLogger.log_update(
                collection=collection_name,
                filter_query=filter,
                update_data=update_data,
                modified_count=result.modified_count,
                execution_time=execution_time,
            )

            return result.modified_count > 0
        except Exception as e:
            execution_time = time.time() - start_time
            MongoLogger.log_error(
                operation="UPDATE",
                collection=collection_name,
                error=str(e),
                filter_query=filter,
            )
            raise
