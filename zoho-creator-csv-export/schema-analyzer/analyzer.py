"""Main schema analyzer orchestration."""

from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from .models import CompleteSchema, EntitySchema
from .relationship_detector import build_relationship_graph
from .schema_builder import analyze_entity, calculate_statistics
from .utils import file_loader


class SchemaAnalyzer:
    """Main schema analyzer class."""

    def __init__(self, root_dir: Path):
        """Initialize analyzer.

        Args:
            root_dir: Root directory containing JSON files
        """
        self.root_dir = Path(root_dir)
        self.entities: Dict[str, EntitySchema] = {}
        self.errors: List[str] = []

    def analyze_all_files(self) -> CompleteSchema:
        """Main analysis orchestration.

        Returns:
            CompleteSchema with all analyzed entities
        """
        # Find all files
        files = file_loader(self.root_dir)
        total_files = len(files)

        if total_files == 0:
            raise ValueError(f"No .csv files found in {self.root_dir}")

        print(f"Found {total_files} files to analyze...")

        # Pass 1: Collect all entity names
        print("Pass 1: Collecting entity names...")
        entity_names: List[str] = []
        for i, file_path in enumerate(files, 1):
            if i % 50 == 0:
                print(f"  Processing file {i}/{total_files}...")
            try:
                entity_schema = analyze_entity(file_path, [])
                if entity_schema:
                    entity_names.append(entity_schema.name)
            except Exception as e:
                self.errors.append(f"Error processing {file_path}: {e}")

        # Remove duplicates and sort
        entity_names = sorted(list(set(entity_names)))

        print(f"Found {len(entity_names)} unique entities")

        # Pass 2: Analyze each entity with full context
        print("Pass 2: Analyzing entities with relationships...")
        for i, file_path in enumerate(files, 1):
            if i % 50 == 0:
                print(f"  Processing file {i}/{total_files}...")
            try:
                entity_schema = analyze_entity(file_path, entity_names)
                if entity_schema:
                    # Use full path as key to handle duplicates
                    key = f"{entity_schema.application}/{entity_schema.name}"
                    # If duplicate, merge or keep the one with more records
                    if key in self.entities:
                        if entity_schema.record_count > self.entities[key].record_count:
                            self.entities[key] = entity_schema
                    else:
                        self.entities[key] = entity_schema
            except Exception as e:
                self.errors.append(f"Error processing {file_path}: {e}")

        print(f"Successfully analyzed {len(self.entities)} entities")

        # Build relationship graph
        print("Building relationship graph...")
        relationships = build_relationship_graph(self.entities)

        # Calculate statistics
        print("Calculating statistics...")
        statistics = calculate_statistics(self.entities)

        # Add error count to statistics
        statistics["errors"] = len(self.errors)
        statistics["files_processed"] = total_files
        statistics["files_successful"] = total_files - len(self.errors)

        # Create complete schema
        complete_schema = CompleteSchema(
            entities={k: v for k, v in self.entities.items()},
            relationships=relationships,
            statistics=statistics,
            generated_at=datetime.now().isoformat(),
            version="1.0.0",
        )

        return complete_schema

    def validate_schema(self, schema: CompleteSchema) -> List[str]:
        """Validate schema for inconsistencies.

        Args:
            schema: CompleteSchema to validate

        Returns:
            List of validation errors (empty if valid)
        """
        errors = []

        # Check that all foreign key targets exist
        for entity_name, entity_schema in schema.entities.items():
            for field_name, field_def in entity_schema.fields.items():
                if field_def.foreign_key:
                    target = field_def.foreign_key.target_entity
                    # Check if target entity exists (case-insensitive)
                    target_exists = any(
                        target.lower() in e.lower() or e.lower() in target.lower()
                        for e in schema.entities.keys()
                    )
                    if not target_exists:
                        errors.append(
                            f"Entity {entity_name}.{field_name} references "
                            f"non-existent entity: {target}"
                        )

        return errors
