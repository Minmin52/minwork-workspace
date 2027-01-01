"""Deterministically build the federated Business Library Obsidian Hub using knap templates."""
import csv
import json
import re
import shutil
import subprocess
import tempfile
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

REPO = Path(__file__).resolve().parents[1]
REPOS_ROOT = REPO.parent
VAULT = REPO / "Business Library"
TPL_DIR = REPO / "templates"
DENIED = re.compile(r"(?:^|[/_. -])(?:assessor|solutions?|private|role_cards?|submission[s]?|unreleased|backup|archive)(?:$|[/_. -])", re.I)

DOMAINS = [
    {
        "domain": "markets",
        "title": "Markets — Environment, Sizing, Pricing & GTM",
        "repo": "markets",
        "vault_name": "Market Knowledge Vault",
        "vault_dir": "Market Knowledge Vault",
        "kpi_csv": "Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv",
        "scope": "Macro PESTLE, industry structure, bottoms-up SOM, ADAMS segmentation, B2B buying centers, price waterfalls, and route-to-market channels (MK01-MK06).",
    },
    {
        "domain": "sales",
        "title": "Sales — Territories, Pipeline, KAM, Incentives & NRR",
        "repo": "sales",
        "vault_name": "Sales Knowledge Vault",
        "vault_dir": "Sales Knowledge Vault",
        "kpi_csv": "Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv",
        "scope": "Territory sizing, pipeline velocity, consultative B2B deals, upfront deposits, trade promotion ROI, margin-protected commissions, NRR, and S&OP commits (SL01-SL06).",
    },
    {
        "domain": "procurements",
        "title": "Procurements — S2P, O2C & Operations Management V3",
        "repo": "procurements",
        "vault_name": "Procurement Knowledge Vault",
        "vault_dir": "Procurement Knowledge Vault",
        "kpi_csv": "Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Metric_Dictionary_V3.csv",
        "scope": "Procurement Parts A-E (R0-R12) plus Operations Manager V3 (M01-M10): TCO, RFx, AR/AP reconciliation, 13-week cash, FEFO inventory, and WBR/MBR governance.",
    },
    {
        "domain": "finance",
        "title": "Finance — Accounting, Costing, FP&A, Treasury, CapEx & Tax",
        "repo": "finance",
        "vault_name": "Finance Knowledge Vault",
        "vault_dir": "Finance Knowledge Vault",
        "kpi_csv": "Sources/00_Curriculum_Blueprint/Metric_Dictionary_V1.csv",
        "scope": "IFRS 15/VAS 14 accrual revenue, Account 511/521 rebates, IAS 2 costing, flexed FP&A, CCC/liquidity, WACC/NPV/IRR CapEx, COSO controls, CIT 20%, and Decree 70 e-invoices (FN01-FN06).",
    },
]


def safe_slug(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", text).strip("_")[:80]


def obs_uri(vault_name: str, rel_file: str = "") -> str:
    base = f"obsidian://open?vault={quote(vault_name)}"
    if rel_file:
        clean = rel_file.replace("\\", "/")
        if clean.endswith(".md"):
            clean = clean[:-3]
        base += f"&file={quote(clean)}"
    return base


def knap_batch(template: Path, items: list[dict], out_dir: Path, filename_key: str):
    """Render all items in one fast knap batch invocation per category."""
    knap_bin = shutil.which("knap") or shutil.which("knap.cmd") or "knap"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.md"):
        old.unlink()
    if not items:
        return
    # Guarantee unique safe filenames for batch output
    payload = []
    seen = set()
    for item in items:
        row = dict(item)
        slug = safe_slug(str(row[filename_key]))
        if slug in seen:
            i = 2
            while f"{slug}_{i}" in seen:
                i += 1
            slug = f"{slug}_{i}"
        seen.add(slug)
        row["_out_name"] = slug
        payload.append(row)
    with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False) as tf:
        json.dump(payload, tf, ensure_ascii=False)
        tmp_json = Path(tf.name)
    try:
        res = subprocess.run(
            [
                knap_bin, "batch", str(template),
                "--data", str(tmp_json),
                "--format", "json",
                "--output-dir", str(out_dir),
                "--filename", "{{ _out_name }}.md",
                "--overwrite",
            ],
            capture_output=True, text=True, encoding="utf-8", errors="replace"
        )
        if res.returncode != 0:
            raise RuntimeError(f"knap batch failed on {out_dir}: {res.stderr}\n{res.stdout}")
    finally:
        tmp_json.unlink(missing_ok=True)


