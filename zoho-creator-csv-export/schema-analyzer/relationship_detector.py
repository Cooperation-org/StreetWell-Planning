"""Relationship detection logic for foreign keys."""

import re
from typing import Any, Dict, List, Optional

from .models import ForeignKeyReference


def detect_foreign_key(value: Any, field_name: str) -> Optional[ForeignKeyReference]:
    """Detect if a field value represents a foreign key.

    Args:
        value: Field value to check
        field_name: Name of the field

    Returns:
        ForeignKeyReference if detected, None otherwise
    """
    # Pattern 1: Dict with ID field
    if isinstance(value, dict) and "ID" in value:
        return ForeignKeyReference(
            field_name=field_name,
            target_entity=infer_target_entity_from_field(field_name),
            cardinality="one",
            is_required=value.get("ID") is not None and value.get("ID") != "",
        )

    # Pattern 2: Array of dicts with ID (many-to-many)
    if isinstance(value, list) and len(value) > 0:
        if all(isinstance(item, dict) and "ID" in item for item in value):
            return ForeignKeyReference(
                field_name=field_name,
                target_entity=infer_target_entity_from_field(field_name),
                cardinality="many",
                is_required=False,
            )

    # Pattern 3: String that looks like an ID (long numeric string)
    if isinstance(value, str) and len(value) > 10 and value.replace(".", "").isdigit():
        # Could be a foreign key, but less certain
        # Only return if field name suggests it's a relationship
        if any(
            keyword in field_name.lower()
            for keyword in ["id", "ref", "relation", "link", "parent", "child"]
        ):
            return ForeignKeyReference(
                field_name=field_name,
                target_entity=infer_target_entity_from_field(field_name),
                cardinality="one",
                is_required=False,
            )

    return None


def infer_target_entity_from_field(field_name: str) -> str:
    """Infer target entity name from field name.

    Args:
        field_name: Field name like "Organization", "Updated_by"

    Returns:
        Inferred entity name
    """
    # Common patterns
    field_lower = field_name.lower()

    # Remove common suffixes
    field_lower = re.sub(r"_id$", "", field_lower)
    field_lower = re.sub(r"_by$", "", field_lower)
    field_lower = re.sub(r"_ref$", "", field_lower)

    # Handle compound names
    if "_" in field_lower:
        # Take the main part (before first underscore or last part)
        parts = field_lower.split("_")
        # Prefer the last meaningful part
        field_lower = parts[-1] if len(parts) > 1 else field_lower

    # Pluralize if singular
    if not field_lower.endswith("s"):
        field_lower = field_lower + "s"

    # Capitalize for entity name format
    return field_lower.title().replace("_", "")


def infer_target_entity(
    field_name: str, all_entities: List[str]
) -> Optional[str]:
    """Map foreign key field name to target entity from available entities.

    Args:
        field_name: Field name
        all_entities: List of all available entity names

    Returns:
        Matching entity name or None
    """
    field_lower = field_name.lower()

    # Try exact match (case insensitive)
    for entity in all_entities:
        if entity.lower() == field_lower:
            return entity

    # Try without common suffixes
    base_name = re.sub(r"(_id|_by|_ref)$", "", field_lower)
    for entity in all_entities:
        if entity.lower() == base_name:
            return entity

    # Try plural/singular variations
    for entity in all_entities:
        entity_lower = entity.lower()
        if entity_lower == field_lower + "s" or field_lower == entity_lower + "s":
            return entity

    # Try partial match
    for entity in all_entities:
        if field_lower in entity.lower() or entity.lower() in field_lower:
            return entity

    # Fallback to inferred name
    return infer_target_entity_from_field(field_name)


def detect_cardinality(
    field_values: List[Any], field_name: str
) -> Optional[str]:
    """Detect relationship cardinality from sample values.

    Args:
        field_values: List of sample values for the field
        field_name: Name of the field

    Returns:
        "one" or "many" or None
    """
    if not field_values:
        return None

    # If any value is a list, it's many
    if any(isinstance(v, list) for v in field_values):
        return "many"

    # If field name suggests many (plural, ends with _ids, etc.)
    field_lower = field_name.lower()
    if any(
        pattern in field_lower
        for pattern in ["_ids", "_list", "_array", "many", "multiple"]
    ):
        return "many"

    # Default to one
    return "one"


def build_relationship_graph(
    entities: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """Build relationship graph from entities.

    Args:
        entities: Dictionary of entity schemas

    Returns:
        List of relationship dictionaries
    """
    relationships = []

    for entity_name, entity_schema in entities.items():
        for field_name, field_def in entity_schema.fields.items():
            if field_def.foreign_key:
                rel = {
                    "source_entity": entity_name,
                    "source_field": field_name,
                    "target_entity": field_def.foreign_key.target_entity,
                    "cardinality": field_def.foreign_key.cardinality,
                    "is_required": field_def.foreign_key.is_required,
                }
                relationships.append(rel)

    return relationships
