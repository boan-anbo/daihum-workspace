# Local Knowledge Base

Query your research notes with AI — all running locally on your machine.

## Quick Start

```bash
# 1. Install dependencies
uv sync

# 2. Add your documents to ./notes/

# 3. Ingest (no LLM needed)
uv run python knowledge_base.py ingest

# 4. Search (no LLM needed)
uv run python knowledge_base.py search "methodology"

# 5. Query with LLM (requires llama-server)
llama-server --model ~/models/llama/Qwen3VL-8B-Instruct-Q4_K_M.gguf --port 8080
uv run python knowledge_base.py query "What are the main themes?"
```

## Commands

| Command | Description | LLM Required |
|---------|-------------|--------------|
| `ingest` | Index documents from `./notes/` | No |
| `search <query>` | Semantic search, returns relevant chunks | No |
| `query <question>` | Ask a question, get generated answer | Yes |

## Incremental Ingestion

The `ingest` command is **incremental**:
- Only new/modified files are processed
- Unchanged files are skipped (using hash cache)
- Just run `ingest` again when you add new notes

```bash
# Add new notes, then:
uv run python knowledge_base.py ingest
# → Only processes the new files
```

## How It Works

1. **Ingestion**: Documents → chunks → embeddings → stored in `./storage/`
2. **Search**: Query → embedding → find similar chunks
3. **Query**: Search + LLM generates answer from context

## Supported Formats

- Markdown (`.md`)
- Plain text (`.txt`)
- PDF (`.pdf`)
- Word documents (`.docx`)
- CSV (`.csv`)
- JSON (`.json`)

## Troubleshooting

**"No index found"**
- Run `ingest` first to build the index

**"Cannot connect to llama-server"** (only for `query` command)
- Start llama-server: `llama-server --model <path> --port 8080`

**Slow first run**
- Embedding model (~400MB) downloads on first use
