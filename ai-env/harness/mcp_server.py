"""Unified read-only Workspace Harness MCP server across all ai-env governed repositories."""
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from harness.contracts import default_ai_env_root, default_workspace_root, discover_targets
from harness.validators import validate_target

DENIED_PATH = re.compile(
    r"(?:^|[/_. -])(?:assessor|solutions?|private|role_cards?|submission[s]?|unreleased|backup|archive)(?:$|[/_. -])",
    re.I,
)


def _load_vault_lookup(contract):
    vrel = contract.data.get("vault_dir")
    if not vrel:
        return None
    vault = contract.root / vrel
    lk_file = vault / "00_Indexes/lookup.py"
    if not lk_file.is_file():
        return None
    spec = importlib.util.spec_from_file_location(f"lookup_{contract.name.replace('-', '_')}", str(lk_file))
    mod = importlib.util.module_from_spec(spec)
    # Add lookup parent to sys.path temporarily for workbook_cells import
    parent_str = str(lk_file.parent)
    if parent_str not in sys.path:
        sys.path.insert(0, parent_str)
    spec.loader.exec_module(mod)
    return mod.Lookup(vault, contract.root, mod.GRAPHIFY)


def list_domains(ai_env: Path | None = None, ws: Path | None = None) -> dict:
    targets = discover_targets(ai_env, ws)
    out = []
    for t in targets:
        rev = ""
        vrel = t.data.get("vault_dir")
        if vrel:
            rf = t.root / vrel / "99_Maintenance/Revision.json"
            if rf.is_file():
                rev = json.loads(rf.read_text(encoding="utf-8")).get("revision", "")
        out.append({
            "name": t.name,
            "profile": t.profile,
            "root": str(t.root),
            "vault_dir": vrel or "",
            "vault_revision": rev,
            "upstream_handshakes": t.data.get("upstream_handshakes", []),
            "downstream_handshakes": t.data.get("downstream_handshakes", []),
        })
    return {"count": len(out), "domains": out}


def search_federated(query: str, domains: list[str] | None = None, limit: int = 10, ai_env: Path | None = None, ws: Path | None = None) -> dict:
    targets = discover_targets(ai_env, ws)
    wanted = {d.lower() for d in domains} if domains else None
    tokens = [w for w in re.findall(r"[a-z0-9]+", query.lower()) if len(w) >= 2]
    hits = []
    for t in targets:
        if wanted and t.name.lower() not in wanted:
            continue
        if t.profile == "sme-domain":
            lk = _load_vault_lookup(t)
            if lk:
                res = lk.search(query, min(limit, 8))
                for idx, item in enumerate(res.get("matches", res.get("results", []))):
                    hits.append({"domain": t.name, "id": item.get("id"), "title": item.get("title"), "score": item.get("score", 100 - idx), "path": item.get("vault_relative_path", "")})
        elif t.profile == "curriculum-vault" and t.data.get("vault_dir"):
            # Read-only dynamic in-memory scan (writes ZERO files into English Knowledge Vault/)
            vdir = t.root / t.data["vault_dir"]
            for md in vdir.rglob("*.md"):
                if ".obsidian" in md.parts or "graphify-out" in md.parts:
                    continue
                if DENIED_PATH.search(str(md.relative_to(vdir)).replace("\\", "/")):
                    continue
                name_l = md.stem.lower()
                score = sum(1 for tok in tokens if tok in name_l)
                if score > 0:
                    hits.append({"domain": t.name, "id": md.stem, "title": md.stem, "score": score, "path": str(md.relative_to(vdir)).replace("\\", "/")})
    hits.sort(key=lambda x: (-x["score"], x["domain"], str(x["id"])))
    return {"query": query, "count": len(hits[:limit]), "results": hits[:limit]}


