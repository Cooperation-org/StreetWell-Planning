"""Generate compact Mermaid diagrams with minimal fields for narrow viewing."""

import json
import sys
from pathlib import Path
from collections import defaultdict

# Load the standalone generator
import importlib.util

current_dir = Path(__file__).parent.absolute()
models_path = current_dir / "schema-analyzer" / "models.py"
models_spec = importlib.util.spec_from_file_location("models", models_path)
models_module = importlib.util.module_from_spec(models_spec)
models_spec.loader.exec_module(models_module)

CompleteSchema = models_module.CompleteSchema

# Import functions from standalone generator
mermaid_path = current_dir / "generate_mermaid_standalone.py"
mermaid_spec = importlib.util.spec_from_file_location("mermaid_gen", mermaid_path)
mermaid_gen = importlib.util.module_from_spec(mermaid_spec)
mermaid_gen.CompleteSchema = CompleteSchema
mermaid_gen.EntitySchema = models_module.EntitySchema
mermaid_gen.FieldDefinition = models_module.FieldDefinition
mermaid_gen.FieldType = models_module.FieldType
mermaid_spec.loader.exec_module(mermaid_gen)

sanitize_entity_name = mermaid_gen.sanitize_entity_name
build_relationship_line = mermaid_gen.build_relationship_line


def build_compact_entity_block(entity_key: str, entity_schema, max_fields: int = 3):
    """Build compact entity block with minimal fields."""
    lines = []
    sanitized_name = sanitize_entity_name(entity_key, include_app=True)
    lines.append(f"    {sanitized_name} {{")
    
    # Only show ID (PK) and maybe 1-2 key fields
    fields_shown = 0
    
    if "ID" in entity_schema.fields and fields_shown < max_fields:
        id_field = entity_schema.fields["ID"]
        attr = mermaid_gen.format_field_attribute(id_field, is_primary_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1
    
    # Show only FK fields (most important for relationships)
    fk_fields = [
        (name, fd) for name, fd in entity_schema.fields.items()
        if fd.foreign_key is not None and name != "ID"
    ][:2]  # Max 2 FK fields
    
    for field_name, field_def in fk_fields:
        if fields_shown >= max_fields:
            break
        attr = mermaid_gen.format_field_attribute(field_def, is_foreign_key=True)
        lines.append(f"        {attr}")
        fields_shown += 1
    
    lines.append("    }")
    return lines


def generate_compact_mermaid_erd(schema: CompleteSchema, options=None):
    """Generate compact Mermaid ERD with minimal fields."""
    options = options or {}
    lines = []
    lines.append("```mermaid")
    lines.append("erDiagram")
    lines.append("")

    entity_keys = list(schema.entities.keys())
    entities_to_show = mermaid_gen.filter_entities(schema.entities, options)

    # Group by application if requested
    if options.get("group_by_application"):
        entities_by_app = mermaid_gen.group_by_application(entities_to_show)
        for app in sorted(entities_by_app.keys()):
            lines.append(f"    %% Application: {app}")
            for entity_key, entity_schema in sorted(entities_by_app[app]):
                lines.extend(build_compact_entity_block(entity_key, entity_schema, max_fields=3))
                lines.append("")
    else:
        for entity_key, entity_schema in sorted(entities_to_show):
            lines.extend(build_compact_entity_block(entity_key, entity_schema, max_fields=3))
            lines.append("")

    # Add relationships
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
        lines.append("    %% No relationships shown")

    lines.append("```")
    return "\n".join(lines)


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate compact Mermaid ERD (minimal fields for narrow viewing)"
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
        default="output/schema-mermaid-erd-COMPACT.md",
        help="Output markdown file",
    )
    parser.add_argument("--group-by-app", action="store_true", help="Group by application")
    parser.add_argument("--filter-app", type=str, help="Filter to specific application")
    parser.add_argument("--max-entities", type=int, help="Limit entities")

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

    print(f"Schema loaded: {len(schema.entities)} entities\n")

    options = {
        "group_by_application": args.group_by_app,
        "filter_application": args.filter_app,
        "max_entities": args.max_entities,
    }
    options = {k: v for k, v in options.items() if v is not None and v is not False}

    print("Generating COMPACT Mermaid ERD (minimal fields)...")
    diagram = generate_compact_mermaid_erd(schema, options)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Zoho Creator Schema - Mermaid ERD (Compact)\n\n")
        f.write("**Note**: This is a compact version with minimal fields (ID + FK only) for narrow viewing.\n\n")
        f.write(f"Generated from: `{input_path}`\n\n")
        if options:
            f.write("## Options\n\n")
            for key, value in options.items():
                f.write(f"- **{key.replace('_', ' ').title()}**: {value}\n")
            f.write("\n")
        f.write("## Diagram\n\n")
        f.write(diagram)
        f.write("\n")

    entities_shown = len(mermaid_gen.filter_entities(schema.entities, options))
    print(f"\n[OK] Generated compact Mermaid ERD: {output_path}")
    print(f"Entities shown: {entities_shown} (of {len(schema.entities)} total)")
    print("Note: Only ID and FK fields shown for narrow viewing")


if __name__ == "__main__":
    main()
