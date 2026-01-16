"""Combine all chunked Mermaid diagrams into one unified diagram."""

import re
from pathlib import Path
from collections import defaultdict


def extract_mermaid_code(md_file: Path) -> str:
    """Extract Mermaid code block from markdown file."""
    content = md_file.read_text(encoding="utf-8")
    
    # Find mermaid code block
    pattern = r'```mermaid\n(.*?)```'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        return match.group(1).strip()
    return ""


def combine_chunked_diagrams(chunked_dir: Path, output_file: Path):
    """Combine all chunked diagrams into one Mermaid diagram."""
    
    # Find all chunked diagram files (excluding index)
    diagram_files = sorted([
        f for f in chunked_dir.glob("schema-mermaid-*.md")
        if f.name != "schema-mermaid-INDEX.md"
    ])
    
    print(f"Found {len(diagram_files)} chunked diagram files\n")
    
    # Extract and organize by application
    diagrams_by_app = defaultdict(list)
    
    for diagram_file in diagram_files:
        # Parse filename to get app name and part
        name = diagram_file.stem.replace("schema-mermaid-", "")
        
        if "-part" in name:
            app_name, part_info = name.rsplit("-part", 1)
            part_num = int(part_info)
        else:
            app_name = name
            part_num = 0  # Single file, no parts
        
        mermaid_code = extract_mermaid_code(diagram_file)
        if mermaid_code:
            diagrams_by_app[app_name].append((part_num, mermaid_code, diagram_file.name))
    
    # Build combined diagram
    lines = []
    lines.append("```mermaid")
    lines.append("erDiagram")
    lines.append("")
    
    # Process each application
    for app_name in sorted(diagrams_by_app.keys()):
        app_diagrams = sorted(diagrams_by_app[app_name], key=lambda x: x[0])
        
        lines.append(f"    %% ========================================")
        lines.append(f"    %% Application: {app_name.replace('_', '-')}")
        lines.append(f"    %% ========================================")
        lines.append("")
        
        # Combine all parts for this application
        for part_num, mermaid_code, filename in app_diagrams:
            if len(app_diagrams) > 1:
                lines.append(f"    %% --- Part {part_num + 1} of {len(app_diagrams)} ({filename}) ---")
            else:
                lines.append(f"    %% --- {filename} ---")
            lines.append("")
            
            # Add the mermaid code (skip the erDiagram header if present)
            code_lines = mermaid_code.split("\n")
            
            # Skip erDiagram line if it exists
            start_idx = 0
            if code_lines and code_lines[0].strip() == "erDiagram":
                start_idx = 1
            
            # Add all entity definitions and relationships
            for line in code_lines[start_idx:]:
                if line.strip():
                    lines.append(line)
            
            lines.append("")
        
        lines.append("")
    
    lines.append("```")
    
    combined_diagram = "\n".join(lines)
    
    # Write output
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Zoho Creator Schema - Combined Mermaid ERD (All Chunks)\n\n")
        f.write("This file contains all chunked diagrams combined into one Mermaid code block.\n\n")
        f.write(f"**Total Applications**: {len(diagrams_by_app)}\n")
        f.write(f"**Total Diagram Files Combined**: {len(diagram_files)}\n\n")
        f.write("## Combined Diagram\n\n")
        f.write(combined_diagram)
        f.write("\n")
    
    print(f"[OK] Combined {len(diagram_files)} diagrams into: {output_file}")
    print(f"Applications: {len(diagrams_by_app)}")
    print(f"Total size: {len(combined_diagram)} characters")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Combine all chunked Mermaid diagrams into one file"
    )
    parser.add_argument(
        "--chunked-dir",
        type=str,
        default="output/mermaid-diagrams-chunked",
        help="Directory containing chunked diagrams",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/schema-mermaid-erd-COMBINED.md",
        help="Output file for combined diagram",
    )

    args = parser.parse_args()

    chunked_dir = Path(args.chunked_dir)
    output_file = Path(args.output)

    if not chunked_dir.exists():
        print(f"Error: Chunked directory does not exist: {chunked_dir}")
        return

    combine_chunked_diagrams(chunked_dir, output_file)
    print(f"\n[OK] Done! View the combined diagram at: {output_file}")


if __name__ == "__main__":
    main()
