"""Standalone schema analyzer - all imports resolved."""

import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Literal
from enum import Enum

try:
    from pydantic import BaseModel, Field
except ImportError:
    print("Error: pydantic is not installed. Please run: pip install pydantic")
    exit(1)


# Data Models
class FieldType(str, Enum):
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
    field_name: str
    target_entity: str
    cardinality: Optional[Literal["one", "many"]] = None
    is_required: bool = False


class FieldDefinition(BaseModel):
    name: str
    field_type: FieldType
    is_nullable: bool = True
    sample_values: List[Any] = Field(default_factory=list)
    foreign_key: Optional[ForeignKeyReference] = None
    description: Optional[str] = None


class EntitySchema(BaseModel):
    name: str
    source_file: str
    application: str
    fields: Dict[str, FieldDefinition] = Field(default_factory=dict)
    record_count: int = 0
    relationships: List[ForeignKeyReference] = Field(default_factory=list)


class CompleteSchema(BaseModel):
    entities: Dict[str, EntitySchema] = Field(default_factory=dict)
    relationships: List[Dict[str, Any]] = Field(default_factory=list)
    statistics: Dict[str, Any] = Field(default_factory=dict)
    generated_at: str
    version: str = "1.0.0"


# Utility Functions
def file_loader(root_dir: Path) -> List[Path]:
    if not root_dir.exists():
        return []
    return list(root_dir.rglob("*.csv"))


def json_parser(file_path: Path) -> Optional[Dict[str, Any]]:
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read().strip()
            if not content:
                return None
            data = json.loads(content)
            if isinstance(data, dict) and "code" in data and "data" in data:
                return data
            return None
    except (json.JSONDecodeError, IOError, OSError):
        return None


def normalize_entity_name(filename: str) -> str:
    name = filename.replace(".csv", "")
    name = re.sub(r"^All_", "", name, flags=re.IGNORECASE)
    name = re.sub(r"^ALL_", "", name, flags=re.IGNORECASE)
    name = name.lower().replace("_", "")
    return name


def infer_data_type(sample_values: List[Any]) -> FieldType:
    if not sample_values:
        return FieldType.NULL

    non_null_values = [
        v for v in sample_values
        if v is not None and v != "" and v != "null" and v != "NULL"
    ]

    if not non_null_values:
        return FieldType.NULL

    if all(isinstance(v, dict) and "ID" in v for v in non_null_values):
        return FieldType.FOREIGN_KEY

    if all(isinstance(v, list) for v in non_null_values):
        return FieldType.ARRAY

    if all(isinstance(v, dict) for v in non_null_values):
        return FieldType.OBJECT

    str_values = [str(v) for v in non_null_values]

    datetime_pattern = re.compile(
        r"^\d{1,2}-[A-Za-z]{3}-\d{4}\s+\d{2}:\d{2}:\d{2}$|^\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}"
    )
    if all(datetime_pattern.match(v) for v in str_values):
        return FieldType.DATETIME

    date_pattern = re.compile(r"^\d{1,2}-[A-Za-z]{3}-\d{4}$|^\d{4}-\d{2}-\d{2}$")
    if all(date_pattern.match(v) for v in str_values):
        return FieldType.DATE

    bool_values = [v.lower() if isinstance(v, str) else v for v in non_null_values]
    if all(v in ("true", "false", "1", "0", "yes", "no", True, False) for v in bool_values):
        return FieldType.BOOLEAN

    try:
        if all(str(int(float(v))) == str(v).strip() for v in str_values):
            return FieldType.INTEGER
    except (ValueError, TypeError):
        pass

    try:
        if all(
            isinstance(float(v), float) and ("." in str(v) or "e" in str(v).lower())
            for v in str_values
        ):
            return FieldType.FLOAT
    except (ValueError, TypeError):
        pass

    return FieldType.STRING


