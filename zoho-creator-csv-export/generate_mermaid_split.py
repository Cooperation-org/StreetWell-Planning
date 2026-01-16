"""Generate split Mermaid diagrams by application for better viewing."""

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

generate_mermaid_erd = mermaid_gen.generate_mermaid_erd
filter_entities = mermaid_gen.filter_entities
group_by_application = mermaid_gen.group_by_application


def generate_split_diagrams(schema: CompleteSchema, output_dir: Path):
    """Generate separate diagrams for each application."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Group entities by application
    entities_by_app = defaultdict(list)
    for entity_key, entity_schema in schema.entities.items():
        entities_by_app[entity_schema.application].append((entity_key, entity_schema))
    
    print(f"Found {len(entities_by_app)} applications\n")
    
    # Generate index file
    index_lines = []
    index_lines.append("# Zoho Creator Schema - Mermaid ERD Diagrams (Split by Application)")
    index_lines.append("")
    index_lines.append("This directory contains separate Mermaid ERD diagrams for each application.")
    index_lines.append("Each diagram is smaller and more viewable than the combined diagram.")
    index_lines.append("")
    index_lines.append("## Available Diagrams")
    index_lines.append("")
    index_lines.append("| Application | Entities | File |")
    index_lines.append("|-------------|----------|------|")
    
    # Generate diagram for each application
    for app_name in sorted(entities_by_app.keys()):
        entities = entities_by_app[app_name]
        entity_count = len(entities)
        
        print(f"Generating diagram for {app_name} ({entity_count} entities)...")
        
        # Filter to this application
        options = {
            "filter_application": app_name,
            "group_by_application": False,  # Already filtered to one app
        }
        
        diagram = generate_mermaid_erd(schema, options)
        
        # Create safe filename
        safe_app_name = app_name.replace(" ", "_").replace("-", "_")
        output_file = output_dir / f"schema-mermaid-{safe_app_name}.md"
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# {app_name.title()} - Mermaid ERD\n\n")
            f.write(f"**Application**: {app_name}\n")
            f.write(f"**Entities**: {entity_count}\n\n")
            f.write("## Diagram\n\n")
            f.write(diagram)
            f.write("\n")
        
        index_lines.append(f"| {app_name} | {entity_count} | [schema-mermaid-{safe_app_name}.md](schema-mermaid-{safe_app_name}.md) |")
        print(f"  [OK] Generated: {output_file.name}")
    
    # Write index file
    index_file = output_dir / "schema-mermaid-INDEX.md"
    with open(index_file, "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines))
        f.write("\n\n## Full Combined Diagram\n\n")
        f.write("For the complete diagram with all applications, see: [schema-mermaid-erd-FULL.md](schema-mermaid-erd-FULL.md)\n")
    
    print(f"\n[OK] Generated index: {index_file.name}")
    print(f"\nTotal diagrams generated: {len(entities_by_app)}")
    print(f"Index file: {index_file}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate split Mermaid ERD diagrams by application"
    )
    parser.add_argument(
        "--input",
        type=str,
        default="output/schema-complete.json",
        help="Input JSON schema file",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output/mermaid-diagrams",
        help="Output directory for split diagrams",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output_dir)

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

    print(f"Schema loaded: {len(schema.entities)} entities, {len(schema.relationships)} relationships\n")

    generate_split_diagrams(schema, output_dir)

    print("\n[OK] All split diagrams generated successfully!")
    print(f"\nView the index at: {output_dir / 'schema-mermaid-INDEX.md'}")


if __name__ == "__main__":
    main()
