#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["fastapi", "fastapi-mcp", "uvicorn", "pypdf"]
# ///
"""
Minimal MCP + FastAPI Demo for Digital Humanities

Run with:
    uv run server.py
    # or: pip install fastapi fastapi-mcp uvicorn pypdf && python server.py

Then:
    - Swagger UI: http://localhost:8321/docs
    - MCP endpoint: http://localhost:8321/mcp
"""

from fastapi import FastAPI, HTTPException
from fastapi_mcp import FastApiMCP
from pathlib import Path

app = FastAPI(
    title="DH Tools API",
    description="Simple tools for Digital Humanities research",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    """Check if the server is running."""
    return {"status": "ok"}


@app.get("/extract_pdf")
async def extract_pdf(file_path: str) -> dict:
    """
    Extract text content from a PDF file.

    Args:
        file_path: Path to the PDF file

    Returns:
        Dictionary with page count and extracted text
    """
    path = Path(file_path)

    if not path.exists():
        raise HTTPException(status_code=404, detail=f"File not found: {file_path}")

    if not path.suffix.lower() == ".pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")

    try:
        from pypdf import PdfReader

        reader = PdfReader(path)
        pages = []

        for i, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            pages.append({
                "page": i + 1,
                "text": text.strip()
            })

        return {
            "file": str(path),
            "page_count": len(pages),
            "pages": pages
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading PDF: {str(e)}")


@app.get("/word_count")
async def word_count(text: str) -> dict:
    """
    Count words and characters in text.

    Works with Chinese, English, or mixed text.

    Args:
        text: The text to analyze

    Returns:
        Dictionary with character count, word count, and line count
    """
    import re

    # Character count (excluding whitespace)
    char_count = len(re.sub(r'\s', '', text))

    # Word count (handles both English words and Chinese characters)
    # English words
    english_words = len(re.findall(r'[a-zA-Z]+', text))
    # Chinese characters (each character is a "word")
    chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))

    word_count = english_words + chinese_chars

    # Line count
    line_count = len(text.splitlines()) if text else 0

    return {
        "characters": char_count,
        "words": word_count,
        "lines": line_count,
        "english_words": english_words,
        "chinese_characters": chinese_chars
    }


# Create MCP server from FastAPI app
mcp = FastApiMCP(
    app,
    name="DH Tools MCP",
    describe_all_responses=True,
    describe_full_response_schema=True,
)

# Mount MCP endpoint
mcp.mount_http()  # Available at /mcp


if __name__ == "__main__":
    import uvicorn

    print("\n" + "=" * 50)
    print("DH Tools Server")
    print("=" * 50)
    print("\nEndpoints:")
    print("  - Swagger UI:  http://localhost:8321/docs")
    print("  - OpenAPI:     http://localhost:8321/openapi.json")
    print("  - MCP:         http://localhost:8321/mcp")
    print("\nPress Ctrl+C to stop\n")

    uvicorn.run(app, host="0.0.0.0", port=8321)
