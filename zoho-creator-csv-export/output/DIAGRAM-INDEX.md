# Mermaid ERD Diagrams - Navigation Guide

## Problem: Full Diagram Too Wide! 

The full diagram with all 418 entities is too wide to view comfortably. Here are **viewable alternatives**:

## ✅ Recommended: Chunked Diagrams (Best for Viewing)

**Location**: `output/mermaid-diagrams-chunked/`

These diagrams are split into manageable chunks of **25 entities each** - much easier to view!

### Quick Access:
- **Index**: [schema-mermaid-INDEX.md](mermaid-diagrams-chunked/schema-mermaid-INDEX.md)
- **Streetwell** (49 entities): 
  - [Part 1](mermaid-diagrams-chunked/schema-mermaid-streetwell-part1.md) - 25 entities
  - [Part 2](mermaid-diagrams-chunked/schema-mermaid-streetwell-part2.md) - 24 entities
- **Jobs-CSV** (287 entities): 12 parts (see index)
- **Rising-Beta** (60 entities): 3 parts (see index)
- **Hash-Tag-Task-Manager** (15 entities): [Single file](mermaid-diagrams-chunked/schema-mermaid-hash_tag_task_manager.md)
- **Punch-In-Out** (7 entities): [Single file](mermaid-diagrams-chunked/schema-mermaid-punch_in_out.md)

## Alternative: Application-Specific Diagrams

**Location**: `output/mermaid-diagrams/`

Separate diagrams for each application (no chunking):
- [Index](mermaid-diagrams/schema-mermaid-INDEX.md)
- [Streetwell](mermaid-diagrams/schema-mermaid-streetwell.md) - 49 entities
- [Jobs-CSV](mermaid-diagrams/schema-mermaid-jobs_csv.md) - 287 entities (still large!)
- [Rising-Beta](mermaid-diagrams/schema-mermaid-rising_beta.md) - 60 entities
- [Hash-Tag-Task-Manager](mermaid-diagrams/schema-mermaid-hash_tag_task_manager.md) - 15 entities
- [Punch-In-Out](mermaid-diagrams/schema-mermaid-punch_in_out.md) - 7 entities

## Full Diagram (Reference Only)

**Location**: `output/schema-mermaid-erd-FULL.md`

⚠️ **Warning**: This file contains all 418 entities and is very wide. Use for reference only.

## Summary

| File Type | Entities per File | Best For |
|-----------|------------------|----------|
| **Chunked** | 25 max | ✅ **Best viewing experience** |
| Application-specific | 7-287 | Good for single app focus |
| Full diagram | 418 | Reference only (too wide) |

## How to Generate More Diagrams

```bash
# Generate chunked diagrams (25 entities each)
python generate_mermaid_chunked.py --max-entities 25

# Generate application-specific diagrams
python generate_mermaid_split.py

# Generate full diagram (not recommended - too wide!)
python generate_mermaid_standalone.py --input output/schema-complete.json --output output/schema-mermaid-erd-FULL.md
```
