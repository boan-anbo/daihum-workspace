---
name: entity-extraction
description: Extract named entities from literary texts. Outputs to JSON, YAML, CSV, SQLite, RDF/JSON-LD, or spaCy spans.
allowed-tools: Read, Glob, Write, Bash
---

# Entity Extraction

## Critical Rule

**ONLY extract information explicitly present in the source text.**

- NO external knowledge
- NO inference beyond what's written
- NO translated names unless in original
- If uncertain, mark `"inferred": true`

## Domain Model

```json
{
  "name": "str",
  "aliases": ["only names appearing in text"],
  "entity_type": "CHARACTER | LOCATION | OBJECT | EVENT | TITLE",
  "role": "protagonist | antagonist | supporting | mentioned",
  "context": "original sentence(s) where entity appears — verbatim quote",
  "mention_count": 0,
  "attributes": ["only explicit descriptions from text"],
  "relationships": {"name": "relationship"},
  "inferred": false,
  "source_reference": "work, chapter"
}
```

## Output

**Default:** Write `<sourcefile>.json` next to source file.

Example: `doc.md` → `doc.json`

Other formats on request:
- **YAML** → `.yaml`
- **CSV** → `.csv` (flatten lists with `|`)
- **SQLite** → `.db`
- **RDF/JSON-LD** → `.jsonld`
- **spaCy spans** → `.spacy.json`

## Validation

Required: `name`, `entity_type`, `context`

Mark `"inferred": true` for any information not explicitly stated.
