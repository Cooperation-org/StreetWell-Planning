"""Standalone Mermaid ERD generator - no module dependencies."""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Load models directly
import importlib.util

current_dir = Path(__file__).parent.absolute()
models_path = current_dir / "schema-analyzer" / "models.py"
models_spec = importlib.util.spec_from_file_location("models", models_path)
models_module = importlib.util.module_from_spec(models_spec)
models_spec.loader.exec_module(models_module)

CompleteSchema = models_module.CompleteSchema
EntitySchema = models_module.EntitySchema
FieldDefinition = models_module.FieldDefinition
FieldType = models_module.FieldType


def sanitize_entity_name(entity_key: str, include_app: bool = True) -> str:
    """Convert entity key to Mermaid-safe name."""
    if "/" in entity_key:
        app, entity = entity_key.split("/", 1)
        if include_app:
            name = f"{app}_{entity}"
        else:
            name = entity
    else:
        name = entity_key

    name = name.replace("-", "_").replace(" ", "_")
    name = re.sub(r"[^a-zA-Z0-9_]", "", name)
    if name and name[0].isdigit():
        name = f"entity_{name}"

    return name


def format_field_attribute(
    field_def: FieldDefinition, is_primary_key: bool = False, is_foreign_key: bool = False
) -> str:
    """Format field as Mermaid attribute."""
    type_map = {
        FieldType.STRING: "string",
        FieldType.INTEGER: "int",
        FieldType.FLOAT: "float",
        FieldType.BOOLEAN: "bool",
        FieldType.DATE: "date",
        FieldType.DATETIME: "datetime",
        FieldType.FOREIGN_KEY: "int",
        FieldType.OBJECT: "string",
        FieldType.ARRAY: "string",
        FieldType.NULL: "string",
    }

    mermaid_type = type_map.get(field_def.field_type, "string")
    field_name = re.sub(r"[^a-zA-Z0-9_]", "", field_def.name)

    attr_parts = [mermaid_type, field_name]

    if is_primary_key:
        attr_parts.append("PK")
    elif is_foreign_key or field_def.foreign_key is not None:
        attr_parts.append("FK")

    return " ".join(attr_parts)


