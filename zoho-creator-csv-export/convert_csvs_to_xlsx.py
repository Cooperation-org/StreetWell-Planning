#!/usr/bin/env python3
"""
Convert all CSV files in each subdirectory to a single XLSX file.
Each CSV becomes a sheet in the XLSX file.
Handles both JSON-formatted CSV files and standard CSV files.
"""

import os
import pandas as pd
from pathlib import Path
import sys
import json

def sanitize_sheet_name(name):
    r"""Excel sheet names have restrictions: max 31 chars, no : \ / ? * [ ]"""
    # Remove extension
    name = name.replace('.csv', '')
    # Replace invalid characters
    invalid_chars = [':', '\\', '/', '?', '*', '[', ']']
    for char in invalid_chars:
        name = name.replace(char, '_')
    # Truncate to 31 characters (Excel limit)
    if len(name) > 31:
        name = name[:31]
    return name

def read_file_as_dataframe(file_path):
    """Read a file that might be JSON or CSV format."""
    try:
        # Try reading as JSON first (Zoho exports are often JSON)
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            
        # Check if it's JSON
        if content.startswith('{') or content.startswith('['):
            try:
                data = json.loads(content)
                # Handle Zoho JSON format: {"code":3000,"data":[...]}
                if isinstance(data, dict) and 'data' in data:
                    records = data['data']
                elif isinstance(data, list):
                    records = data
                else:
                    records = [data]
                
                if records:
                    df = pd.DataFrame(records)
                    return df
            except json.JSONDecodeError:
                pass
        
        # Fall back to CSV parsing
        df = pd.read_csv(file_path, low_memory=False, encoding='utf-8')
        return df
        
    except Exception as e:
        print(f"    Warning: Could not parse {file_path.name}: {e}")
        return pd.DataFrame()

def convert_directory_to_xlsx(directory_path, output_filename):
    """Convert all CSV files in a directory to sheets in a single XLSX file."""
    directory = Path(directory_path)
    
    if not directory.exists():
        print(f"Directory not found: {directory_path}")
        return False
    
    # Get all CSV files
    csv_files = sorted(directory.glob('*.csv'))
    
    if not csv_files:
        print(f"No CSV files found in {directory_path}")
        return False
    
    print(f"\nProcessing {len(csv_files)} CSV files in {directory.name}...")
    
    # Create Excel writer
    output_path = directory.parent / output_filename
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for i, csv_file in enumerate(csv_files, 1):
            try:
                # Read file (handles both JSON and CSV)
                print(f"  [{i}/{len(csv_files)}] Reading {csv_file.name}...", end=' ')
                df = read_file_as_dataframe(csv_file)
                
                if df.empty:
                    print("⚠ (empty)")
                    continue
                
                # Sanitize sheet name
                sheet_name = sanitize_sheet_name(csv_file.name)
                
                # Handle duplicate sheet names
                original_sheet_name = sheet_name
                counter = 1
                while sheet_name in [ws.title for ws in writer.book.worksheets]:
                    sheet_name = f"{original_sheet_name[:28]}_{counter}"
                    counter += 1
                
                # Write to Excel sheet
                df.to_excel(writer, sheet_name=sheet_name, index=False)
                print(f"✓ ({len(df)} rows, {len(df.columns)} cols)")
                
            except Exception as e:
                print(f"✗ Error: {e}")
                import traceback
                traceback.print_exc()
                continue
    
    print(f"\n✓ Created: {output_path}")
    print(f"  Total sheets: {len(csv_files)}")
    return True

def main():
    """Main function to convert all directories."""
    base_dir = Path(__file__).parent / 'creator_csvs'
    
    if not base_dir.exists():
        print(f"Error: Directory not found: {base_dir}")
        sys.exit(1)
    
    # Define directories and their output filenames
    directories = [
        ('jobs-csv', 'jobs-csv.xlsx'),
        ('rising-beta', 'rising-beta.xlsx'),
        ('streetwell', 'streetwell.xlsx'),
        ('punch-in-out', 'punch-in-out.xlsx'),
        ('hash-tag-task-manager', 'hash-tag-task-manager.xlsx'),
        ('swtimeclockapp', 'swtimeclockapp.xlsx'),
    ]
    
    print("=" * 60)
    print("CSV to XLSX Converter")
    print("=" * 60)
    
    results = []
    for dir_name, output_file in directories:
        dir_path = base_dir / dir_name
        success = convert_directory_to_xlsx(dir_path, output_file)
        results.append((dir_name, output_file, success))
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    for dir_name, output_file, success in results:
        status = "✓ SUCCESS" if success else "✗ FAILED"
        print(f"{status}: {dir_name} → {output_file}")
    
    successful = sum(1 for _, _, success in results if success)
    print(f"\nCompleted: {successful}/{len(directories)} directories")

if __name__ == '__main__':
    main()
