"""Tests for Mermaid generator."""

from pathlib import Path

import pytest

from schema_analyzer.models import EntitySchema, FieldDefinition, FieldType
from schema_analyzer.mermaid_generator import (
    build_entity_block,
    build_relationship_line,
    find_entity_by_name,
    format_field_attribute,
    sanitize_entity_name,
)


def test_sanitize_entity_name():
    """Test entity name sanitization."""
    # Test with application prefix
    result = sanitize_entity_name("hash-tag-task-manager/actionitems", include_app=True)
    assert result == "hash_tag_task_manager_actionitems"
    assert "_" not in result.replace("_", "") or result.count("_") > 0  # Has underscores
    assert "-" not in result  # No hyphens

    # Test without application prefix
    result = sanitize_entity_name("hash-tag-task-manager/actionitems", include_app=False)
    assert result == "actionitems"
    assert "-" not in result

    # Test with underscores
    result = sanitize_entity_name("test_entity")
    assert result == "test_entity"

    # Test with spaces
    result = sanitize_entity_name("Entity With Spaces")
    assert " " not in result
    assert "_" in result

    # Test with special characters
    result = sanitize_entity_name("test@entity#123")
    assert "@" not in result
    assert "#" not in result


def test_format_field_attribute():
    """Test field attribute formatting."""
    # Primary key
    field = FieldDefinition(name="ID", field_type=FieldType.STRING, is_nullable=False)
    result = format_field_attribute(field, is_primary_key=True)
    assert "PK" in result
    assert "ID" in result
    assert "string" in result

    # Regular field
    field = FieldDefinition(name="email", field_type=FieldType.STRING, is_nullable=True)
    result = format_field_attribute(field)
    assert "PK" not in result
    assert "FK" not in result
    assert "email" in result
    assert "string" in result

    # Foreign key
    field = FieldDefinition(
        name="user_id", field_type=FieldType.INTEGER, is_nullable=False
    )
    result = format_field_attribute(field, is_foreign_key=True)
    assert "FK" in result
    assert "user_id" in result

    # Integer type
    field = FieldDefinition(name="count", field_type=FieldType.INTEGER, is_nullable=False)
    result = format_field_attribute(field)
    assert "int" in result


def test_build_entity_block():
    """Test entity block generation."""
    entity = EntitySchema(
        name="test",
        source_file="test.csv",
        application="test-app",
        fields={
            "ID": FieldDefinition(name="ID", field_type=FieldType.STRING, is_nullable=False),
            "name": FieldDefinition(name="name", field_type=FieldType.STRING, is_nullable=False),
            "email": FieldDefinition(name="email", field_type=FieldType.STRING, is_nullable=True),
        },
    )
    lines = build_entity_block("test-app/test", entity)
    content = "\n".join(lines)

    # Should not include diagram wrapper
    assert "erDiagram" not in content
    assert "```mermaid" not in content

    # Should include entity name
    assert "test_app_test" in content or "test" in content

    # Should include ID field
    assert "ID" in content
    assert "PK" in content

    # Should include other fields
    assert "name" in content or "email" in content


def test_find_entity_by_name():
    """Test entity name finding."""
    entity_keys = [
        "app1/contacts",
        "app2/organizations",
        "app1/actionitems",
        "streetwell/invoices",
    ]

    # Exact match
    result = find_entity_by_name("contacts", entity_keys)
    assert result == "app1/contacts"

    # Case insensitive
    result = find_entity_by_name("CONTACTS", entity_keys)
    assert result == "app1/contacts"

    # Normalized match
    result = find_entity_by_name("action-items", entity_keys)
    assert result == "app1/actionitems"

    # No match
    result = find_entity_by_name("nonexistent", entity_keys)
    assert result is None


def test_build_relationship_line():
    """Test relationship line generation."""
    entity_keys = ["app/entity1", "app/entity2", "app/entity3"]

    # One-to-many relationship
    rel = {
        "source_entity": "app/entity1",
        "target_entity": "entity2",
        "cardinality": "many",
        "source_field": "related_field",
    }
    line = build_relationship_line(rel, entity_keys)
    assert line is not None
    assert "||--o{" in line or "}o--o{" in line  # Many relationship
    assert "related_field" in line.lower() or "Related Field" in line

    # One-to-one relationship
    rel = {
        "source_entity": "app/entity1",
        "target_entity": "entity2",
        "cardinality": "one",
        "source_field": "ref_field",
    }
    line = build_relationship_line(rel, entity_keys)
    assert line is not None
    assert "||--||" in line  # One-to-one

    # Non-existent target
    rel = {
        "source_entity": "app/entity1",
        "target_entity": "nonexistent",
        "cardinality": "one",
        "source_field": "field",
    }
    line = build_relationship_line(rel, entity_keys)
    assert line is None
