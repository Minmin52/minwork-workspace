---
name: source-harvester
description: Harvest read-only input data from local repositories/Obsidian vaults, PDF/Office/Web documents (via markitdown/defuddle), external GitHub repos (via gh), and YouTube video transcripts while recording verifiable provenance in provenance.json and SOURCES.md. Use before authoring any teaching or coaching deliverable.
---

# Read-Only Source Harvester (`source-harvester`)

Gather source material safely without modifying external repositories, and record exact provenance so every claim in a lesson can be traced back to its original.

## 4 Approved Input Channels

1. **Local Repositories & Obsidian Vaults (`D:\Workspace\repos\*`, `D:\Workspace\local\*`)**
   - Strictly read-only. Never write, move, or delete files inside source repositories.
   - Record repo path, Git branch, commit SHA (`git rev-parse HEAD`), relative file path, and section/cell range.
2. **Loose Documents & Web URLs (PDF, DOCX, XLSX, PPTX, HTML, URLs)**
   - Convert to Markdown into `D:\Workspace\local\coach-studio\sources-cache\` using `markitdown <input> -o <cache.md>` (or `defuddle` for web articles).
   - Read selectively from the converted Markdown and delete temporary cache files once drafting finishes.
3. **External GitHub Repositories**
   - Inspect files, READMEs, and releases via `gh` CLI (e.g., `gh api repos/<owner>/<repo>/contents/<path>`).
   - Record the repository URL, ref/commit SHA, and path.
4. **YouTube Video Transcripts**
   - Fetch timestamped `[MM:SS]` transcripts into `D:\Workspace\local\coach-studio\sources-cache\` using:
     ```powershell
     uv run plugins/coach-pedagogy/skills/source-harvester/scripts/fetch_youtube_transcript.py `
       --url "<youtube-url-or-id>" `
       --langs vi,en `
       --out "D:\Workspace\local\coach-studio\sources-cache\<slug>.md"
     ```
   - Cite exact `[MM:SS]` ranges when summarizing video claims.

## Record Provenance

After reading each source (or introducing synthetic classroom numbers), append it to the deliverable folder:

```powershell
python plugins/coach-pedagogy/skills/source-harvester/scripts/record_provenance.py `
  --dir "<output-folder>" `
  --type local-repo `
  --id SRC-01 `
  --title "Procurement Vault Overview" `
  --path "D:\Workspace\repos\procurements\START_HERE.md" `
  --section "Vault index"
```

Pass `--simulated` whenever recording synthetic/mock teaching data so `SOURCES.md` clearly flags it as `[SIMULATED DATA]`.
