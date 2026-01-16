"""Simple syntax validation script."""

import ast
import sys
from pathlib import Path

def validate_file(file_path: Path) -> bool:
    """Validate Python file syntax."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
        ast.parse(source, filename=str(file_path))
        return True
    except SyntaxError as e:
        print(f"Syntax error in {file_path}: {e}")
        return False
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return False

def main():
    """Validate all Python files."""
    base_dir = Path(__file__).parent
    schema_dir = base_dir / "schema-analyzer"
    tests_dir = base_dir / "tests"
    
    all_ok = True
    
    # Validate schema-analyzer files
    for py_file in schema_dir.glob("*.py"):
        print(f"Validating {py_file.name}...", end=" ")
        if validate_file(py_file):
            print("OK")
        else:
            print("FAILED")
            all_ok = False
    
    # Validate test files
    for py_file in tests_dir.glob("*.py"):
        print(f"Validating {py_file.name}...", end=" ")
        if validate_file(py_file):
            print("OK")
        else:
            print("FAILED")
            all_ok = False
    
    if all_ok:
        print("\n[OK] All files have valid syntax")
        return 0
    else:
        print("\n[FAILED] Some files have syntax errors")
        return 1

if __name__ == "__main__":
    sys.exit(main())
