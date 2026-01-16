"""Tests for utility functions."""

from pathlib import Path

import pytest

from schema_analyzer.models import FieldType
from schema_analyzer.utils import (
    file_loader,
    infer_data_type,
    json_parser,
    normalize_entity_name,
)


def test_json_parser_valid_file():
    """Parse valid JSON file successfully."""
    fixture_path = Path(__file__).parent / "fixtures" / "sample_contact.json"
    result = json_parser(fixture_path)
    assert result is not None
    assert "code" in result
    assert "data" in result
    assert result["code"] == 3000


def test_json_parser_invalid_file():
    """Handle invalid JSON gracefully."""
    fixture_path = Path(__file__).parent / "fixtures" / "invalid.json"
    result = json_parser(fixture_path)
    assert result is None


def test_json_parser_nonexistent_file():
    """Handle nonexistent file gracefully."""
    result = json_parser(Path("nonexistent.json"))
    assert result is None


def test_infer_data_type_integer():
    """Correctly infer integer type."""
    samples = ["123", "456", "789"]
    assert infer_data_type(samples) == FieldType.INTEGER


def test_infer_data_type_float():
    """Correctly infer float type."""
    samples = ["123.45", "456.78", "789.01"]
    assert infer_data_type(samples) == FieldType.FLOAT


def test_infer_data_type_foreign_key():
    """Correctly identify foreign key type."""
    samples = [{"ID": "1"}, {"ID": "2"}]
    assert infer_data_type(samples) == FieldType.FOREIGN_KEY


def test_infer_data_type_string():
    """Correctly identify string type."""
    samples = ["hello", "world", "test"]
    assert infer_data_type(samples) == FieldType.STRING


def test_infer_data_type_datetime():
    """Correctly identify datetime type."""
    samples = ["26-Mar-2025 16:03:32", "27-Mar-2025 10:00:00"]
    assert infer_data_type(samples) == FieldType.DATETIME


def test_infer_data_type_date():
    """Correctly identify date type."""
    samples = ["26-Mar-2025", "27-Mar-2025"]
    assert infer_data_type(samples) == FieldType.DATE


def test_infer_data_type_null():
    """Correctly identify null type."""
    samples = [None, "", "null"]
    assert infer_data_type(samples) == FieldType.NULL


def test_normalize_entity_name():
    """Normalize entity name correctly."""
    assert normalize_entity_name("All_Contacts.csv") == "contacts"
    assert normalize_entity_name("ALL_Action_Items.csv") == "actionitems"
    assert normalize_entity_name("Test_Entity.csv") == "testentity"


def test_file_loader():
    """Load files from directory."""
    fixture_dir = Path(__file__).parent / "fixtures"
    files = file_loader(fixture_dir)
    assert len(files) >= 2  # At least sample_contact.json and sample_invoice.json
    assert any("sample_contact" in str(f) for f in files)
