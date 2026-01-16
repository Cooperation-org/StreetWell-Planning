# Zoho Creator CSV Export

Download all Zoho Creator reports as CSV files using OAuth authentication.

## Setup

**Quick Setup (Windows PowerShell):**
```powershell
.\setup.ps1
```

**Manual Setup:**

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure environment variables:**
   
   **Option 1: Using .env file (recommended)**
   
   Copy `.env.example` to `.env` and fill in your Zoho credentials:
   ```bash
   # Windows PowerShell
   Copy-Item .env.example .env
   ```
   
   Then edit `.env` with your actual values.
   
   **Option 2: Set environment variables directly:**
   ```bash
   # Windows PowerShell
   $env:ZOHO_DC="com"
   $env:ZOHO_CLIENT_ID="your_client_id"
   $env:ZOHO_CLIENT_SECRET="your_client_secret"
   $env:ZOHO_REFRESH_TOKEN="your_refresh_token"
   $env:ZOHO_CREATOR_OWNER="your_owner_name"
   $env:OUT_DIR="./creator_csvs"
   ```

## Required Environment Variables

- `ZOHO_CLIENT_ID` - Your Zoho OAuth client ID
- `ZOHO_CLIENT_SECRET` - Your Zoho OAuth client secret
- `ZOHO_REFRESH_TOKEN` - Your Zoho OAuth refresh token
- `ZOHO_CREATOR_OWNER` - Your Zoho Creator account owner/username

## Optional Environment Variables

- `ZOHO_DC` - Zoho data center (default: `com`). Options: `com`, `eu`, `in`, `com.au`, `jp`
- `OUT_DIR` - Output directory for CSV files (default: `./creator_csvs`)

## Finding Your ZOHO_CREATOR_OWNER

Open any Zoho Creator app and look at the URL. It typically looks like:
```
https://creator.zoho.com/api/v2/<OWNER>/<APP_NAME>/...
```

The `<OWNER>` part is what you need for `ZOHO_CREATOR_OWNER`.

## Usage

```bash
npm start
```

Or directly:
```bash
node download_all_creator_csvs.js
```

## Output

The script will:
1. Authenticate using your refresh token
2. List all Zoho Creator applications
3. List all reports in each application
4. Download each report as a CSV file

CSV files are organized by application in the output directory:
```
creator_csvs/
  ├── app_name_1/
  │   ├── report1.csv
  │   └── report2.csv
  └── app_name_2/
      └── report1.csv
```

## Notes

- Uses OAuth refresh token flow (safe, official method)
- Automatically handles authentication token refresh
- Creates organized folder structure by application
- Provides summary of downloads and failures
- Safe filename sanitization for file system compatibility

---

## Schema Analysis

After downloading the CSV files (which are actually JSON exports), you can analyze the complete schema with relationships using the Python schema analyzer.

### Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the schema analyzer:**
   ```bash
   python -m schema_analyzer --input-dir creator_csvs --output-dir output
   ```

### Options

- `--input-dir`: Directory containing JSON files (default: `creator_csvs`)
- `--output-dir`: Output directory for generated files (default: `output`)
- `--format`: Output format - `json`, `markdown`, or `both` (default: `both`)

### Output Files

The analyzer generates the following files in the output directory:

- **`schema-complete.json`**: Complete schema with all entities, fields, and relationships in JSON format
- **`schema-summary.md`**: Human-readable markdown documentation with all entities and fields
- **`schema-erd.md`**: Entity Relationship Diagram in Mermaid and PlantUML formats
- **`schema-analysis-report.md`**: Detailed statistics and analysis report

### Features

- **Automatic Field Detection**: Extracts all fields from all JSON files
- **Data Type Inference**: Automatically infers data types (string, integer, float, date, datetime, boolean, foreign key)
- **Relationship Detection**: Identifies foreign key relationships between entities
- **Cardinality Detection**: Infers one-to-one, one-to-many, and many-to-many relationships
- **Statistics**: Generates comprehensive statistics about entities, fields, and relationships
- **Multiple Output Formats**: JSON for programmatic use, Markdown for documentation

### Example Usage

```bash
# Analyze all files and generate all outputs
python -m schema_analyzer --input-dir creator_csvs --output-dir output

# Generate only JSON output
python -m schema_analyzer --input-dir creator_csvs --output-dir output --format json

# Generate only markdown output
python -m schema_analyzer --input-dir creator_csvs --output-dir output --format markdown
```

### Testing

Run the test suite:

```bash
pytest tests/ -v
```

Run with coverage:

```bash
pytest tests/ -v --cov=schema-analyzer
```

---

## Mermaid ERD Diagram Generation

Generate visual Entity Relationship Diagrams (ERD) from the schema JSON using Mermaid syntax.

### Quick Start

```bash
# Generate full diagram (all 418 entities)
python generate_mermaid_standalone.py --input output/schema-complete.json --output output/schema-mermaid-erd.md

# Generate filtered diagram (first 50 entities)
python generate_mermaid_standalone.py --input output/schema-complete.json --output output/schema-mermaid-erd.md --max-entities 50

# Generate diagram for specific application
python generate_mermaid_standalone.py --input output/schema-complete.json --output output/schema-mermaid-streetwell.md --filter-app streetwell

# Generate grouped by application
python generate_mermaid_standalone.py --input output/schema-complete.json --output output/schema-mermaid-grouped.md --group-by-app
```

### Options

- `--input`: Input JSON schema file (default: `output/schema-complete.json`)
- `--output`: Output markdown file (default: `output/schema-mermaid-erd.md`)
- `--group-by-app`: Group entities by application
- `--filter-app`: Filter to specific application (e.g., `streetwell`, `hash-tag-task-manager`)
- `--max-entities`: Limit number of entities shown (useful for large schemas)
- `--only-relationships`: Only show entities that have relationships

### Output

The generated markdown file contains a Mermaid ERD diagram that can be viewed in:
- GitHub/GitLab (renders automatically)
- VS Code (with Mermaid extension)
- Most markdown viewers with Mermaid support
- Online Mermaid editors (copy/paste the diagram code)

### Features

- **Entity Visualization**: All entities with key fields, data types, and keys (PK, FK)
- **Relationship Mapping**: All 640 relationships with proper cardinality notation
- **Filtering Options**: Filter by application, limit entities, focus on relationships
- **Grouping**: Group entities by application for better organization
- **Valid Mermaid Syntax**: Generates syntax that renders correctly in all Mermaid viewers
