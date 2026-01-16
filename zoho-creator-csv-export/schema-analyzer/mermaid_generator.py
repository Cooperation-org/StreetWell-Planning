"""Mermaid ERD diagram generator from schema."""

import re
from collections import defaultdict
from typing import Any, Dict, List, Optional, Tuple

from .models import CompleteSchema, EntitySchema, FieldDefinition, FieldType


def sanitize_entity_name(entity_key: str, include_app: bool = True) -> str:
    """Convert entity key to Mermaid-safe name.

    Args:
        entity_key: Entity key like "hash-tag-task-manager/actionitems"
        include_app: If True, include application prefix; if False, use entity name only

    Returns:
        Sanitized name like "hash_tag_task_manager_actionitems" or "actionitems"

    GOTCHA: Mermaid only allows alphanumeric and underscores
    """
    if "/" in entity_key:
        app, entity = entity_key.split("/", 1)
        if include_app:
            # Use full path with underscores
            name = f"{app}_{entity}"
        else:
            # Use entity name only
            name = entity
    else:
        name = entity_key

    # Replace hyphens and spaces with underscores
    name = name.replace("-", "_").replace(" ", "_")
    # Remove special characters (keep alphanumeric and underscores)
    name = re.sub(r"[^a-zA-Z0-9_]", "", name)
    # Ensure starts with letter or underscore
    if name and name[0].isdigit():
        name = f"entity_{name}"

    return name


def format_field_attribute(
    field_def: FieldDefinition, is_primary_key: bool = False, is_foreign_key: bool = False
) -> str:
    """Format field as Mermaid attribute.

    Args:
        field_def: FieldDefinition object
        is_primary_key: True if this is the ID/primary key field
        is_foreign_key: True if this is a foreign key

    Returns:
        Formatted string like "string id PK" or "string email" or "int user_id FK"

    GOTCHA: Mermaid format is "type name KEY" where KEY is PK, FK, UK, or omitted
    """
    # Map FieldType to Mermaid type
    type_map = {
        FieldType.STRING: "string",
        FieldType.INTEGER: "int",
        FieldType.FLOAT: "float",
        FieldType.BOOLEAN: "bool",
        FieldType.DATE: "date",
        FieldType.DATETIME: "datetime",
        FieldType.FOREIGN_KEY: "int",  # Foreign keys typically reference IDs (integers)
        FieldType.OBJECT: "string",
        FieldType.ARRAY: "string",
        FieldType.NULL: "string",
    }

    mermaid_type = type_map.get(field_def.field_type, "string")

    # Sanitize field name (remove special chars, keep alphanumeric and underscores)
    field_name = re.sub(r"[^a-zA-Z0-9_]", "", field_def.name)

    # Build attribute string
    attr_parts = [mermaid_type, field_name]

    # Add key marker
    if is_primary_key:
        attr_parts.append("PK")
    elif is_foreign_key or field_def.foreign_key is not None:
        attr_parts.append("FK")

    return " ".join(attr_parts)


