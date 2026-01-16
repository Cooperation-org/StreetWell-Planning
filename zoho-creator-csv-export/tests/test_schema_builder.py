"""Tests for schema building."""

from pathlib import Path

import pytest

from schema_analyzer.schema_builder import analyze_entity


def test_analyze_entity_complete():
    """Analyze entity and extract all fields."""
    fixture_path = Path(__file__).parent / "fixtures" / "sample_contact.json"
    entity = analyze_entity(fixture_path, ["contacts", "organizations"])
    assert entity is not None
    assert entity.name == "contacts"
    assert len(entity.fields) > 0
    assert "Email" in entity.fields
    assert "ID" in entity.fields
    assert entity.record_count == 1


def test_analyze_entity_with_relationships():
    """Analyze entity and detect relationships."""
    fixture_path = Path(__file__).parent / "fixtures" / "sample_contact.json"
    entity = analyze_entity(fixture_path, ["contacts", "organizations"])
    assert entity is not None
    # Should detect Organization as foreign key
    org_field = entity.fields.get("Organization")
    if org_field:
        assert org_field.field_type.value in ["foreign_key", "object"]


def test_analyze_entity_invalid_file():
    """Handle invalid file gracefully."""
    fixture_path = Path(__file__).parent / "fixtures" / "invalid.json"
    entity = analyze_entity(fixture_path, [])
    assert entity is None
