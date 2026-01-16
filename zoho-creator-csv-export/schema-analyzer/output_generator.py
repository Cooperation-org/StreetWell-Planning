"""Output generation for schema documentation."""

import json
from pathlib import Path
from typing import Dict

from .models import CompleteSchema, EntitySchema, FieldType


def generate_json_schema(schema: CompleteSchema, output_path: Path) -> None:
    """Generate JSON schema output.

    Args:
        schema: CompleteSchema to export
        output_path: Path to output file
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(schema.model_dump(), f, indent=2, ensure_ascii=False)


def generate_markdown_summary(schema: CompleteSchema, output_path: Path) -> None:
    """Generate human-readable markdown documentation.

    Args:
        schema: CompleteSchema to document
        output_path: Path to output file
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = []
    lines.append("# Zoho Creator Schema Documentation")
    lines.append("")
    lines.append(f"Generated: {schema.generated_at}")
    lines.append(f"Version: {schema.version}")
    lines.append("")

    # Overview/Statistics
    lines.append("## Overview")
    lines.append("")
    stats = schema.statistics
    lines.append(f"- **Total Entities**: {stats.get('total_entities', 0)}")
    lines.append(f"- **Total Fields**: {stats.get('total_fields', 0)}")
    lines.append(f"- **Total Relationships**: {stats.get('total_relationships', 0)}")
    lines.append(f"- **Total Records**: {stats.get('total_records', 0)}")
    lines.append(f"- **Files Processed**: {stats.get('files_processed', 0)}")
    lines.append(f"- **Files Successful**: {stats.get('files_successful', 0)}")
    if stats.get('errors', 0) > 0:
        lines.append(f"- **Errors**: {stats.get('errors', 0)}")
    lines.append("")

    # Entities by Application
    if "entities_by_application" in stats:
        lines.append("### Entities by Application")
        lines.append("")
        for app, count in sorted(stats["entities_by_application"].items()):
            lines.append(f"- **{app}**: {count} entities")
        lines.append("")

    # Entities
    lines.append("## Entities")
    lines.append("")

    # Group by application
    entities_by_app: Dict[str, list] = {}
    for entity_name, entity_schema in sorted(schema.entities.items()):
        app = entity_schema.application
        if app not in entities_by_app:
            entities_by_app[app] = []
        entities_by_app[app].append((entity_name, entity_schema))

    for app in sorted(entities_by_app.keys()):
        lines.append(f"### {app.title()}")
        lines.append("")

        for entity_name, entity_schema in entities_by_app[app]:
            lines.append(f"#### {entity_schema.name}")
            lines.append("")
            lines.append(f"- **Source File**: `{entity_schema.source_file}`")
            lines.append(f"- **Application**: {entity_schema.application}")
            lines.append(f"- **Record Count**: {entity_schema.record_count}")
            lines.append(f"- **Field Count**: {len(entity_schema.fields)}")
            lines.append("")

            # Fields table
            if entity_schema.fields:
                lines.append("| Field Name | Type | Nullable | Foreign Key |")
                lines.append("|------------|------|----------|------------|")
                for field_name, field_def in sorted(entity_schema.fields.items()):
                    fk_info = ""
                    if field_def.foreign_key:
                        fk_info = f"{field_def.foreign_key.target_entity}"
                        if field_def.foreign_key.cardinality:
                            fk_info += f" ({field_def.foreign_key.cardinality})"
                    lines.append(
                        f"| {field_name} | {field_def.field_type.value} | "
                        f"{'Yes' if field_def.is_nullable else 'No'} | {fk_info} |"
                    )
                lines.append("")

            # Relationships
            if entity_schema.relationships:
                lines.append("**Relationships:**")
                lines.append("")
                for rel in entity_schema.relationships:
                    lines.append(
                        f"- `{rel.field_name}` → `{rel.target_entity}` "
                        f"({rel.cardinality or 'unknown'})"
                    )
                lines.append("")

            lines.append("---")
            lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def generate_erd_text(schema: CompleteSchema, output_path: Path) -> None:
    """Generate text-based ERD diagram.

    Args:
        schema: CompleteSchema to document
        output_path: Path to output file
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = []
    lines.append("# Entity Relationship Diagram")
    lines.append("")
    lines.append(f"Generated: {schema.generated_at}")
    lines.append("")

    # Mermaid format for better rendering
    lines.append("```mermaid")
    lines.append("erDiagram")
    lines.append("")

    # Add entities
    for entity_name, entity_schema in sorted(schema.entities.items()):
        # Use simplified name for diagram
        simple_name = entity_schema.name.replace("_", "").replace("-", "")
        lines.append(f"    {simple_name} {{")
        # Show key fields
        key_fields = ["ID"]
        for field_name, field_def in list(entity_schema.fields.items())[:5]:
            if field_name != "ID" and field_def.field_type != FieldType.FOREIGN_KEY:
                key_fields.append(field_name)
        for field in key_fields[:5]:  # Limit to 5 fields
            lines.append(f"        {field}")
        lines.append("    }")
        lines.append("")

    # Add relationships
    for rel in schema.relationships:
        source_simple = rel["source_entity"].split("/")[-1].replace("_", "").replace("-", "")
        target_simple = rel["target_entity"].replace("_", "").replace("-", "")
        cardinality = rel.get("cardinality", "one")

        if cardinality == "many":
            lines.append(f"    {source_simple} ||--o{{ {target_simple} : \"{rel['source_field']}\"")
        else:
            lines.append(f"    {source_simple} ||--|| {target_simple} : \"{rel['source_field']}\"")

    lines.append("```")
    lines.append("")

    # Also add PlantUML format
    lines.append("## PlantUML Format")
    lines.append("")
    lines.append("```plantuml")
    lines.append("@startuml")

    for entity_name, entity_schema in sorted(schema.entities.items()):
        simple_name = entity_schema.name.replace("_", "").replace("-", "")
        lines.append(f"entity \"{entity_schema.name}\" as {simple_name} {{")
        for field_name, field_def in list(entity_schema.fields.items())[:10]:
            lines.append(f"  {field_name} : {field_def.field_type.value}")
        lines.append("}")

    for rel in schema.relationships:
        source_simple = rel["source_entity"].split("/")[-1].replace("_", "").replace("-", "")
        target_simple = rel["target_entity"].replace("_", "").replace("-", "")
        lines.append(f"{source_simple} --> {target_simple} : {rel['source_field']}")

    lines.append("@enduml")
    lines.append("```")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def generate_analysis_report(schema: CompleteSchema, output_path: Path) -> None:
    """Generate detailed analysis report with statistics.

    Args:
        schema: CompleteSchema to analyze
        output_path: Path to output file
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = []
    lines.append("# Schema Analysis Report")
    lines.append("")
    lines.append(f"Generated: {schema.generated_at}")
    lines.append("")

    stats = schema.statistics

    # Summary Statistics
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append(f"- **Total Entities**: {stats.get('total_entities', 0)}")
    lines.append(f"- **Total Fields**: {stats.get('total_fields', 0)}")
    lines.append(f"- **Total Relationships**: {stats.get('total_relationships', 0)}")
    lines.append(f"- **Total Records**: {stats.get('total_records', 0):,}")
    lines.append(
        f"- **Average Fields per Entity**: {stats.get('average_fields_per_entity', 0):.2f}"
    )
    lines.append(
        f"- **Average Relationships per Entity**: "
        f"{stats.get('average_relationships_per_entity', 0):.2f}"
    )
    lines.append("")

    # Fields by Type
    if "fields_by_type" in stats:
        lines.append("## Fields by Type")
        lines.append("")
        lines.append("| Type | Count |")
        lines.append("|------|-------|")
        for field_type, count in sorted(stats["fields_by_type"].items()):
            lines.append(f"| {field_type} | {count} |")
        lines.append("")

    # Entities by Application
    if "entities_by_application" in stats:
        lines.append("## Entities by Application")
        lines.append("")
        for app, count in sorted(stats["entities_by_application"].items()):
            lines.append(f"- **{app}**: {count} entities")
        lines.append("")

    # Top Entities by Record Count
    lines.append("## Top Entities by Record Count")
    lines.append("")
    sorted_entities = sorted(
        schema.entities.items(), key=lambda x: x[1].record_count, reverse=True
    )[:20]
    lines.append("| Entity | Application | Records | Fields | Relationships |")
    lines.append("|--------|-------------|---------|--------|---------------|")
    for entity_name, entity_schema in sorted_entities:
        lines.append(
            f"| {entity_schema.name} | {entity_schema.application} | "
            f"{entity_schema.record_count:,} | {len(entity_schema.fields)} | "
            f"{len(entity_schema.relationships)} |"
        )
    lines.append("")

    # Relationship Analysis
    lines.append("## Relationship Analysis")
    lines.append("")
    lines.append(f"Total relationships found: {len(schema.relationships)}")
    lines.append("")

    # Group by source entity
    rels_by_source: Dict[str, list] = {}
    for rel in schema.relationships:
        source = rel["source_entity"]
        if source not in rels_by_source:
            rels_by_source[source] = []
        rels_by_source[source].append(rel)

    lines.append("### Relationships by Source Entity")
    lines.append("")
    for source in sorted(rels_by_source.keys()):
        lines.append(f"**{source}**:")
        for rel in rels_by_source[source]:
            lines.append(
                f"  - `{rel['source_field']}` → `{rel['target_entity']}` "
                f"({rel.get('cardinality', 'unknown')})"
            )
        lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
