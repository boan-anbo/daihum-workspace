---
name: extract-annotations
description: Extract PDF annotations (highlights, comments, notes). Writes directly to file. Use when extracting reading notes from PDFs.
allowed-tools: mcp__dh-tools__extract_annotations
---

# Extract Annotations

## Usage

```
mcp__dh-tools__extract_annotations(
    file_path="/path/to/doc.pdf",
    output_path="/path/to/doc.annotations.md",
    format="markdown"
)
```

**Parameters:**
- `file_path` — source PDF
- `output_path` — writes directly to file (bypasses agent)
- `format` — `markdown` (default) or `json`

## Default Behavior

Output `<sourcefile>.annotations.md` next to source PDF.
