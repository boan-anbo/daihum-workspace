---
name: track-changes
description: Show and explain file changes using git. Use when reviewing modifications, understanding what changed, checking uncommitted work, or getting commit message suggestions.
allowed-tools: Bash, Read
---

## Instructions

Analyze changes for the specified file using git.

### Steps

1. Run `git diff` to check uncommitted changes
2. If no uncommitted changes, show recent history with `git log --oneline -5`
3. Explain each change in plain, accessible language

### Output Format

**Changes Overview**

Brief summary of what was modified.

**Detailed Changes**

For each significant change:

- **What changed**: Description of the modification
- **Why it matters**: Impact or purpose of the change
- **Lines affected**: Specific line numbers

**Commit Suggestion**

If uncommitted changes exist, suggest a message:

```
<type>: <description>
```

Types: feat, fix, docs, refactor, style, test

## Examples

User says: "What changed in notes/research.md"
→ Run git diff, explain modifications, suggest commit message

User says: "Track changes in my thesis draft"
→ Show uncommitted edits with plain-language explanations

User says: "Show recent changes to this project"
→ Display git log, summarize each commit's purpose

## Best Practices

- Focus on semantic changes, not whitespace
- Group related changes together
- Use language appropriate for humanities researchers
- Highlight additions, deletions, and modifications clearly