def build_entity_block(
    entity_key: str, entity_schema: EntitySchema, max_fields: int = 15
) -> List[str]:
    """Build Mermaid entity definition block."""
    lines = []
    sanitized_name = sanitize_entity_name(entity_key, include_app=True)
    lines.append(f"    {sanitized_name} {{")

    fields_shown = 0

    if "ID" in entity_schema.fields and fields_shown < max_fields:
        id_field = entity_schema.fields["ID"]
        attr = format_field_attribute(id_field, is_primary_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1

    key_fields = [
        (name, fd)
        for name, fd in entity_schema.fields.items()
        if name != "ID"
        and fd.field_type != FieldType.FOREIGN_KEY
        and fd.foreign_key is None
    ]
    key_fields.sort(key=lambda x: (x[1].is_nullable, x[0]))

    for field_name, field_def in key_fields[:8]:
        if fields_shown >= max_fields:
            break
        attr = format_field_attribute(field_def)
        lines.append(f"        {attr}")
        fields_shown += 1

    fk_fields = [
        (name, fd) for name, fd in entity_schema.fields.items() if fd.foreign_key is not None
    ]

    for field_name, field_def in fk_fields[:5]:
        if fields_shown >= max_fields:
            break
        attr = format_field_attribute(field_def, is_foreign_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1

    lines.append("    }")
    return lines


def find_entity_by_name(target_entity_name: str, entity_keys: List[str]) -> Optional[str]:
    """Find entity key by target entity name using fuzzy matching."""
    target_lower = target_entity_name.lower()

    for key in entity_keys:
        entity_name = key.split("/")[-1].lower()
        if entity_name == target_lower:
            return key

    target_normalized = re.sub(r"[^a-zA-Z0-9]", "", target_lower)
    for key in entity_keys:
        entity_name = key.split("/")[-1]
        entity_normalized = re.sub(r"[^a-zA-Z0-9]", "", entity_name.lower())
        if entity_normalized == target_normalized:
            return key

    for key in entity_keys:
        entity_name = key.split("/")[-1].lower()
        if target_lower in entity_name or entity_name in target_lower:
            return key

    return None


def build_relationship_line(rel: Dict[str, Any], entity_keys: List[str]) -> Optional[str]:
    """Build Mermaid relationship line."""
    source_key = rel["source_entity"]
    target_entity_name = rel["target_entity"]
    cardinality = rel.get("cardinality", "one")
    field_name = rel["source_field"]

    if source_key not in entity_keys:
        return None

    target_key = find_entity_by_name(target_entity_name, entity_keys)
    if not target_key:
        return None

    source_sanitized = sanitize_entity_name(source_key, include_app=True)
    target_sanitized = sanitize_entity_name(target_key, include_app=True)

    if cardinality == "many":
        notation = "||--o{"
    else:
        notation = "||--||"

    label = field_name.replace("_", " ").title()
    label = re.sub(r'["\']', "", label)

    return f'    {source_sanitized} {notation} {target_sanitized} : "{label}"'


def filter_entities(
    entities: Dict[str, EntitySchema], options: Dict[str, Any]
) -> List[Tuple[str, EntitySchema]]:
    """Filter entities based on options."""
    filtered = list(entities.items())

    if options.get("filter_application"):
        app_filter = options["filter_application"].lower()
        filtered = [
            (key, schema)
            for key, schema in filtered
            if schema.application.lower() == app_filter or app_filter in schema.application.lower()
        ]

    if options.get("only_with_relationships"):
        filtered = [
            (key, schema) for key, schema in filtered if len(schema.relationships) > 0
        ]

    if options.get("max_entities"):
        filtered = filtered[: options["max_entities"]]

    return filtered


def group_by_application(
    entities: List[Tuple[str, EntitySchema]]
) -> Dict[str, List[Tuple[str, EntitySchema]]]:
    """Group entities by application."""
    grouped: Dict[str, List[Tuple[str, EntitySchema]]] = defaultdict(list)
    for key, schema in entities:
        grouped[schema.application].append((key, schema))
    return dict(grouped)


def generate_mermaid_erd(schema: CompleteSchema, options: Optional[Dict[str, Any]] = None) -> str:
    """Generate complete Mermaid ERD diagram."""
    options = options or {}
    lines = []
    lines.append("```mermaid")
    lines.append("erDiagram")
    lines.append("")

    entity_keys = list(schema.entities.keys())
    entities_to_show = filter_entities(schema.entities, options)

    if options.get("group_by_application"):
        entities_by_app = group_by_application(entities_to_show)
        for app in sorted(entities_by_app.keys()):
            lines.append(f"    %% Application: {app}")
            for entity_key, entity_schema in sorted(entities_by_app[app]):
                lines.extend(build_entity_block(entity_key, entity_schema))
                lines.append("")
    else:
        for entity_key, entity_schema in sorted(entities_to_show):
            lines.extend(build_entity_block(entity_key, entity_schema))
            lines.append("")

    shown_entity_keys = {key for key, _ in entities_to_show}
    lines.append("    %% Relationships")
    relationships_added = 0
    for rel in schema.relationships:
        source_key = rel["source_entity"]
        if source_key in shown_entity_keys:
            rel_line = build_relationship_line(rel, entity_keys)
            if rel_line:
                lines.append(rel_line)
                relationships_added += 1

    if relationships_added == 0:
        lines.append("    %% No relationships shown (filtered or none found)")

    lines.append("```")
    return "\n".join(lines)


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate Mermaid ERD diagram from Zoho Creator schema JSON"
    )
    parser.add_argument(
        "--input",
        type=str,
        default="output/schema-complete.json",
        help="Input JSON schema file",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/schema-mermaid-erd.md",
        help="Output markdown file",
    )
    parser.add_argument("--group-by-app", action="store_true", help="Group entities by application")
    parser.add_argument("--filter-app", type=str, help="Filter to specific application")
    parser.add_argument("--max-entities", type=int, help="Limit number of entities shown")
    parser.add_argument(
        "--only-relationships", action="store_true", help="Only show entities with relationships"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        print(f"Error: Input file does not exist: {input_path}")
        sys.exit(1)

    print(f"Loading schema from: {input_path}")
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            schema = CompleteSchema(**data)
    except Exception as e:
        print(f"Error loading schema: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)

    print(
        f"Schema loaded: {len(schema.entities)} entities, {len(schema.relationships)} relationships"
    )

    options = {
        "group_by_application": args.group_by_app,
        "filter_application": args.filter_app,
        "max_entities": args.max_entities,
        "only_with_relationships": args.only_relationships,
    }
    options = {k: v for k, v in options.items() if v is not None and v is not False}

    print("Generating Mermaid ERD diagram...")
    try:
        # Count entities that will be shown
        entities_to_show = filter_entities(schema.entities, options)
        entities_shown = len(entities_to_show)
        
        mermaid_diagram = generate_mermaid_erd(schema, options)
    except Exception as e:
        print(f"Error generating diagram: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Zoho Creator Schema - Mermaid ERD\n\n")
        f.write(f"Generated from: `{input_path}`\n\n")
        if options:
            f.write("## Options\n\n")
            for key, value in options.items():
                f.write(f"- **{key.replace('_', ' ').title()}**: {value}\n")
            f.write("\n")
        f.write("## Diagram\n\n")
        f.write(mermaid_diagram)
        f.write("\n")

    print(f"\n[OK] Generated Mermaid ERD: {output_path}")
    print(f"Entities shown: {entities_shown} (of {len(schema.entities)} total)")
    print(f"Total relationships: {len(schema.relationships)}")


if __name__ == "__main__":
    main()
