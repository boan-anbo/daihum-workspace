---
name: dh-tools
description: Extend the DH Tools MCP server with new tools. Use when adding custom tools for humanities research.
---

# DH Tools MCP Server

## Location

`mcp-demo/server.py`

## Adding New Tools

Use the `@mcp.tool` decorator:

```python
@mcp.tool
def my_tool(param: Annotated[str, Field(description="...")]) -> dict:
    """Docstring becomes the tool description for agents."""
    return {"result": "..."}
```

## Documentation

- [FastMCP](https://github.com/jlowin/fastmcp) — the framework we use
- PEP 723 inline metadata for dependencies
