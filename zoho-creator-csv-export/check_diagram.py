"""Check diagram completeness."""

import json
import re
from pathlib import Path

# Load schema
with open('output/schema-complete.json', 'r', encoding='utf-8') as f:
    schema = json.load(f)

print(f"Schema has {len(schema['entities'])} entities and {len(schema['relationships'])} relationships\n")

# Check FULL diagram
with open('output/schema-mermaid-erd-FULL.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all entity definitions
entity_pattern = r'^\s+(\w+)\s+\{'
entities_in_diagram = re.findall(entity_pattern, content, re.MULTILINE)
unique_entities = set(entities_in_diagram)

print(f"Diagram file: schema-mermaid-erd-FULL.md")
print(f"Unique entity names found: {len(unique_entities)}")
print(f"Entity blocks (by counting {{): {content.count('{') - content.count('||--')}")
print(f"Relationships found: {content.count('||--')}")
print(f"\nFirst 20 entities in diagram:")
for i, e in enumerate(sorted(list(unique_entities))[:20], 1):
    print(f"  {i}. {e}")

# Check if we're missing entities
print(f"\nChecking if all schema entities are represented...")
schema_entity_keys = list(schema['entities'].keys())
print(f"Schema has {len(schema_entity_keys)} entity keys")
print(f"Diagram has {len(unique_entities)} unique entity names")

# The diagram should have all entities, but entity names are sanitized
# So we can't do a direct match, but we can verify the count is reasonable
