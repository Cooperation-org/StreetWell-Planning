"""Data models for schema analysis."""

from enum import Enum
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


class FieldType(str, Enum):
    """Data types for fields."""

    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    BOOLEAN = "boolean"
    DATE = "date"
    DATETIME = "datetime"
    FOREIGN_KEY = "foreign_key"
    OBJECT = "object"
    ARRAY = "array"
    NULL = "null"


class ForeignKeyReference(BaseModel):
    """Represents a foreign key relationship."""

    field_name: str
    target_entity: str
    cardinality: Optional[Literal["one", "many"]] = None
    is_required: bool = False


class FieldDefinition(BaseModel):
    """Definition of a single field in an entity."""

    name: str
    field_type: FieldType
    is_nullable: bool = True
    sample_values: List[Any] = Field(default_factory=list)
    foreign_key: Optional[ForeignKeyReference] = None
    description: Optional[str] = None


class EntitySchema(BaseModel):
    """Complete schema for a single entity."""

    name: str
    source_file: str
    application: str  # Directory name
    fields: Dict[str, FieldDefinition] = Field(default_factory=dict)
    record_count: int = 0
    relationships: List[ForeignKeyReference] = Field(default_factory=list)


class CompleteSchema(BaseModel):
    """Complete schema for all entities."""

    entities: Dict[str, EntitySchema] = Field(default_factory=dict)
    relationships: List[Dict[str, Any]] = Field(default_factory=list)
    statistics: Dict[str, Any] = Field(default_factory=dict)
    generated_at: str
    version: str = "1.0.0"
