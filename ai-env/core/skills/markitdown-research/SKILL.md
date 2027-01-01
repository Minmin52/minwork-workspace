---
name: markitdown-research
description: >-
  Use this skill when reading, researching, or referencing non-plain-text documents
  or web sources (PDF, DOCX, XLSX, PPTX, HTML, EPUB, or URLs). Converts sources to
  temporary Markdown with MarkItDown for low-token selective reading, distills
  reusable insights into the project vault after confirmation, and deletes temp files.
---

# MarkItDown Research & Vault Distillation

Convert rich or binary sources to temporary Markdown before reading them, minimize context tokens through selective reading, keep durable knowledge distilled in the project vault, and clean up temporary files when finished.

## Steps

### 1. Triage the source
- **Convert with MarkItDown**: PDF, DOCX, DOC, PPTX, XLSX, XLS, HTML, EPUB, CSV/XML exports with heavy formatting, images with text (when supported), or web URLs.
- **Skip conversion**: Files already in `.md`, `.txt`, `.json`, `.yaml`, `.toml`, or source code. Read them directly.
- Never modify or overwrite the original source file.

### 2. Create an ephemeral temp directory
- Put temporary `.md` outputs outside any Git repository:
  - Prefer the active conversation scratch directory (if available) or `$env:TEMP\ai-research-md\<short-topic-slug>\`.
- Use clear, collision-free filenames (for example, `01-source-name.md`).

### 3. Convert with MarkItDown
Use the CLI first so the full converted output stays on disk instead of filling chat context. Try in this order:

1. `markitdown` on `PATH` (if available):
   ```powershell
   markitdown "<source-path-or-url>" -o "<temp-dir>\<name>.md"
   ```
2. Known local Antigravity tool executable:
   ```powershell
   & "D:\Antigravity\tools\bin\markitdown.exe" "<source-path-or-url>" -o "<temp-dir>\<name>.md"
   ```
3. `uvx markitdown` (if `markitdown` is not installed locally).
4. **Fallback — MarkItDown MCP (`convert_to_markdown`)**: Use this if the CLI is unavailable or blocked. Pass an `http:`, `https:`, `file:`, or `data:` URI. If the returned text is large, save it to `<temp-dir>\<name>.md` when further inspection is needed.
5. **Web fallback**: If a web page fails to convert cleanly or is heavily noisy/JS-rendered, fall back to `defuddle` (if installed) or the browser subagent.

Verify the output file exists and is non-empty before proceeding.

### 4. Read selectively to save tokens
- Do **not** read an entire long converted `.md` file into context at once.
- Search for headings (`^#{1,3} `) or keywords first, then read only the relevant line ranges.
- Track provenance while reading: exact source title/filename, URL or relative path, version/revision/date, and section/table/page references for key claims.
- Keep notes strictly in mind for facts vs. assumptions vs. unverified claims.

### 5. Evaluate, distill, and confirm before vault ingestion
Decide whether the source is **ephemeral** (one-off lookup) or **reusable** (important reference, framework, standard, architecture note, or decision input for project development).

- **If ephemeral**: Do not write anything to the project. Proceed to Step 6.
- **If reusable**:
  1. Locate the project vault (check project `AGENTS.md`, `START_HERE.md`, index files, or `.obsidian/` folders).
  2. Read the target vault's index, access, and placement rules before proposing a destination. (If the project has multiple vaults, choose the one that matches the source's purpose.)
  3. **If the project has no vault**: Ask the user where to store it, or propose `docs/references/` as a default.
  4. Never dump the raw converted `.md` verbatim into the vault. Distill it into a concise note containing:
     - **YAML frontmatter** (title, source, date/version, tags, status) matching the vault's conventions.
     - **Summary** (2–5 sentences covering why it matters to the project).
     - **Key takeaways** (bulleted, verified facts, methods, thresholds, or decisions).
     - **Open questions / limits** (scope boundaries, caveats, or unverified points).
     - **Provenance & links** (path/URL to canonical original, section/page refs, relevant vault wikilinks).
  5. **Ask the user for brief confirmation** before creating or editing vault notes (show target path, note title, and key points to be saved).

### 6. Clean up temporary files
- After research completes (and any approved distilled note is written to the vault), delete the temporary research directory:
  ```powershell
  Remove-Item -LiteralPath "<temp-dir>" -Recurse -Force
  ```
- Verify that the temporary directory no longer exists and that no stray `.md` research outputs remain inside the repository working tree.
