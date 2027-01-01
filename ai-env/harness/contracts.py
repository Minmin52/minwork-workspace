"""Discover and validate harness.json contracts across all ai-env governed targets."""
import json
from dataclasses import dataclass
from pathlib import Path

VALID_PROFILES = {
    "harness-controller",
    "sme-domain",
    "sme-hub",
    "curriculum-vault",
    "delivery-studio",
}
REQUIRED_KEYS = ("schema_version", "name", "profile", "agents_file", "handoff_file")


@dataclass
class TargetContract:
    name: str
    root: Path
    contract_path: Path
    data: dict

    @property
    def profile(self) -> str:
        return self.data["profile"]


def default_ai_env_root() -> Path:
    return Path(__file__).resolve().parents[1]


def default_workspace_root() -> Path:
    return default_ai_env_root().parent


def discover_targets(ai_env_root: Path | None = None, workspace_root: Path | None = None) -> list[TargetContract]:
    """Return enrolled targets: ai-env root, sub-workspaces with harness.json, and enabled repos."""
    ai_env = (ai_env_root or default_ai_env_root()).resolve()
    ws = (workspace_root or ai_env.parent).resolve()
    repos_dir = ws / "repos"
    candidates: list[Path] = [ai_env]

    # Sub-workspaces inside ai-env (e.g., coach-studio)
    for child in sorted(ai_env.iterdir()):
        if child.is_dir() and (child / "harness.json").is_file():
            candidates.append(child)

    # Enabled Git repos from manifests/repos.json
    manifest_file = ai_env / "manifests" / "repos.json"
    if manifest_file.is_file():
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        for entry in manifest.get("repos", []):
            if not entry.get("enabled", False):
                continue
            rdir = repos_dir / entry["name"]
            if rdir.is_dir():
                candidates.append(rdir)

    targets: list[TargetContract] = []
    seen: set[Path] = set()
    for path in candidates:
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        cpath = resolved / "harness.json"
        if not cpath.is_file():
            continue
        data = json.loads(cpath.read_text(encoding="utf-8"))
        targets.append(TargetContract(name=data.get("name", resolved.name), root=resolved, contract_path=cpath, data=data))
    return targets


def validate_contract_schema(contract: TargetContract) -> list[dict]:
    issues: list[dict] = []
    data = contract.data
    for key in REQUIRED_KEYS:
        if key not in data or data[key] in (None, ""):
            issues.append({
                "code": "CONTRACT_MISSING_KEY",
                "repo": contract.name,
                "file": str(contract.contract_path),
                "violated_invariant": f"harness.json must define '{key}'",
                "why": "The harness verifier and MCP server require typed contract metadata.",
                "fix_command_or_edit": f"Add '{key}' to {contract.contract_path}.",
            })
    if data.get("schema_version") != 1:
        issues.append({
            "code": "CONTRACT_SCHEMA_VERSION",
            "repo": contract.name,
            "file": str(contract.contract_path),
            "violated_invariant": "schema_version must equal 1",
            "why": "Unsupported harness contract schema version.",
            "fix_command_or_edit": "Set \"schema_version\": 1 in harness.json.",
        })
    if data.get("profile") not in VALID_PROFILES:
        issues.append({
            "code": "CONTRACT_INVALID_PROFILE",
            "repo": contract.name,
            "file": str(contract.contract_path),
            "violated_invariant": f"profile must be one of {sorted(VALID_PROFILES)}",
            "why": "Profile selects which deterministic checks apply.",
            "fix_command_or_edit": "Set profile to a supported tier in harness.json.",
        })
    return issues
