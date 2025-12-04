---
name: query-kb
description: Query the local knowledge base. Use for searching notes, asking questions about documents, or building a personal knowledge system.
allowed-tools: mcp__dh-tools__kb_ingest, mcp__dh-tools__kb_search, mcp__dh-tools__kb_query, mcp__dh-tools__kb_list, mcp__dh-tools__kb_clear
---

# Knowledge Base

## MCP Tools

### `kb_ingest` — Index documents

```
mcp__dh-tools__kb_ingest(notes_dir="/path/to/documents")
```

- Incremental: only processes new/modified files
- Supports: Markdown, PDF, Word, CSV, JSON, plain text
- Default: indexes `apps/knowledge-base/notes/`

### `kb_search` — Semantic search (no LLM)

```
mcp__dh-tools__kb_search(query="search terms", top_k=5)
```

- Fast, local-only
- Returns relevant chunks with similarity scores

### `kb_query` — Q&A with LLM

```
mcp__dh-tools__kb_query(question="What are the main themes?", top_k=3)
```

- Requires: llama-server on port 8080
- Retrieves context → generates answer

### `kb_list` — List indexed documents

```
mcp__dh-tools__kb_list()
```

### `kb_clear` — Reset the index

```
mcp__dh-tools__kb_clear()
```

- Clears all vectors and metadata
- Use before re-indexing fresh

## Typical Workflow

1. **Clear** (optional, for fresh start):
   ```
   kb_clear()
   ```

2. **Ingest** documents:
   ```
   kb_ingest()  # default notes/
   kb_ingest(notes_dir="/path/to/research")  # custom dir
   ```

3. **List** indexed files:
   ```
   kb_list()
   ```

4. **Search** for specific content:
   ```
   kb_search("OCR techniques")
   ```

5. **Query** for synthesis:
   ```
   kb_query("What themes appear across these documents?")
   ```

## Requirements

- First ingest downloads embedding model (~400MB)
- For `kb_query`: start llama-server first
  ```bash
  llama-server --model <path-to-gguf> --port 8080
  ```
