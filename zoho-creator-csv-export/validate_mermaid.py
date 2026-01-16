"""Validate Mermaid ERD output."""

from pathlib import Path

def validate_mermaid_file(file_path: Path):
    """Validate Mermaid ERD file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"Validating: {file_path.name}")
    print(f"  File size: {len(content):,} bytes")
    print(f"  Total lines: {content.count(chr(10))}")
    
    # Check structure
    has_mermaid = '```mermaid' in content
    has_erd = 'erDiagram' in content
    has_closing = content.count('```') >= 2
    
    print(f"  [{'OK' if has_mermaid else 'FAIL'}] Has mermaid code fence")
    print(f"  [{'OK' if has_erd else 'FAIL'}] Has erDiagram keyword")
    print(f"  [{'OK' if has_closing else 'FAIL'}] Has closing fence")
    
    # Count entities and relationships
    entity_blocks = content.count('{') - content.count('||--')
    relationships = content.count('||--')
    pk_markers = content.count(' PK')
    fk_markers = content.count(' FK')
    
    print(f"  [OK] Entity blocks: {entity_blocks}")
    print(f"  [OK] Relationships: {relationships}")
    print(f"  [OK] Primary key markers: {pk_markers}")
    print(f"  [OK] Foreign key markers: {fk_markers}")
    
    return has_mermaid and has_erd and has_closing

if __name__ == "__main__":
    output_dir = Path(__file__).parent / "output"
    
    files = [
        output_dir / "schema-mermaid-erd.md",
        output_dir / "schema-mermaid-streetwell.md",
        output_dir / "schema-mermaid-grouped.md",
    ]
    
    print("Mermaid ERD Validation\n")
    all_valid = True
    
    for file_path in files:
        if file_path.exists():
            valid = validate_mermaid_file(file_path)
            all_valid = all_valid and valid
            print()
        else:
            print(f"  [SKIP] {file_path.name} (not found)")
            print()
    
    if all_valid:
        print("[OK] All Mermaid files are valid")
    else:
        print("[FAIL] Some files have issues")
