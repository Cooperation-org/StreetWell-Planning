"""Generate chunked Mermaid diagrams - max 30 entities per diagram for better viewing."""

import json
import sys
from pathlib import Path
from collections import defaultdict
import math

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

MAX_ENTITIES_PER_DIAGRAM = 30


def generate_chunked_diagrams(schema: CompleteSchema, output_dir: Path):
    """Generate chunked diagrams - max entities per diagram."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Group entities by application
    entities_by_app = defaultdict(list)
    for entity_key, entity_schema in schema.entities.items():
        entities_by_app[entity_schema.application].append((entity_key, entity_schema))
    
    # Convert to regular dict to avoid defaultdict issues
    entities_by_app = dict(entities_by_app)
    
    print(f"Found {len(entities_by_app)} applications\n")
    
    # Generate index file
    index_lines = []
    index_lines.append("# Zoho Creator Schema - Mermaid ERD Diagrams (Chunked for Viewing)")
    index_lines.append("")
    index_lines.append("Diagrams are split into manageable chunks (max 30 entities each) for better viewing.")
    index_lines.append("")
    index_lines.append("## Diagrams by Application")
    index_lines.append("")
    
    total_diagrams = 0
    
    # Generate diagrams for each application
    for app_name in sorted(entities_by_app.keys()):
        entities = sorted(entities_by_app[app_name])
        entity_count = len(entities)
        
        # Calculate number of chunks needed
        num_chunks = math.ceil(entity_count / MAX_ENTITIES_PER_DIAGRAM)
        
        print(f"Application: {app_name} ({entity_count} entities) -> {num_chunks} diagram(s)")
        
        index_lines.append(f"### {app_name.title()} ({entity_count} entities)")
        index_lines.append("")
        
        # Split into chunks
        for chunk_num in range(num_chunks):
            start_idx = chunk_num * MAX_ENTITIES_PER_DIAGRAM
            end_idx = min(start_idx + MAX_ENTITIES_PER_DIAGRAM, entity_count)
            chunk_entities = entities[start_idx:end_idx]
            
            chunk_num_display = chunk_num + 1
            
            # Create a temporary filtered schema for this chunk
            chunk_entity_keys = {key for key, _ in chunk_entities}
            
            # Build options - include cross-app relationships
            options = {
                "filter_application": app_name,
                "max_entities": MAX_ENTITIES_PER_DIAGRAM,
                "include_cross_app_relations": True,  # Include related entities from other apps
            }
            
            # But we need to manually filter to our specific chunk
            # Let's create a custom diagram for this chunk
            from generate_mermaid_standalone import (
                build_entity_block,
                build_relationship_line,
                sanitize_entity_name,
                find_entity_by_name,
            )
            
            lines = []
            lines.append("```mermaid")
            lines.append("erDiagram")
            lines.append("")
            
            entity_keys = list(schema.entities.keys())
            chunk_entity_keys = {key for key, _ in chunk_entities}
            
            # Find related entities from other applications
            related_entity_keys = set()
            for rel in schema.relationships:
                source_key = rel["source_entity"]
                if source_key in chunk_entity_keys:
                    # Find the target entity
                    target_entity_name = rel["target_entity"]
                    target_key = find_entity_by_name(target_entity_name, entity_keys)
                    if target_key and target_key not in chunk_entity_keys:
                        # This is a cross-application relationship
                        related_entity_keys.add(target_key)
            
            # Combine chunk entities with related entities
            all_entities_to_show = list(chunk_entities)
            for related_key in related_entity_keys:
                if related_key in schema.entities:
                    all_entities_to_show.append((related_key, schema.entities[related_key]))
            
            # Group by application for display (use different variable name to avoid shadowing outer entities_by_app)
            chunk_entities_by_app = defaultdict(list)
            for key, schema_obj in all_entities_to_show:
                chunk_entities_by_app[schema_obj.application].append((key, schema_obj))
            
            # Add entities grouped by application
            for app in sorted(chunk_entities_by_app.keys()):
                if app.lower() != app_name.lower():
                    lines.append(f"    %% Related entities from {app}")
                for entity_key, entity_schema in sorted(chunk_entities_by_app[app]):
                    lines.extend(build_entity_block(entity_key, entity_schema))
                    lines.append("")
            
            # Add relationships for this chunk (including cross-app)
            lines.append("    %% Relationships")
            relationships_added = 0
            all_shown_keys = {key for key, _ in all_entities_to_show}
            for rel in schema.relationships:
                source_key = rel["source_entity"]
                if source_key in chunk_entity_keys:
                    rel_line = build_relationship_line(rel, entity_keys)
                    if rel_line:
                        # Verify target is in our shown entities
                        target_entity_name = rel["target_entity"]
                        target_key = find_entity_by_name(target_entity_name, entity_keys)
                        if target_key and target_key in all_shown_keys:
                            lines.append(rel_line)
                            relationships_added += 1
            
            if relationships_added == 0:
                lines.append("    %% No relationships shown")
            
            lines.append("```")
            diagram = "\n".join(lines)
            
            # Create safe filename
            safe_app_name = app_name.replace(" ", "_").replace("-", "_")
            if num_chunks > 1:
                output_file = output_dir / f"schema-mermaid-{safe_app_name}-part{chunk_num_display}.md"
                display_name = f"{app_name.title()} - Part {chunk_num_display}"
            else:
                output_file = output_dir / f"schema-mermaid-{safe_app_name}.md"
                display_name = f"{app_name.title()}"
            
            # Count related entities
            related_count = len(related_entity_keys)
            total_entities_shown = len(all_entities_to_show)
            
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(f"# {display_name} - Mermaid ERD\n\n")
                f.write(f"**Application**: {app_name}\n")
                f.write(f"**Entities**: {len(chunk_entities)} (showing {start_idx + 1}-{end_idx} of {entity_count})")
                if related_count > 0:
                    f.write(f" + {related_count} related entities from other applications")
                f.write(f"\n**Total Entities Shown**: {total_entities_shown}\n")
                if num_chunks > 1:
                    f.write(f"**Part**: {chunk_num_display} of {num_chunks}\n")
                f.write(f"**Relationships**: {relationships_added}\n\n")
                if related_count > 0:
                    f.write("> **Note**: This diagram includes related entities from other applications to show cross-application relationships.\n\n")
                f.write("## Diagram\n\n")
                f.write(diagram)
                f.write("\n")
            
            index_lines.append(
                f"- [{display_name}]({output_file.name}) - {len(chunk_entities)} entities"
            )
            print(f"  [OK] Generated: {output_file.name} ({len(chunk_entities)} entities)")
            total_diagrams += 1
        
        index_lines.append("")
    
    # Write index file
    index_file = output_dir / "schema-mermaid-INDEX.md"
    with open(index_file, "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines))
        f.write("\n---\n\n")
        f.write(f"**Total Diagrams**: {total_diagrams}\n")
        f.write(f"**Total Entities**: {len(schema.entities)}\n\n")
        f.write("## Full Combined Diagram\n\n")
        f.write("For the complete diagram with all applications, see: [../schema-mermaid-erd-FULL.md](../schema-mermaid-erd-FULL.md)\n")
    
    print(f"\n[OK] Generated index: {index_file.name}")
    print(f"\nTotal diagrams generated: {total_diagrams}")
    print(f"Index file: {index_file}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate chunked Mermaid ERD diagrams (max 30 entities each)"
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
        default="output/mermaid-diagrams-chunked",
        help="Output directory for chunked diagrams",
    )
    parser.add_argument(
        "--max-entities",
        type=int,
        default=30,
        help="Maximum entities per diagram (default: 30)",
    )

    args = parser.parse_args()

    global MAX_ENTITIES_PER_DIAGRAM
    MAX_ENTITIES_PER_DIAGRAM = args.max_entities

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

    print(f"Schema loaded: {len(schema.entities)} entities, {len(schema.relationships)} relationships")
    print(f"Max entities per diagram: {MAX_ENTITIES_PER_DIAGRAM}\n")

    generate_chunked_diagrams(schema, output_dir)

    print("\n[OK] All chunked diagrams generated successfully!")
    print(f"\nView the index at: {output_dir / 'schema-mermaid-INDEX.md'}")


if __name__ == "__main__":
    main()
