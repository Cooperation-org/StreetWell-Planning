"""Core utility functions for schema analysis."""

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from .models import FieldType


def file_loader(root_dir: Path) -> List[Path]:
    """Recursively find all .csv files (actually JSON).

    Args:
        root_dir: Root directory to search

    Returns:
        List of Path objects to JSON files
    """
    if not root_dir.exists():
        return []
    return list(root_dir.rglob("*.csv"))


def json_parser(file_path: Path) -> Optional[Dict[str, Any]]:
    """Parse JSON from file, handle encoding issues.

    Args:
        file_path: Path to JSON file

    Returns:
        Parsed JSON dict or None if invalid
    """
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read().strip()
            if not content:
                return None
            data = json.loads(content)
            # Validate Zoho Creator format
            if isinstance(data, dict) and "code" in data and "data" in data:
                return data
            return None
    except (json.JSONDecodeError, IOError, OSError):
        return None


def normalize_entity_name(filename: str) -> str:
    """Normalize entity name from filename.

    Args:
        filename: Filename like "All_Contacts.csv"

    Returns:
        Normalized name like "contacts" or original if preferred
    """
    # Remove .csv extension
    name = filename.replace(".csv", "")
    # Remove common prefixes
    name = re.sub(r"^All_", "", name, flags=re.IGNORECASE)
    name = re.sub(r"^ALL_", "", name, flags=re.IGNORECASE)
    # Convert to lowercase and replace underscores
    name = name.lower().replace("_", "")
    return name


def infer_data_type(sample_values: List[Any]) -> FieldType:
    """Infer data type from sample values.

    Args:
        sample_values: List of sample values for a field

    Returns:
        Inferred FieldType
    """
    if not sample_values:
        return FieldType.NULL

    # Filter out None, empty strings, and null-like values
    non_null_values = [
        v
        for v in sample_values
        if v is not None and v != "" and v != "null" and v != "NULL"
    ]

    if not non_null_values:
        return FieldType.NULL

    # Check for foreign key (dict with ID)
    if all(isinstance(v, dict) and "ID" in v for v in non_null_values):
        return FieldType.FOREIGN_KEY

    # Check for array
    if all(isinstance(v, list) for v in non_null_values):
        return FieldType.ARRAY

    # Check for object (dict without ID pattern)
    if all(isinstance(v, dict) for v in non_null_values):
        return FieldType.OBJECT

    # Convert all to strings for type checking
    str_values = [str(v) for v in non_null_values]

    # Check for datetime pattern: "26-Mar-2025 16:03:32" or ISO format
    datetime_pattern = re.compile(
        r"^\d{1,2}-[A-Za-z]{3}-\d{4}\s+\d{2}:\d{2}:\d{2}$|^\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}"
    )
    if all(datetime_pattern.match(v) for v in str_values):
        return FieldType.DATETIME

    # Check for date pattern: "26-Mar-2025" or "2025-03-26"
    date_pattern = re.compile(r"^\d{1,2}-[A-Za-z]{3}-\d{4}$|^\d{4}-\d{2}-\d{2}$")
    if all(date_pattern.match(v) for v in str_values):
        return FieldType.DATE

    # Check for boolean
    bool_values = [v.lower() if isinstance(v, str) else v for v in non_null_values]
    if all(v in ("true", "false", "1", "0", "yes", "no", True, False) for v in bool_values):
        return FieldType.BOOLEAN

    # Check for integer
    try:
        if all(str(int(float(v))) == str(v).strip() for v in str_values):
            return FieldType.INTEGER
    except (ValueError, TypeError):
        pass

    # Check for float
    try:
        if all(
            isinstance(float(v), float) and "." in str(v) or "e" in str(v).lower()
            for v in str_values
        ):
            return FieldType.FLOAT
    except (ValueError, TypeError):
        pass

    # Default to string
    return FieldType.STRING
