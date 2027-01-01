"""Deterministic per-profile validators returning actionable agent-parseable JSON remediation."""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

from .contracts import TargetContract, default_ai_env_root, validate_contract_schema

GRAPHIFY_PY = Path(r"D:\Antigravity\tools\uv-tools\graphifyy\Scripts\python.exe")
TOOL_SCOPE_BLOCK = re.compile(r"<!-- BEGIN AI-ENV TOOL SCOPE -->.*?<!-- END AI-ENV TOOL SCOPE -->", re.S)
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEX16 = re.compile(r"^[0-9a-f]{16}$")


def _issue(code: str, repo: str, file_ref: str, invariant: str, why: str, fix: str) -> dict:
    return {
        "code": code,
        "repo": repo,
        "file": file_ref,
        "violated_invariant": invariant,
        "why": why,
        "fix_command_or_edit": fix,
    }


def _check_agents_and_handoff(c: TargetContract) -> list[dict]:
    issues = []
    agents = c.root / c.data["agents_file"]
    max_lines = int(c.data.get("agents_max_lines", 100))
    if not agents.is_file():
        issues.append(_issue("AGENTS_MISSING", c.name, c.data["agents_file"], "AGENTS.md must exist", "Missing entry map file.", f"Create {agents}."))
    else:
        lines = agents.read_text(encoding="utf-8").splitlines()
        if len(lines) > max_lines:
            issues.append(_issue("AGENTS_TOO_LONG", c.name, c.data["agents_file"], f"AGENTS.md <= {max_lines} lines", f"Found {len(lines)} lines.", "Move detailed procedures into repo-scoped skills or docs/ and keep AGENTS.md a lean map."))

    handoff = c.root / c.data["handoff_file"]
    max_bytes = int(c.data.get("handoff_max_bytes", 2048))
    if not handoff.is_file():
        issues.append(_issue("HANDOFF_MISSING", c.name, c.data["handoff_file"], "Rolling handoff must exist", "Missing continuity file.", f"Create {handoff}."))
    else:
        size = len(handoff.read_bytes())
        if size > max_bytes:
            issues.append(_issue("HANDOFF_TOO_LARGE", c.name, c.data["handoff_file"], f"Handoff <= {max_bytes} bytes", f"Found {size} bytes.", "Archive completed milestones to Records/Delivery_History.md and trim handoff <= 2 KB."))

    goal_rel = c.data.get("goal_file")
    if goal_rel and not (c.root / goal_rel).is_file():
        issues.append(_issue("GOAL_MISSING", c.name, goal_rel, "GOAL.md must exist", "Missing durable acceptance criteria.", f"Create {c.root / goal_rel}."))
    return issues


def _check_ste_lint(c: TargetContract, ai_env_root: Path) -> list[dict]:
    files = c.data.get("ste_lint_files") or []
    if not files:
        return []
    linter = ai_env_root / "core/skills/asd-ste100/scripts/ste-lint.py"
    if not linter.is_file():
        return [_issue("STE_LINTER_MISSING", c.name, str(linter), "ste-lint.py must exist", "Missing STE100 linter.", "Restore core/skills/asd-ste100/scripts/ste-lint.py.")]
    issues = []
    for rel in files:
        fpath = c.root / rel
        if not fpath.is_file():
            issues.append(_issue("STE_FILE_MISSING", c.name, rel, "Configured STE lint file must exist", "File not found.", f"Create or remove {rel} from harness.json ste_lint_files."))
            continue
        cleaned = TOOL_SCOPE_BLOCK.sub("", fpath.read_text(encoding="utf-8"))
        res = subprocess.run(
            [sys.executable, "-B", str(linter), "--json"],
            input=cleaned, text=True, encoding="utf-8", errors="replace", capture_output=True
        )
        if res.returncode not in (0, 1):
            issues.append(_issue("STE_EXEC_ERROR", c.name, rel, "ste-lint.py must execute cleanly", res.stderr.strip(), "Inspect ste-lint.py output."))
            continue
        try:
            data = json.loads(res.stdout) if res.stdout.strip() else {}
            hard_count = data.get("hard_count", data.get("violations", 0))
            if isinstance(hard_count, list):
                hard_count = len(hard_count)
            # Fallback if ste-lint uses 'findings'
            if res.returncode == 1 and not hard_count:
                findings = [f for f in data.get("findings", []) if f.get("severity") != "advisory"]
                hard_count = len(findings) or 1
            if res.returncode == 1:
                sample = ""
                for f in data.get("findings", []):
                    if f.get("severity") != "advisory":
                        sample = f"L{f.get('line', '?')}: {f.get('rule', '')} - {f.get('message', '')}"
                        break
                issues.append(_issue("STE_HARD_VIOLATION", c.name, rel, "Zero hard STE100 violations", f"{hard_count} hard violation(s). {sample}".strip(), f"Rewrite flagged lines in {rel} and re-run ste-lint.py."))
        except json.JSONDecodeError:
            if res.returncode == 1:
                issues.append(_issue("STE_HARD_VIOLATION", c.name, rel, "Zero hard STE100 violations", res.stdout.strip()[:200], f"Rewrite flagged lines in {rel}."))
    return issues


