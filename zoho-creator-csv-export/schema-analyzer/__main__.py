"""Command-line interface for schema analyzer."""

import argparse
import sys
from pathlib import Path

from .analyzer import SchemaAnalyzer
from .output_generator import (
    generate_analysis_report,
    generate_erd_text,
    generate_json_schema,
    generate_markdown_summary,
)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Analyze Zoho Creator JSON exports and generate schema documentation"
    )
    parser.add_argument(
        "--input-dir",
        type=str,
        default="creator_csvs",
        help="Input directory containing JSON files (default: creator_csvs)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output",
        help="Output directory for generated files (default: output)",
    )
    parser.add_argument(
        "--format",
        choices=["json", "markdown", "both"],
        default="both",
        help="Output format (default: both)",
    )

    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    if not input_dir.exists():
        print(f"Error: Input directory does not exist: {input_dir}")
        sys.exit(1)

    print(f"Analyzing schema from: {input_dir}")
    print(f"Output directory: {output_dir}")
    print("")

    try:
        # Create analyzer
        analyzer = SchemaAnalyzer(input_dir)

        # Analyze all files
        schema = analyzer.analyze_all_files()

        # Validate schema
        validation_errors = analyzer.validate_schema(schema)
        if validation_errors:
            print(f"\nWarning: {len(validation_errors)} validation errors found:")
            for error in validation_errors[:10]:  # Show first 10
                print(f"  - {error}")
            if len(validation_errors) > 10:
                print(f"  ... and {len(validation_errors) - 10} more")

        # Generate outputs
        print("\nGenerating output files...")

        if args.format in ("json", "both"):
            json_path = output_dir / "schema-complete.json"
            generate_json_schema(schema, json_path)
            print(f"  ✓ Generated: {json_path}")

        if args.format in ("markdown", "both"):
            md_path = output_dir / "schema-summary.md"
            generate_markdown_summary(schema, md_path)
            print(f"  ✓ Generated: {md_path}")

            erd_path = output_dir / "schema-erd.md"
            generate_erd_text(schema, erd_path)
            print(f"  ✓ Generated: {erd_path}")

            report_path = output_dir / "schema-analysis-report.md"
            generate_analysis_report(schema, report_path)
            print(f"  ✓ Generated: {report_path}")

        print("\n✓ Analysis complete!")
        print(f"\nStatistics:")
        stats = schema.statistics
        print(f"  - Entities: {stats.get('total_entities', 0)}")
        print(f"  - Fields: {stats.get('total_fields', 0)}")
        print(f"  - Relationships: {stats.get('total_relationships', 0)}")
        print(f"  - Records: {stats.get('total_records', 0):,}")

        if analyzer.errors:
            print(f"\n⚠ {len(analyzer.errors)} errors occurred during processing")
            error_file = output_dir / "errors.log"
            with open(error_file, "w", encoding="utf-8") as f:
                for error in analyzer.errors:
                    f.write(f"{error}\n")
            print(f"  Errors logged to: {error_file}")

    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        import traceback

        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