def build_entity_block(
    entity_key: str, entity_schema: EntitySchema, max_fields: int = 15
) -> List[str]:
    """Build Mermaid entity definition block.

    Args:
        entity_key: Full entity key
        entity_schema: EntitySchema object
        max_fields: Maximum number of fields to show

    Returns:
        List of lines for entity block

    GOTCHA: Limit fields shown (too many makes diagram unreadable)
    """
    lines = []
    sanitized_name = sanitize_entity_name(entity_key, include_app=True)
    lines.append(f"    {sanitized_name} {{")

    fields_shown = 0

    # Always show ID field first as PK
    if "ID" in entity_schema.fields and fields_shown < max_fields:
        id_field = entity_schema.fields["ID"]
        attr = format_field_attribute(id_field, is_primary_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1

    # Show key non-FK fields (prefer non-nullable, important fields)
    key_fields = [
        (name, fd)
        for name, fd in entity_schema.fields.items()
        if name != "ID"
        and fd.field_type != FieldType.FOREIGN_KEY
        and fd.foreign_key is None
    ]
    # Sort by: non-nullable first, then by name
    key_fields.sort(key=lambda x: (x[1].is_nullable, x[0]))

    for field_name, field_def in key_fields[:8]:  # Limit to 8 key fields
        if fields_shown >= max_fields:
            break
        attr = format_field_attribute(field_def)
        lines.append(f"        {attr}")
        fields_shown += 1

    # Show FK fields (important for relationships)
    fk_fields = [
        (name, fd) for name, fd in entity_schema.fields.items() if fd.foreign_key is not None
    ]

    for field_name, field_def in fk_fields[:5]:  # Limit to 5 FK fields
        if fields_shown >= max_fields:
            break
        attr = format_field_attribute(field_def, is_foreign_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1

    lines.append("    }")
    return lines


def find_entity_by_name(
    target_entity_name: str, entity_keys: List[str]
) -> Optional[str]:
    """Find entity key by target entity name using fuzzy matching.

    Args:
        target_entity_name: Target entity name from relationship (e.g., "Updateds")
        entity_keys: List of all entity keys

    Returns:
        Matching entity key or None

    STRATEGY:
    1. Try exact match (case-insensitive)
    2. Try match without application prefix
    3. Try match with normalized name (lowercase, no underscores/hyphens)
    """
    target_lower = target_entity_name.lower()

    # Strategy 1: Exact match (case-insensitive) on entity name
    for key in entity_keys:
        entity_name = key.split("/")[-1].lower()
        if entity_name == target_lower:
            return key

    # Strategy 2: Match without application prefix
    target_normalized = re.sub(r"[^a-zA-Z0-9]", "", target_lower)
    for key in entity_keys:
        entity_name = key.split("/")[-1]
        entity_normalized = re.sub(r"[^a-zA-Z0-9]", "", entity_name.lower())
        if entity_normalized == target_normalized:
            return key

    # Strategy 3: Partial match (contains)
    for key in entity_keys:
        entity_name = key.split("/")[-1].lower()
        if target_lower in entity_name or entity_name in target_lower:
            return key

    return None


def build_relationship_line(
    rel: Dict[str, Any], entity_keys: List[str]
) -> Optional[str]:
    """Build Mermaid relationship line.

    Args:
        rel: Relationship dict with source_entity, target_entity, cardinality, source_field
        entity_keys: List of all entity keys for mapping

    Returns:
        Mermaid relationship line or None if entities not found

    GOTCHA: Must map target_entity to actual entity key (fuzzy matching)
    """
    source_key = rel["source_entity"]
    target_entity_name = rel["target_entity"]
    cardinality = rel.get("cardinality", "one")
    field_name = rel["source_field"]

    # Verify source entity exists
    if source_key not in entity_keys:
        return None

    # Map target_entity to actual entity key
    target_key = find_entity_by_name(target_entity_name, entity_keys)
    if not target_key:
        return None  # Skip if target not found

    source_sanitized = sanitize_entity_name(source_key, include_app=True)
    target_sanitized = sanitize_entity_name(target_key, include_app=True)

    # Determine cardinality notation
    # Note: We don't know if it's many-to-one or one-to-many from just "many"
    # Default to one-to-many (||--o{) for "many"
    if cardinality == "many":
        notation = "||--o{"  # One-to-Many
    else:
        notation = "||--||"  # One-to-One (default)

    # Sanitize field name for label
    label = field_name.replace("_", " ").title()
    # Remove quotes and special chars from label
    label = re.sub(r'["\']', "", label)

    return f'    {source_sanitized} {notation} {target_sanitized} : "{label}"'


def filter_entities(
    entities: Dict[str, EntitySchema], options: Dict[str, Any]
) -> List[Tuple[str, EntitySchema]]:
    """Filter entities based on options.

    Args:
        entities: Dictionary of entity schemas
        options: Filtering options:
            - filter_application: str (filter to specific app)
            - max_entities: int (limit number of entities)
            - only_with_relationships: bool (only entities with relationships)

    Returns:
        List of (entity_key, entity_schema) tuples
    """
    filtered = list(entities.items())

    # Filter by application
    if options.get("filter_application"):
        app_filter = options["filter_application"].lower()
        filtered = [
            (key, schema)
            for key, schema in filtered
            if schema.application.lower() == app_filter or app_filter in schema.application.lower()
        ]

    # Filter to entities with relationships
    if options.get("only_with_relationships"):
        filtered = [
            (key, schema) for key, schema in filtered if len(schema.relationships) > 0
        ]

    # Limit number of entities
    if options.get("max_entities"):
        filtered = filtered[: options["max_entities"]]

    return filtered


def group_by_application(
    entities: List[Tuple[str, EntitySchema]]
) -> Dict[str, List[Tuple[str, EntitySchema]]]:
    """Group entities by application.

    Args:
        entities: List of (entity_key, entity_schema) tuples

    Returns:
        Dictionary mapping application name to list of entities
    """
    grouped: Dict[str, List[Tuple[str, EntitySchema]]] = defaultdict(list)
    for key, schema in entities:
        grouped[schema.application].append((key, schema))
    return dict(grouped)


def generate_mermaid_erd(schema: CompleteSchema, options: Optional[Dict[str, Any]] = None) -> str:
    """Generate complete Mermaid ERD diagram.

    Args:
        schema: CompleteSchema object
        options: Optional dict with:
            - group_by_application: bool (default False)
            - filter_application: str (filter to specific app)
            - max_entities: int (limit number of entities)
            - only_with_relationships: bool (only show entities with relationships)
            - show_all_fields: bool (default False, limit fields)

    Returns:
        Complete Mermaid diagram as string
    """
    options = options or {}
    lines = []
    lines.append("```mermaid")
    lines.append("erDiagram")
    lines.append("")

    # Get all entity keys for relationship mapping
    entity_keys = list(schema.entities.keys())

    # Filter entities if needed
    entities_to_show = filter_entities(schema.entities, options)
    shown_entity_keys = {key for key, _ in entities_to_show}

    # If filtering by application, find related entities from other applications
    if options.get("filter_application") and not options.get("exclude_cross_app_relations"):
        # Find all target entities from relationships
        related_entity_keys = set()
        for rel in schema.relationships:
            source_key = rel["source_entity"]
            if source_key in shown_entity_keys:
                # Find the target entity
                target_entity_name = rel["target_entity"]
                target_key = find_entity_by_name(target_entity_name, entity_keys)
                if target_key and target_key not in shown_entity_keys:
                    # This is a cross-application relationship
                    related_entity_keys.add(target_key)
        
        # Add related entities to the list
        for related_key in related_entity_keys:
            if related_key in schema.entities:
                entities_to_show.append((related_key, schema.entities[related_key]))
                shown_entity_keys.add(related_key)

    # Group by application if requested
    if options.get("group_by_application"):
        entities_by_app = group_by_application(entities_to_show)
        for app in sorted(entities_by_app.keys()):
            lines.append(f"    %% Application: {app}")
            for entity_key, entity_schema in sorted(entities_by_app[app]):
                lines.extend(build_entity_block(entity_key, entity_schema))
                lines.append("")
    else:
        # Show all entities (including cross-app related ones)
        for entity_key, entity_schema in sorted(entities_to_show):
            lines.extend(build_entity_block(entity_key, entity_schema))
            lines.append("")

    # Add relationships (including cross-application ones)
    shown_entity_keys = {key for key, _ in entities_to_show}
    lines.append("    %% Relationships")
    relationships_added = 0
    for rel in schema.relationships:
        # Add relationship if source is in shown entities (target may be from another app)
        source_key = rel["source_entity"]
        if source_key in shown_entity_keys:
            rel_line = build_relationship_line(rel, entity_keys)
            if rel_line:
                # Check if target entity is in our shown entities (including cross-app)
                target_entity_name = rel["target_entity"]
                target_key = find_entity_by_name(target_entity_name, entity_keys)
                if target_key and target_key in shown_entity_keys:
                    lines.append(rel_line)
                    relationships_added += 1
                elif target_key:
                    # Target exists but not shown - add it as a minimal entity
                    # (This shouldn't happen now since we added related entities above)
                    pass

    if relationships_added == 0:
        lines.append("    %% No relationships shown (filtered or none found)")

    lines.append("```")
    return "\n".join(lines)
