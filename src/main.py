from contextlib import asynccontextmanager

import uvicorn
from bson import ObjectId
from dotenv import load_dotenv
from fastapi import FastAPI

from app.api.middlewares import register_middlewares
from app.api.router import api_router
from app.api.routes.mcp import handle_streamable_http_request
from app.core.config import settings
from app.core.db import get_mongo_db
from app.core.initdata import mongo_init_data
from app.utils.logger import MongoLogger


async def init_mongo_data():
    db = get_mongo_db()
    MongoLogger.log_operation(
        operation="INIT",
        collection="system",
        insert_data={"message": "Starting MongoDB initialization"},
    )

    for entry in mongo_init_data:
        collection = db[entry["collection"]]
        MongoLogger.log_operation(
            operation="INIT",
            collection=entry["collection"],
            insert_data={"documents_count": len(entry["documents"])},
        )

        for doc in entry["documents"]:
            # Convert string _id to ObjectId if present
            if "_id" in doc and isinstance(doc["_id"], str):
                doc["_id"] = ObjectId(doc["_id"])

            # Check if document already exists
            if "_id" in doc:
                existing = await collection.find_one({"_id": doc["_id"]})
                if not existing:
                    await collection.insert_one(doc)
                    MongoLogger.log_insert(
                        collection=entry["collection"],
                        insert_data=doc,
                        inserted_id=str(doc["_id"]),
                        execution_time=0.0,
                    )
            else:
                # For documents without _id, let MongoDB generate one
                result = await collection.insert_one(doc)
                MongoLogger.log_insert(
                    collection=entry["collection"],
                    insert_data=doc,
                    inserted_id=str(result.inserted_id),
                    execution_time=0.0,
                )

    MongoLogger.log_operation(
        operation="INIT",
        collection="system",
        insert_data={"message": "MongoDB initialization completed"},
    )
    print("[MongoDB] data inited")


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startup")
    await init_mongo_data()
    # cleanup
    yield


# Create the main FastAPI application following gofastmcp pattern
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan,  # Pass the MCP lifespan to FastAPI
)
app.mount("/streamable/mcp", handle_streamable_http_request)

register_middlewares(app)

# Include main API router
app.include_router(api_router, prefix=settings.API_V1_STR)

if __name__ == "__main__":
    load_dotenv()
    uvicorn.run(app, host="::", port=settings.BACKEND_PORT)