def main():
    today = date.today().isoformat()
    domain_cards, module_cards, kpi_cards, playbook_cards, case_cards, source_cards = [], [], [], [], [], []
    catalog = {"generated_date": today, "domains": {}, "totals": {}}

    for cfg in DOMAINS:
        rpath = REPOS_ROOT / cfg["repo"]
        vpath = rpath / cfg["vault_dir"]
        rev_data = json.loads((vpath / "99_Maintenance/Revision.json").read_text(encoding="utf-8"))
        rev = rev_data["revision"]

        k_rows = [json.loads(ln) for ln in (vpath / "00_Indexes/Knowledge_Index.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        s_rows = [json.loads(ln) for ln in (vpath / "00_Indexes/Source_Index.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]

        # Filter out any denied paths strictly
        k_rows = [r for r in k_rows if not DENIED.search(r.get("vault_relative_path", ""))]
        s_rows = [r for r in s_rows if not DENIED.search(r.get("path", ""))]

        mod_counts = defaultdict(int)
        for r in k_rows:
            mod = str(r.get("module") or "Cross-functional")
            mod_counts[mod] += 1
            rec_item = {
                "id": f"{cfg['domain'].upper()}-{r['id']}",
                "title": r.get("title", r["id"]),
                "record_type": r.get("type", "note"),
                "domain": cfg["domain"],
                "repo": cfg["repo"],
                "module": mod,
                "case_id": r.get("case_id", ""),
                "vault_name": cfg["vault_name"],
                "vault_revision": rev,
                "obsidian_url": obs_uri(cfg["vault_name"], r.get("vault_relative_path", "")),
                "summary": r.get("summary", ""),
            }
            if r.get("type") == "case":
                case_cards.append(rec_item)
            else:
                playbook_cards.append(rec_item)

        for mod, cnt in sorted(mod_counts.items()):
            module_cards.append({
                "id": f"{cfg['domain'].upper()}-{safe_slug(mod)}",
                "domain": cfg["domain"],
                "repo": cfg["repo"],
                "module": mod,
                "note_count": cnt,
                "vault_name": cfg["vault_name"],
                "vault_revision": rev,
                "obsidian_url": obs_uri(cfg["vault_name"]),
            })

        # KPI CSV
        kpi_path = rpath / cfg["kpi_csv"]
        kpi_count = 0
        if kpi_path.is_file():
            with kpi_path.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    kid = row.get("metric_id") or row.get("id") or ""
                    if not kid:
                        continue
                    kpi_count += 1
                    kpi_cards.append({
                        "id": f"{cfg['domain'].upper()}-{kid}",
                        "metric_name": row.get("metric_name") or row.get("name") or kid,
                        "domain": cfg["domain"],
                        "repo": cfg["repo"],
                        "module": row.get("module") or row.get("modules") or "Cross-functional",
                        "formula": row.get("formula") or "",
                        "grain": row.get("grain") or "",
                        "unit": row.get("unit") or "",
                        "window_cutoff": row.get("window_cutoff") or row.get("window") or row.get("cadence") or "",
                        "owner": row.get("owner") or "",
                        "threshold_rule": row.get("threshold_rule") or row.get("threshold") or "",
                        "action": row.get("action") or "",
                        "source_id": row.get("source_id") or row.get("source") or "",
                        "vault_revision": rev,
                        "obsidian_url": obs_uri(cfg["vault_name"]),
                    })

        # Sources (cap clean catalog cards to every registered source)
        for s in s_rows:
            source_cards.append({
                "id": f"{cfg['domain'].upper()}-{s['id']}",
                "title": s.get("title", s["id"]),
                "domain": cfg["domain"],
                "repo": cfg["repo"],
                "publisher": s.get("publisher", ""),
                "version": s.get("version", ""),
                "eligibility": s.get("eligibility", ""),
                "vault_name": cfg["vault_name"],
                "vault_revision": rev,
                "url": s.get("url", ""),
                "obsidian_url": obs_uri(cfg["vault_name"], f"40_Sources/{s['id']}.md"),
            })

        domain_cards.append({
            "id": f"DOM-{cfg['domain'].upper()}",
            "title": cfg["title"],
            "domain": cfg["domain"],
            "repo": cfg["repo"],
            "vault_name": cfg["vault_name"],
            "vault_revision": rev,
            "note_count": len(k_rows),
            "source_count": len(s_rows),
            "kpi_count": kpi_count,
            "scope": cfg["scope"],
            "obsidian_url": obs_uri(cfg["vault_name"]),
        })

        catalog["domains"][cfg["domain"]] = {
            "repo": cfg["repo"],
            "vault_name": cfg["vault_name"],
            "vault_revision": rev,
            "notes": len(k_rows),
            "sources": len(s_rows),
            "kpis": kpi_count,
            "modules": len(mod_counts),
        }

    # Render via knap!
    knap_batch(TPL_DIR / "domain.knap.md", domain_cards, VAULT / "10_Domains", "id")
    knap_batch(TPL_DIR / "module.knap.md", module_cards, VAULT / "20_Modules", "id")
    knap_batch(TPL_DIR / "kpi.knap.md", kpi_cards, VAULT / "30_KPI_Catalog", "id")
    knap_batch(TPL_DIR / "record.knap.md", playbook_cards, VAULT / "40_Playbooks", "id")
    knap_batch(TPL_DIR / "record.knap.md", case_cards, VAULT / "50_Cases", "id")
    knap_batch(TPL_DIR / "source.knap.md", source_cards, VAULT / "60_Sources", "id")

    catalog["totals"] = {
        "domains": len(domain_cards),
        "modules": len(module_cards),
        "kpis": len(kpi_cards),
        "playbooks_and_knowledge": len(playbook_cards),
        "cases": len(case_cards),
        "sources": len(source_cards),
    }

    (VAULT / "00_Indexes").mkdir(parents=True, exist_ok=True)
    (VAULT / "00_Indexes/Federated_Catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (VAULT / "99_Maintenance").mkdir(parents=True, exist_ok=True)
    (VAULT / "99_Maintenance/Revision.json").write_text(json.dumps({
        "revision": f"{today}.federated-{len(playbook_cards)+len(case_cards)}",
        "date": today,
        "upstream_revisions": {k: v["vault_revision"] for k, v in catalog["domains"].items()},
        "totals": catalog["totals"],
    }, indent=2) + "\n", encoding="utf-8")
    print("LIBRARY_BUILD_OK", json.dumps(catalog["totals"]))


if __name__ == "__main__":
    main()
