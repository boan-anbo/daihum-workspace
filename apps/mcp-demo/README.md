# DH Tools - MCP + FastAPI Demo

A minimal example showing how to create a server that provides:
- **REST API** with Swagger documentation
- **MCP interface** for AI assistants like Claude

## Quick Start

### Option 1: Using uv (recommended)

```bash
uv run server.py
```

### Option 2: Using pip

```bash
pip install fastapi fastapi-mcp uvicorn pypdf
python server.py
```

## Endpoints

Once running, you can access:

| Endpoint | URL | Description |
|----------|-----|-------------|
| Swagger UI | http://localhost:8000/docs | Interactive API documentation |
| OpenAPI Spec | http://localhost:8000/openapi.json | OpenAPI/Swagger JSON |
| MCP | http://localhost:8000/mcp | MCP endpoint for AI assistants |

## Available Tools

### 1. Extract PDF (`/extract_pdf`)

Extract text content from a PDF file.

```bash
curl "http://localhost:8000/extract_pdf?file_path=/path/to/document.pdf"
```

### 2. Word Count (`/word_count`)

Count words and characters in text (supports Chinese and English).

```bash
curl "http://localhost:8000/word_count?text=Hello%20World"
```

## Connecting Claude Desktop

Add to your Claude Desktop config (`~/.config/claude/claude_desktop_config.json` on Mac/Linux):

```json
{
  "mcpServers": {
    "dh-tools": {
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

Then restart Claude Desktop. The tools will be available for Claude to use.

## How It Works

This demo uses:
- **FastAPI** - Modern Python web framework with automatic OpenAPI generation
- **fastapi-mcp** - Wrapper that exposes FastAPI endpoints as MCP tools
- **pypdf** - PDF text extraction

The key insight is that the same code provides both:
1. A traditional REST API (for web apps, scripts, etc.)
2. An MCP interface (for AI assistants)

This is the **programmatic vs agent-based** approach discussed in the workshop - you write the API once, and it works for both humans and AI.
