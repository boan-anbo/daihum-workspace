# Daihum Workspace

A scalable monorepo template for digital and AI humanities projects.

## What is This Workspace?

Given the special needs of coordinating research and digital components, this workspace demonstrates how to structure digital humanities projects using modern project management practices. Under each project, it contains three layers:

- **Research materials** (documents, notes, outputs)
- **Data** (raw and processed)
- **Code** (applications and libraries)

All organized in a way that is:

- Reproducible
- Maintainable
- Scalable
- AI-friendly

---

## Intended Uses

- To teach beginning students in DH a way to organize their research projects
- To be easily used and adapted for DH researchers

## Workspace Structure

```
dh_workspace/
├── .git/                       # Git version control
├── .gitignore                  # Files to ignore in git
├── README.md                   # This file
├── AGENTS.md                   # Instructions for AI agents
│
├── .agents/                    # AI agent skills and examples
│   ├── skills/                 # Reusable skill definitions
│   │   ├── grammar-check.md
│   │   ├── track-changes.md
│   │   ├── entity-extraction.md
│   │   └── ...
│   └── examples/               # Example workspaces for demos
│
├── apps/                       # Workspace-wide applications
│   ├── mcp-demo/               # MCP server demo (Python/FastAPI)
│   └── knowledge-base/         # Local RAG system (LlamaIndex)
│
└── projects/                   # Container for research projects
    └── [project_name]/         # Template (copy for new projects)
        ├── research/           # Research layer
        │   ├── design/         # Design doc + research journal
        │   ├── literature/     # Bibliography, references
        │   ├── drafts/         # Working drafts
        │   └── outputs/        # Final outputs
        ├── data/               # Data layer
        │   ├── raw/            # Original data (NEVER edit!)
        │   └── processed/      # Cleaned/processed data
        └── code/               # Code layer
            ├── apps/           # Project-specific apps
            └── libs/           # Reusable libraries
```

---

## Key Concepts

### Monorepo Within Monorepo

This workspace uses a **monorepo within monorepo** structure:

1. **Outer monorepo** (this workspace): Contains multiple research projects
2. **Inner monorepo** (each project's `code/` folder): Contains apps and libraries for that project

### Three-Layer Architecture

Each project has three interconnected layers:

1. **Research Layer** (`research/`): Design documents, journals, drafts, outputs, references
2. **Data Layer** (`data/`): Raw data and processed data
3. **Code Layer** (`code/`): Applications and libraries

---

## Getting Started

### For Users

1. Navigate to `projects/[project_name]/`
2. Read `research/design/design_doc.md` to understand project planning
3. Start your research journal in `research/design/research_journal.md`

### For AI Collaboration

1. Read `AGENTS.md` for workspace rules and available skills
2. Understand the project structure before making changes
3. Always maintain the three-layer architecture

---

## Quick Start Guide

### 1. Set Up Your Project

```bash
cd projects/[project_name]
```

### 2. Fill Out Your Design Document

Edit `research/design/design_doc.md` with your research plan.

### 3. Start Your Research Journal

Use `research/design/research_journal.md` to track your progress.

### 4. Organize Your Data

- Put original data in `data/raw/`
- Put processed data in `data/processed/`

### 5. Develop Your Code

- Put applications in `code/apps/`
- Put reusable libraries in `code/libs/`

---

## Project Guidelines

### Research Layer

- **design/**: Project design, planning documents, and research journal
- **literature/**: Bibliography and reference materials
- **drafts/**: Working drafts of papers and analyses
- **outputs/**: Final outputs (papers, visualizations, etc.)

### Data Layer

- **raw/**: Original, unmodified data
- **processed/**: Cleaned and processed data ready for analysis

### Code Layer

- **apps/**: Standalone applications
- **libs/**: Reusable libraries and modules

For the code layer, it's recommended you use a monorepo structure either at the root, or under the `code` with a repo manager of your choice such as NPM7+ or PNPM.

---

## Adding New Projects

To add a new project: copy the `projects/[project_name]/` folder and rename it to your new project name.

## Resources

- **Agent Instructions:** `AGENTS.md`
- **Skills:** `.agents/skills/`

---

## Claude Code Commands

This workspace includes custom slash commands for common DH workflows. Use them with Claude Code:

| Command | Description | Usage |
|---------|-------------|-------|
| `/grammar-check` | Check grammar and suggest improvements | `/grammar-check path/to/file.md` |
| `/track-changes` | Show git changes and explain modifications | `/track-changes path/to/file.md` |
| `/summarize-notes` | Create structured summary of research notes | `/summarize-notes path/to/notes/` |
| `/query-kb` | Query the local knowledge base | `/query-kb "What are the main themes?"` |

Commands are defined in `.claude/commands/`.

---

## Apps

### knowledge-base

Local RAG (Retrieval-Augmented Generation) system using LlamaIndex + llama.cpp. Query your research notes with AI - all processing happens locally.

```bash
cd apps/knowledge-base
uv sync
# See apps/knowledge-base/README.md for full setup
```

### mcp-demo

Example MCP server demonstrating tool integration with Claude Code.

```bash
cd apps/mcp-demo
uv run server.py
```

---

## Created by

Bo An
2025