def _check_markdown_links(c: TargetContract) -> list[dict]:
    issues = []
    for rel in c.data.get("link_check_files") or []:
        fpath = c.root / rel
        if not fpath.is_file():
            issues.append(_issue("LINK_FILE_MISSING", c.name, rel, "Checked doc must exist", "Missing file.", f"Create or fix path {rel} in harness.json."))
            continue
        text = fpath.read_text(encoding="utf-8")
        # Strip fenced code blocks to avoid false matches
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in MD_LINK.finditer(text):
            raw = m.group(1).strip()
            if raw.startswith("<") and raw.endswith(">"):
                raw = raw[1:-1]
            if not raw or raw.startswith(("#", "http://", "https://", "mailto:", "obsidian://", "conversation://")):
                continue
            if raw.startswith("file:///"):
                target = Path(unquote(raw[8:]).split("#", 1)[0])
                if not target.exists():
                    issues.append(_issue("BROKEN_FILE_LINK", c.name, rel, "file:/// link must resolve", f"Missing {target}", f"Update link '{raw}' in {rel}."))
            else:
                local_part = unquote(raw.split("#", 1)[0])
                if not local_part:
                    continue
                target = (fpath.parent / local_part).resolve()
                if not target.exists():
                    issues.append(_issue("BROKEN_REL_LINK", c.name, rel, "Relative link must resolve", f"Missing '{local_part}'", f"Update relative link '{raw}' in {rel}."))
    return issues


