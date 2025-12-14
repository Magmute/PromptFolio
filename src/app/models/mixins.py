from datetime import datetime
from typing import Any, List, Optional, Type, TypeVar, Union

from bson import ObjectId
from pydantic import BaseModel, Field


class OperatorMixin(BaseModel):
    created_by: Optional[str] = None
    updated_by: Optional[str] = None


class TimestampMixin(BaseModel):
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(cls, _source_type: Any, _handler: Any) -> Any:
        # Define how Pydantic handles this type
        from pydantic_core import core_schema

        def validate(value: Any) -> ObjectId:
            if not ObjectId.is_valid(value):
                raise ValueError("Invalid ObjectId")
            return ObjectId(value)

        return core_schema.json_or_python_schema(
            json_schema=core_schema.str_schema(),
            python_schema=core_schema.union_schema(
                [
                    core_schema.is_instance_schema(ObjectId),
                    core_schema.chain_schema(
                        [
                            core_schema.str_schema(),
                            core_schema.no_info_plain_validator_function(validate),
                        ]
                    ),
                ]
            ),
            serialization=core_schema.plain_serializer_function_ser_schema(lambda x: str(x)),
        )


class IdMixin(BaseModel):
    # _id: Optional[ObjectId] = Field()
    id: PyObjectId = Field(alias="_id")
