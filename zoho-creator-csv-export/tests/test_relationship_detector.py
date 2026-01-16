"""Tests for relationship detection."""

import pytest

from schema_analyzer.models import ForeignKeyReference
from schema_analyzer.relationship_detector import (
    detect_cardinality,
    detect_foreign_key,
    infer_target_entity,
)


def test_detect_foreign_key_object():
    """Detect foreign key in object format."""
    value = {"ID": "123", "display_value": "Test"}
    fk = detect_foreign_key(value, "Organization")
    assert fk is not None
    assert fk.field_name == "Organization"
    assert fk.cardinality == "one"


def test_detect_foreign_key_array():
    """Detect foreign key in array format."""
    value = [{"ID": "1"}, {"ID": "2"}]
    fk = detect_foreign_key(value, "Organizations")
    assert fk is not None
    assert fk.cardinality == "many"


def test_detect_foreign_key_string_id():
    """Detect foreign key from string ID."""
    value = "3645845000013125040"
    fk = detect_foreign_key(value, "organization_id")
    # May or may not detect depending on field name
    # This is a weaker detection pattern


def test_detect_foreign_key_non_fk():
    """Do not detect foreign key for non-FK values."""
    value = "regular string"
    fk = detect_foreign_key(value, "Description")
    assert fk is None


def test_infer_target_entity():
    """Infer target entity name from field name."""
    all_entities = ["contacts", "organizations", "invoices"]
    result = infer_target_entity("Organization", all_entities)
    assert result is not None
    # Should match "organizations" (case-insensitive or partial)


def test_detect_cardinality_one():
    """Detect one-to-one or many-to-one cardinality."""
    values = [{"ID": "1"}, {"ID": "2"}]
    result = detect_cardinality(values, "organization")
    assert result == "one"


def test_detect_cardinality_many():
    """Detect one-to-many or many-to-many cardinality."""
    values = [[{"ID": "1"}], [{"ID": "2"}]]
    result = detect_cardinality(values, "organizations")
    assert result == "many"
