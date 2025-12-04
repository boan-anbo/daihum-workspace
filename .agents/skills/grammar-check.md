---
name: grammar-check
description: Check grammar, spelling, and phrasing in markdown files. Use when reviewing drafts, proofreading documents, or improving writing quality. Supports review mode (creates _checked.md) and apply mode (edits in place).
allowed-tools: Read, Edit, Write, Glob
---

## Instructions

When invoked, parse the arguments to determine:

- **File path**: The file to check
- **Mode**: Review (default) or Apply (if "apply" is in arguments)

### Steps

1. Read the specified file
2. Analyze the content for:
   - Grammar errors
   - Spelling mistakes
   - Awkward phrasing
   - Clarity issues
3. Present findings in a structured table
4. Output the corrected version based on mode

### Output Format

Present issues found:

| Line | Original | Suggested Fix | Explanation |
|------|----------|---------------|-------------|
| n    | text     | corrected     | why         |

Provide a brief summary of overall writing quality.

### Modes

**Review mode** (default):

- Create a new file with `_checked.md` suffix
- Example: `draft.md` → `draft_checked.md`

**Apply mode** (when "apply" in arguments):

- Edit the original file directly
- Still display the issues table for learning

## Examples

User says: "Check grammar in notes/draft.md"
→ Read notes/draft.md, show issues, write notes/draft_checked.md

User says: "Grammar check research/paper.md apply"
→ Read research/paper.md, show issues, edit file in place

## Best Practices

- Be constructive and educational
- Explain *why* each suggestion improves the text
- Preserve the author's voice and intent
- Focus on clarity and correctness, not style preferences
- For ambiguous cases, suggest rather than prescribe