# Relationship Detection (simplified - full version in relationship_detector.py)
def detect_foreign_key(value: Any, field_name: str) -> Optional[ForeignKeyReference]:
    if isinstance(value, dict) and "ID" in value:
        target = field_name.lower().replace("_id", "").replace("_by", "")
        if not target.endswith("s"):
            target += "s"
        return ForeignKeyReference(
            field_name=field_name,
            target_entity=target.title().replace("_", ""),
            cardinality="one",
            is_required=value.get("ID") is not None and value.get("ID") != "",
        )
    if isinstance(value, list) and len(value) > 0:
        if all(isinstance(item, dict) and "ID" in item for item in value):
            target = field_name.lower().replace("_ids", "").replace("_list", "")
            if not target.endswith("s"):
                target += "s"
            return ForeignKeyReference(
                field_name=field_name,
                target_entity=target.title().replace("_", ""),
                cardinality="many",
                is_required=False,
            )
    return None


# Main Analyzer (simplified version)
def analyze_all_files(root_dir: Path) -> CompleteSchema:
    files = file_loader(root_dir)
    if not files:
        raise ValueError(f"No .csv files found in {root_dir}")

    print(f"Found {len(files)} files to analyze...")
    
    entities: Dict[str, EntitySchema] = {}
    errors: List[str] = []
    entity_names: List[str] = []

    # Pass 1: Collect entity names
    print("Pass 1: Collecting entity names...")
    for i, file_path in enumerate(files, 1):
        if i % 50 == 0:
            print(f"  Processing file {i}/{len(files)}...")
        try:
            json_data = json_parser(file_path)
            if json_data and "data" in json_data:
                entity_name = normalize_entity_name(file_path.name)
                if entity_name not in entity_names:
                    entity_names.append(entity_name)
        except Exception as e:
            errors.append(f"Error processing {file_path}: {e}")

    print(f"Found {len(entity_names)} unique entities")

    # Pass 2: Analyze entities
    print("Pass 2: Analyzing entities...")
    for i, file_path in enumerate(files, 1):
        if i % 50 == 0:
            print(f"  Processing file {i}/{len(files)}...")
        try:
            json_data = json_parser(file_path)
            if not json_data or "data" not in json_data:
                continue

            data_array = json_data.get("data", [])
            if not data_array or not isinstance(data_array, list):
                continue

            entity_name = normalize_entity_name(file_path.name)
            application = file_path.parent.name

            # Collect fields
            all_field_names: Set[str] = set()
            field_samples: Dict[str, List[Any]] = defaultdict(list)

            for record in data_array:
                if not isinstance(record, dict):
                    continue
                for field_name, field_value in record.items():
                    all_field_names.add(field_name)
                    if len(field_samples[field_name]) < 10:
                        field_samples[field_name].append(field_value)

            # Build field definitions
            field_definitions: Dict[str, FieldDefinition] = {}
            for field_name in all_field_names:
                samples = field_samples.get(field_name, [])
                field_type = infer_data_type(samples)
                
                foreign_key_ref = None
                if field_type == FieldType.FOREIGN_KEY or any(
                    isinstance(v, dict) and "ID" in v for v in samples if v
                ):
                    for sample in samples:
                        if sample:
                            fk = detect_foreign_key(sample, field_name)
                            if fk:
                                foreign_key_ref = fk
                                field_type = FieldType.FOREIGN_KEY
                                break

                non_null_count = sum(1 for v in samples if v is not None and v != "" and v != "null")
                is_nullable = non_null_count < len(samples) if samples else True

                field_def = FieldDefinition(
                    name=field_name,
                    field_type=field_type,
                    is_nullable=is_nullable,
                    sample_values=samples[:5],
                    foreign_key=foreign_key_ref,
                )
                field_definitions[field_name] = field_def

            # Extract relationships
            relationships = [
                fd.foreign_key for fd in field_definitions.values()
                if fd.foreign_key
            ]

            entity_schema = EntitySchema(
                name=entity_name,
                source_file=str(file_path.relative_to(root_dir.parent)),
                application=application,
                fields=field_definitions,
                record_count=len(data_array),
                relationships=relationships,
            )

            key = f"{application}/{entity_name}"
            if key in entities:
                if entity_schema.record_count > entities[key].record_count:
                    entities[key] = entity_schema
            else:
                entities[key] = entity_schema

        except Exception as e:
            errors.append(f"Error processing {file_path}: {e}")

    print(f"Successfully analyzed {len(entities)} entities")

    # Build relationships
    relationships_list = []
    for entity_name, entity_schema in entities.items():
        for field_name, field_def in entity_schema.fields.items():
            if field_def.foreign_key:
                relationships_list.append({
                    "source_entity": entity_name,
                    "source_field": field_name,
                    "target_entity": field_def.foreign_key.target_entity,
                    "cardinality": field_def.foreign_key.cardinality,
                    "is_required": field_def.foreign_key.is_required,
                })

    # Calculate statistics
    total_entities = len(entities)
    total_fields = sum(len(entity.fields) for entity in entities.values())
    total_relationships = sum(len(entity.relationships) for entity in entities.values())
    total_records = sum(entity.record_count for entity in entities.values())

    apps: Dict[str, int] = defaultdict(int)
    for entity in entities.values():
        apps[entity.application] += 1

    field_types: Dict[str, int] = defaultdict(int)
    for entity in entities.values():
        for field_def in entity.fields.values():
            field_types[field_def.field_type.value] += 1

    statistics = {
        "total_entities": total_entities,
        "total_fields": total_fields,
        "total_relationships": total_relationships,
        "total_records": total_records,
        "entities_by_application": dict(apps),
        "fields_by_type": dict(field_types),
        "average_fields_per_entity": total_fields / total_entities if total_entities > 0 else 0,
        "average_relationships_per_entity": total_relationships / total_entities if total_entities > 0 else 0,
        "errors": len(errors),
        "files_processed": len(files),
        "files_successful": len(files) - len(errors),
    }

    return CompleteSchema(
        entities=entities,
        relationships=relationships_list,
        statistics=statistics,
        generated_at=datetime.now().isoformat(),
        version="1.0.0",
    )


