"""Standalone script to generate Mermaid ERD from schema JSON."""

import json
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Handle imports - try direct module import first, then fallback to file loading
import importlib.util
current_dir = Path(__file__).parent.absolute()

try:
    # Try normal import
    from schema_analyzer.models import CompleteSchema
    from schema_analyzer.mermaid_generator import generate_mermaid_erd
except ImportError:
    # Fallback: load modules directly
    # Load models first
    models_path = current_dir / "schema-analyzer" / "models.py"
    models_spec = importlib.util.spec_from_file_location("models_module", models_path)
    models = importlib.util.module_from_spec(models_spec)
    models_spec.loader.exec_module(models)
    CompleteSchema = models.CompleteSchema
    FieldType = models.FieldType
    EntitySchema = models.EntitySchema
    FieldDefinition = models.FieldDefinition
    
    # Load mermaid_generator - need to inject models into its namespace
    mermaid_path = current_dir / "schema-analyzer" / "mermaid_generator.py"
    mermaid_spec = importlib.util.spec_from_file_location("mermaid_module", mermaid_path)
    mermaid_gen = importlib.util.module_from_spec(mermaid_spec)
    # Inject models into mermaid_generator namespace
    mermaid_gen.CompleteSchema = CompleteSchema
    mermaid_gen.EntitySchema = EntitySchema
    mermaid_gen.FieldDefinition = FieldDefinition
    mermaid_gen.FieldType = FieldType
    mermaid_spec.loader.exec_module(mermaid_gen)
    generate_mermaid_erd = mermaid_gen.generate_mermaid_erd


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
        help="Input JSON schema file (default: output/schema-complete.json)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/schema-mermaid-erd.md",
        help="Output markdown file (default: output/schema-mermaid-erd.md)",
    )
    parser.add_argument(
        "--group-by-app",
        action="store_true",
        help="Group entities by application",
    )
    parser.add_argument(
        "--filter-app",
        type=str,
        help="Filter to specific application (e.g., 'streetwell', 'hash-tag-task-manager')",
    )
    parser.add_argument(
        "--max-entities",
        type=int,
        help="Limit number of entities shown (useful for large schemas)",
    )
    parser.add_argument(
        "--only-relationships",
        action="store_true",
        help="Only show entities that have relationships",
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
        sys.exit(1)

    print(f"Schema loaded: {len(schema.entities)} entities, {len(schema.relationships)} relationships")

    # Build options
    options = {
        "group_by_application": args.group_by_app,
        "filter_application": args.filter_app,
        "max_entities": args.max_entities,
        "only_with_relationships": args.only_relationships,
    }

    # Remove None values
    options = {k: v for k, v in options.items() if v is not None and v is not False}

    print("Generating Mermaid ERD diagram...")
    try:
        mermaid_diagram = generate_mermaid_erd(schema, options)
    except Exception as e:
        print(f"Error generating diagram: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)

    # Write to markdown file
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
    print(f"Entities shown: {len([k for k in schema.entities.keys() if not options.get('filter_application') or options['filter_application'].lower() in k.lower()])}")
    print(f"Relationships: {len(schema.relationships)}")


if __name__ == "__main__":
    main()