def open_evidence(domain: str, identifier: str, locator: str = "", ai_env: Path | None = None, ws: Path | None = None) -> dict:
    targets = {t.name.lower(): t for t in discover_targets(ai_env, ws)}
    t = targets.get(domain.lower())
    if not t:
        return {"status": "error", "reason": f"Unknown domain '{domain}'"}
    if DENIED_PATH.search(identifier) or DENIED_PATH.search(locator):
        return {"status": "denied", "domain": t.name, "reason": "Denied path; assessor/solution/archive paths are blocked."}
    if t.profile == "sme-domain":
        lk = _load_vault_lookup(t)
        if not lk:
            return {"status": "error", "reason": f"Lookup unavailable for '{domain}'"}
        try:
            return {"domain": t.name, **lk.open(identifier, locator)}
        except PermissionError as exc:
            return {"domain": t.name, "status": "denied", "reason": str(exc)}
        except (ValueError, FileNotFoundError) as exc:
            return {"domain": t.name, "status": "error", "reason": str(exc)}
    # Safe read-only fallback for curriculum-vault / sme-hub
    vrel = t.data.get("vault_dir")
    if not vrel:
        return {"status": "error", "reason": f"No vault configured for '{domain}'"}
    vdir = (t.root / vrel).resolve()
    matches = [p for p in vdir.rglob("*.md") if p.stem.lower() == identifier.lower() and ".obsidian" not in p.parts]
    if not matches:
        return {"status": "error", "reason": f"Note '{identifier}' not found in '{domain}'"}
    target = matches[0].resolve()
    target.relative_to(vdir)
    if DENIED_PATH.search(str(target.relative_to(vdir)).replace("\\", "/")):
        return {"domain": t.name, "status": "denied", "reason": "Denied path blocked."}
    content = target.read_text(encoding="utf-8")[:8000]
    return {"domain": t.name, "status": "ok", "path": str(target.relative_to(vdir)).replace("\\", "/"), "content": content}


def trace_path(domain: str, origin_id: str, target_id: str, ai_env: Path | None = None, ws: Path | None = None) -> dict:
    targets = {t.name.lower(): t for t in discover_targets(ai_env, ws)}
    t = targets.get(domain.lower())
    if not t:
        return {"status": "error", "reason": f"Unknown domain '{domain}'"}
    handshakes = {
        "upstream": t.data.get("upstream_handshakes", []),
        "downstream": t.data.get("downstream_handshakes", []),
    }
    if t.profile != "sme-domain":
        return {"domain": t.name, "status": "no_graph", "handshakes": handshakes}
    lk = _load_vault_lookup(t)
    if not lk:
        return {"domain": t.name, "status": "error", "reason": "Lookup unavailable", "handshakes": handshakes}
    try:
        res = lk.relate(origin_id, target_id)
        return {"domain": t.name, **res, "handshakes": handshakes}
    except (ValueError, PermissionError, FileNotFoundError) as exc:
        return {"domain": t.name, "status": "error", "reason": str(exc), "handshakes": handshakes}


def validate_repo(domain: str, ai_env: Path | None = None, ws: Path | None = None) -> dict:
    ai_root = (ai_env or default_ai_env_root()).resolve()
    ws_root = (ws or default_workspace_root()).resolve()
    targets = {t.name.lower(): t for t in discover_targets(ai_root, ws_root)}
    t = targets.get(domain.lower())
    if not t:
        return {"status": "error", "reason": f"Unknown domain '{domain}'"}
    issues = validate_target(t, ai_root)
    return {"domain": t.name, "profile": t.profile, "ok": len(issues) == 0, "issue_count": len(issues), "issues": issues}


def serve_mcp():
    try:
        from mcp.server.mcpserver import MCPServer
    except ImportError:
        from mcp.server.fastmcp import FastMCP as MCPServer
    from mcp.types import ToolAnnotations

    ro = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
    mcp = MCPServer(
        "Workspace Harness",
        instructions="Read-only federated harness across all ai-env governed repos. Always enforce DENIED_PATH and cite source IDs and vault revisions.",
    )

    @mcp.tool(annotations=ro)
    def harness_list_domains() -> dict:
        """List all enrolled repositories, profiles, vault revisions, and handshakes."""
        return list_domains()

    @mcp.tool(annotations=ro)
    def harness_search(query: str, domains: list[str] | None = None, limit: int = 10) -> dict:
        """Search across enrolled domain vaults (read-only, DENIED_PATH protected)."""
        return search_federated(query, domains, limit)

    @mcp.tool(annotations=ro)
    def harness_open_evidence(domain: str, identifier: str, locator: str = "") -> dict:
        """Open a hash-verified note or source locator from an enrolled domain."""
        return open_evidence(domain, identifier, locator)

    @mcp.tool(annotations=ro)
    def harness_trace_path(domain: str, origin_id: str, target_id: str) -> dict:
        """Trace a directed Graphify path inside a domain and return cross-repo handshakes."""
        return trace_path(domain, origin_id, target_id)

    @mcp.tool(annotations=ro)
    def harness_validate_repo(domain: str) -> dict:
        """Run deterministic harness contract validation on an enrolled domain (read-only)."""
        return validate_repo(domain)

    mcp.run(transport="stdio")


if __name__ == "__main__":
    serve_mcp()