# Output generation (simplified)
def generate_outputs(schema: CompleteSchema, output_dir: Path, format_type: str = "both"):
    output_dir.mkdir(parents=True, exist_ok=True)

    if format_type in ("json", "both"):
        json_path = output_dir / "schema-complete.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(schema.model_dump(), f, indent=2, ensure_ascii=False)
        print(f"  [OK] Generated: {json_path}")

    if format_type in ("markdown", "both"):
        # Generate markdown summary (simplified)
        md_path = output_dir / "schema-summary.md"
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(f"# Zoho Creator Schema Documentation\n\n")
            f.write(f"Generated: {schema.generated_at}\n\n")
            f.write(f"## Overview\n\n")
            stats = schema.statistics
            f.write(f"- **Total Entities**: {stats.get('total_entities', 0)}\n")
            f.write(f"- **Total Fields**: {stats.get('total_fields', 0)}\n")
            f.write(f"- **Total Relationships**: {stats.get('total_relationships', 0)}\n")
            f.write(f"- **Total Records**: {stats.get('total_records', 0):,}\n\n")
            f.write(f"## Entities\n\n")
            for entity_name, entity_schema in sorted(schema.entities.items()):
                f.write(f"### {entity_schema.name}\n\n")
                f.write(f"- **Application**: {entity_schema.application}\n")
                f.write(f"- **Records**: {entity_schema.record_count}\n")
                f.write(f"- **Fields**: {len(entity_schema.fields)}\n\n")
        print(f"  [OK] Generated: {md_path}")


# Main
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Analyze Zoho Creator JSON exports")
    parser.add_argument("--input-dir", default="creator_csvs", help="Input directory")
    parser.add_argument("--output-dir", default="output", help="Output directory")
    parser.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    if not input_dir.exists():
        print(f"Error: Input directory does not exist: {input_dir}")
        exit(1)

    print(f"Analyzing schema from: {input_dir}")
    print(f"Output directory: {output_dir}\n")

    try:
        schema = analyze_all_files(input_dir)
        print("\nGenerating output files...")
        generate_outputs(schema, output_dir, args.format)
        print("\n[OK] Analysis complete!")
        stats = schema.statistics
        print(f"\nStatistics:")
        print(f"  - Entities: {stats.get('total_entities', 0)}")
        print(f"  - Fields: {stats.get('total_fields', 0)}")
        print(f"  - Relationships: {stats.get('total_relationships', 0)}")
        print(f"  - Records: {stats.get('total_records', 0):,}")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        exit(1)
