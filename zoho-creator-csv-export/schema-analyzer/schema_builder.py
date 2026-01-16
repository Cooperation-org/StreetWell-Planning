"""Schema building logic."""

from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

from .models import EntitySchema, FieldDefinition, FieldType
from .relationship_detector import detect_cardinality, detect_foreign_key, infer_target_entity
from .utils import infer_data_type, json_parser, normalize_entity_name


def analyze_entity(
    file_path: Path, all_entities: List[str]
) -> Optional[EntitySchema]:
    """Analyze single JSON file and build entity schema.

    Args:
        file_path: Path to JSON file
        all_entities: List of all entity names for relationship inference

    Returns:
        EntitySchema or None if file is invalid
    """
    # Parse JSON
    json_data = json_parser(file_path)
    if not json_data or "data" not in json_data:
        return None

    data_array = json_data.get("data", [])
    if not data_array or not isinstance(data_array, list):
        return None

    # Extract entity name from filename
    entity_name = normalize_entity_name(file_path.name)
    # Extract application from directory
    application = file_path.parent.name

    # Collect all field names and sample values
    all_field_names: Set[str] = set()
    field_samples: Dict[str, List[Any]] = defaultdict(list)

    for record in data_array:
        if not isinstance(record, dict):
            continue

        for field_name, field_value in record.items():
            all_field_names.add(field_name)
            # Collect sample values (limit to first 10 to avoid memory issues)
            if len(field_samples[field_name]) < 10:
                field_samples[field_name].append(field_value)

    # Build field definitions
    field_definitions = build_field_definitions(
        all_field_names, field_samples, data_array, all_entities
    )

    # Create entity schema
    entity_schema = EntitySchema(
        name=entity_name,
        source_file=str(file_path.relative_to(file_path.parent.parent.parent)),
        application=application,
        fields=field_definitions,
        record_count=len(data_array),
    )

    # Extract relationships
    relationships = []
    for field_name, field_def in field_definitions.items():
        if field_def.foreign_key:
            relationships.append(field_def.foreign_key)

    entity_schema.relationships = relationships

    return entity_schema


def build_field_definitions(
    all_field_names: Set[str],
    field_samples: Dict[str, List[Any]],
    all_records: List[Dict[str, Any]],
    all_entities: List[str],
) -> Dict[str, FieldDefinition]:
    """Build field definitions from collected data.

    Args:
        all_field_names: Set of all field names found
        field_samples: Dictionary mapping field names to sample values
        all_records: All records from the data array
        all_entities: List of all entity names for relationship inference

    Returns:
        Dictionary mapping field names to FieldDefinition objects
    """
    field_definitions: Dict[str, FieldDefinition] = {}

    for field_name in all_field_names:
        samples = field_samples.get(field_name, [])

        # Infer data type
        field_type = infer_data_type(samples)

        # Check for foreign key
        foreign_key_ref = None
        if field_type == FieldType.FOREIGN_KEY or any(
            isinstance(v, dict) and "ID" in v for v in samples if v
        ):
            # Try to detect foreign key from samples
            # Check first non-null sample
            for sample in samples:
                if sample:
                    fk = detect_foreign_key(sample, field_name)
                    if fk:
                        # Try to match with actual entity
                        target_entity = infer_target_entity(field_name, all_entities)
                        if target_entity:
                            fk.target_entity = target_entity
                        foreign_key_ref = fk
                        field_type = FieldType.FOREIGN_KEY
                        break

        # Calculate nullability
        non_null_count = sum(1 for v in samples if v is not None and v != "" and v != "null")
        is_nullable = non_null_count < len(samples) if samples else True

        # Detect cardinality if foreign key
        if foreign_key_ref:
            all_field_values = [record.get(field_name) for record in all_records if field_name in record]
            cardinality = detect_cardinality(all_field_values, field_name)
            if cardinality:
                foreign_key_ref.cardinality = cardinality

        # Create field definition
        field_def = FieldDefinition(
            name=field_name,
            field_type=field_type,
            is_nullable=is_nullable,
            sample_values=samples[:5],  # Keep only first 5 samples
            foreign_key=foreign_key_ref,
        )

        field_definitions[field_name] = field_def

    return field_definitions


def calculate_statistics(entities: Dict[str, EntitySchema]) -> Dict[str, Any]:
    """Calculate statistics from entities.

    Args:
        entities: Dictionary of entity schemas

    Returns:
        Dictionary with statistics
    """
    total_entities = len(entities)
    total_fields = sum(len(entity.fields) for entity in entities.values())
    total_relationships = sum(len(entity.relationships) for entity in entities.values())
    total_records = sum(entity.record_count for entity in entities.values())

    # Count by application
    apps: Dict[str, int] = defaultdict(int)
    for entity in entities.values():
        apps[entity.application] += 1

    # Count by field type
    field_types: Dict[str, int] = defaultdict(int)
    for entity in entities.values():
        for field_def in entity.fields.values():
            field_types[field_def.field_type.value] += 1

    return {
        "total_entities": total_entities,
        "total_fields": total_fields,
        "total_relationships": total_relationships,
        "total_records": total_records,
        "entities_by_application": dict(apps),
        "fields_by_type": dict(field_types),
        "average_fields_per_entity": total_fields / total_entities if total_entities > 0 else 0,
        "average_relationships_per_entity": total_relationships / total_entities if total_entities > 0 else 0,
    }