def _check_bases_and_canvases(c: TargetContract) -> list[dict]:
    issues = []
    for bdir_rel in c.data.get("bases_dirs") or []:
        bdir = c.root / bdir_rel
        if not bdir.is_dir():
            issues.append(_issue("BASES_DIR_MISSING", c.name, bdir_rel, "Configured bases_dirs must exist", "Missing folder.", f"Create {bdir_rel}."))
            continue
        for bf in sorted(bdir.glob("*.base")):
            txt = bf.read_text(encoding="utf-8")
            # Basic stdlib structural checks for Obsidian Bases
            if "views:" not in txt:
                issues.append(_issue("BASE_NO_VIEWS", c.name, str(bf.relative_to(c.root)), ".base must define views:", "Missing views block.", f"Add views: section to {bf.name}."))
            in_props = False
            for idx, ln in enumerate(txt.splitlines(), 1):
                if ln.startswith("properties:"):
                    in_props = True
                    continue
                if in_props:
                    if ln and not ln[0].isspace():
                        in_props = False
                    elif re.match(r"^  [a-zA-Z_][a-zA-Z0-9_]*:\s*$", ln):
                        key = ln.strip()[:-1]
                        if not key.startswith(("note.", "formula.", "file.")):
                            issues.append(_issue("BASE_PROP_PREFIX", c.name, f"{bf.relative_to(c.root)}:L{idx}", "Top-level properties keys must use note./formula./file. prefix", f"Unprefixed key '{key}'", f"Rename '{key}:' to 'note.{key}:'."))
                sm = re.search(r"direction:\s*(\S+)", ln)
                if sm and sm.group(1).strip("'\"") not in ("ASC", "DESC"):
                    issues.append(_issue("BASE_SORT_DIR", c.name, f"{bf.relative_to(c.root)}:L{idx}", "Sort direction must be uppercase ASC or DESC", f"Got '{sm.group(1)}'", "Use ASC or DESC."))

    for cdir_rel in c.data.get("canvas_dirs") or []:
        cdir = c.root / cdir_rel
        if not cdir.is_dir():
            issues.append(_issue("CANVAS_DIR_MISSING", c.name, cdir_rel, "Configured canvas_dirs must exist", "Missing folder.", f"Create {cdir_rel}."))
            continue
        for cf in sorted(cdir.glob("*.canvas")):
            try:
                data = json.loads(cf.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                issues.append(_issue("CANVAS_BAD_JSON", c.name, str(cf.relative_to(c.root)), "Canvas must be valid JSON", str(exc), f"Fix JSON syntax in {cf.name}."))
                continue
            nodes = data.get("nodes", [])
            edges = data.get("edges", [])
            ids = set()
            node_ids = set()
            for n in nodes:
                nid = n.get("id", "")
                if not isinstance(nid, str) or not nid.strip() or nid in ids:
                    issues.append(_issue("CANVAS_BAD_NODE_ID", c.name, str(cf.relative_to(c.root)), "Node ID must be unique non-empty string", f"Invalid or duplicate ID '{nid}'", f"Fix node ID in {cf.name}."))
                ids.add(nid)
                node_ids.add(nid)
                for geom in ("x", "y", "width", "height"):
                    if geom not in n:
                        issues.append(_issue("CANVAS_MISSING_GEOM", c.name, str(cf.relative_to(c.root)), "Node needs x,y,width,height", f"Node {nid} lacks {geom}", f"Add {geom} to {nid} in {cf.name}."))
            for e in edges:
                eid = e.get("id", "")
                if eid in ids:
                    issues.append(_issue("CANVAS_DUP_EDGE_ID", c.name, str(cf.relative_to(c.root)), "Edge ID must be unique", f"Duplicate ID '{eid}'", f"Change edge ID in {cf.name}."))
                ids.add(eid)
                if e.get("fromNode") not in node_ids or e.get("toNode") not in node_ids:
                    issues.append(_issue("CANVAS_DANGLING_EDGE", c.name, str(cf.relative_to(c.root)), "Edge endpoints must exist", f"Edge {eid} references missing node", f"Fix fromNode/toNode in {cf.name}."))
    return issues


def _check_vault_integrity(c: TargetContract) -> list[dict]:
    issues = []
    vrel = c.data.get("vault_dir")
    if not vrel:
        return issues
    vault = c.root / vrel
    if not vault.is_dir():
        return [_issue("VAULT_MISSING", c.name, vrel, "Configured vault_dir must exist", "Missing folder.", f"Create {vrel}.")]

    rev_file = vault / "99_Maintenance/Revision.json"
    if not rev_file.is_file():
        issues.append(_issue("VAULT_NO_REVISION", c.name, f"{vrel}/99_Maintenance/Revision.json", "Revision.json must exist", "Missing pinned revision.", "Rebuild vault Revision.json."))
        return issues
    rev = json.loads(rev_file.read_text(encoding="utf-8"))

    # Check graphify dangling edges if present
    graph_file = vault / "70_Graphify/graphify-out/graph.json"
    if graph_file.is_file():
        gdata = json.loads(graph_file.read_text(encoding="utf-8"))
        nodes = {n["id"] for n in gdata.get("nodes", [])}
        links = gdata.get("links", gdata.get("edges", []))
        dangling = [lk for lk in links if lk.get("source") not in nodes or lk.get("target") not in nodes]
        if dangling:
            issues.append(_issue("GRAPHIFY_DANGLING", c.name, str(graph_file.relative_to(c.root)), "Graphify graph must have 0 dangling edges", f"Found {len(dangling)} dangling edges.", "Rebuild Graphify graph via 70_Graphify/rebuild_graph.py."))
        grun = vault / "70_Graphify/Graph_Run.json"
        if grun.is_file():
            gr_rev = json.loads(grun.read_text(encoding="utf-8")).get("revision")
            if gr_rev and gr_rev != rev.get("revision"):
                issues.append(_issue("GRAPHIFY_STALE_REV", c.name, str(grun.relative_to(c.root)), "Graph_Run revision must match Revision.json", f"{gr_rev} != {rev.get('revision')}", "Run Graphify rebuild and update Revision.json."))

    # Check lookup.py DENIED_PATH enforcement directly via module regex test (fast, no subprocess overhead)
    lookup_py = vault / "00_Indexes/lookup.py"
    if lookup_py.is_file():
        src = lookup_py.read_text(encoding="utf-8")
        m = re.search(r'DENIED_PATH\s*=\s*re\.compile\(\s*r"([^"]+)"(?:\s*r"([^"]+)")?', src)
        if not m:
            issues.append(_issue("LOOKUP_NO_DENIED_REGEX", c.name, str(lookup_py.relative_to(c.root)), "lookup.py must define DENIED_PATH guard", "Missing DENIED_PATH regex.", "Restore DENIED_PATH assessor-block filter in lookup.py."))
    return issues


def _check_curriculum_vault(c: TargetContract) -> list[dict]:
    issues = []
    vrel = c.data.get("vault_dir")
    expected = c.data.get("vault_note_count_exact")
    if vrel and expected is not None:
        vault = c.root / vrel
        all_md = [p for p in vault.rglob("*.md") if ".obsidian" not in p.parts and "graphify-out" not in p.parts]
        if len(all_md) != int(expected):
            issues.append(_issue("CURRICULUM_NOTE_COUNT", c.name, vrel, f"Exact {expected} authored vault .md notes required", f"Found {len(all_md)} authored .md notes.", "Never add or remove files inside English Knowledge Vault/ without re-auditing Vault Audit/."))
    audit_rel = c.data.get("audit_script")
    if audit_rel:
        script = c.root / audit_rel
        if not script.is_file():
            issues.append(_issue("AUDIT_SCRIPT_MISSING", c.name, audit_rel, "Audit script must exist", "File missing.", f"Restore {audit_rel}."))
        else:
            res = subprocess.run([sys.executable, "-B", str(script)], cwd=str(c.root), capture_output=True, text=True, encoding="utf-8", errors="replace")
            if res.returncode != 0:
                issues.append(_issue("AUDIT_SCRIPT_FAILED", c.name, audit_rel, "Audit script must pass", res.stderr.strip() or res.stdout.strip(), f"Fix failures reported by {audit_rel}."))
    return issues


def _check_delivery_studio(c: TargetContract) -> list[dict]:
    issues = []
    theme_rel = c.data.get("theme_file")
    if theme_rel:
        tf = c.root / theme_rel
        if not tf.is_file():
            issues.append(_issue("THEME_MISSING", c.name, theme_rel, "Editorial theme JSON must exist", "Missing file.", f"Restore {theme_rel}."))
        else:
            raw = tf.read_text(encoding="utf-8").upper()
            for tok in ("#FAF9F6", "#FFFFFF", "#1B365D", "#B34A1C"):
                if tok not in raw:
                    issues.append(_issue("THEME_TOKEN_MISSING", c.name, theme_rel, f"60-30-10 token {tok} required", "Color token missing.", f"Restore {tok} in {theme_rel}."))
    for srel in c.data.get("required_scripts") or []:
        if not (c.root / srel).is_file():
            issues.append(_issue("STUDIO_SCRIPT_MISSING", c.name, srel, "Studio verifier script must exist", "Missing script.", f"Restore {srel}."))
    return issues


def validate_target(c: TargetContract, ai_env_root: Path | None = None) -> list[dict]:
    ai_env = (ai_env_root or default_ai_env_root()).resolve()
    issues = validate_contract_schema(c)
    if issues:
        return issues
    issues.extend(_check_agents_and_handoff(c))
    issues.extend(_check_ste_lint(c, ai_env))
    issues.extend(_check_markdown_links(c))

    if c.profile in ("sme-domain", "sme-hub"):
        issues.extend(_check_bases_and_canvases(c))
        if c.profile == "sme-domain":
            issues.extend(_check_vault_integrity(c))
    elif c.profile == "curriculum-vault":
        issues.extend(_check_curriculum_vault(c))
    elif c.profile == "delivery-studio":
        issues.extend(_check_delivery_studio(c))
    return issues
