"""Open-license Iconify lookup, token recoloring, caching, and provenance logging."""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from cli_anything.vectorcraft.core.theme import load_theme, resolve_color


ICONIFY_API = "https://api.iconify.design"
ICONIFY_CACHE_DIR = Path(r"D:\Workspace\local\coach-studio\stencils\iconify-cache")
RECORD_PROVENANCE_SCRIPT = Path(
    r"D:\Workspace\ai-env\coach-studio\plugins\coach-pedagogy\skills\source-harvester\scripts\record_provenance.py"
)

ALLOWED_COLLECTIONS: dict[str, str] = {
    "lucide": "ISC",
    "tabler": "MIT",
    "heroicons": "MIT",
    "feather": "MIT",
    "phosphor": "MIT",
    "mdi-light": "MIT",
}


class IconifyError(RuntimeError):
    """Raised when Iconify validation, download, or licensing fails."""


def validate_icon_id(icon_id: str) -> tuple[str, str, str]:
    if ":" not in icon_id:
        raise IconifyError(f"Invalid icon id '{icon_id}'. Expected format '<prefix>:<name>' (e.g. 'lucide:shield').")
    prefix, name = icon_id.split(":", 1)
    prefix = prefix.strip().lower()
    name = name.strip().lower()
    if prefix not in ALLOWED_COLLECTIONS:
        allowed = ", ".join(sorted(ALLOWED_COLLECTIONS))
        raise IconifyError(
            f"Collection '{prefix}' is not in the permissive-license allowlist ({allowed})."
        )
    if not re.fullmatch(r"[a-z0-9-]+", name):
        raise IconifyError(f"Invalid icon name '{name}'.")
    return prefix, name, ALLOWED_COLLECTIONS[prefix]


def recolor_svg(svg_text: str, color_hex: str) -> str:
    """Replace currentColor / hard-coded monochrome fills/strokes with an editorial token color."""
    updated = re.sub(r"currentColor", color_hex, svg_text, flags=re.IGNORECASE)
    return updated


def search_icons(query: str, *, limit: int = 12, prefix: str | None = None) -> dict[str, Any]:
    prefixes = [prefix.strip().lower()] if prefix else sorted(ALLOWED_COLLECTIONS)
    if prefix and prefix.strip().lower() not in ALLOWED_COLLECTIONS:
        allowed = ", ".join(sorted(ALLOWED_COLLECTIONS))
        raise IconifyError(f"Prefix '{prefix}' is not allowlisted. Allowed: {allowed}")

    params = {"query": query, "limit": str(limit), "prefixes": ",".join(prefixes)}
    url = f"{ICONIFY_API}/search?{urlencode(params)}"
    req = Request(url, headers={"User-Agent": "coach-studio-vectorcraft/0.1"})
    with urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    icons = [
        {
            "id": item,
            "collection": item.split(":", 1)[0],
            "license": ALLOWED_COLLECTIONS.get(item.split(":", 1)[0], "UNKNOWN"),
        }
        for item in data.get("icons", [])
        if ":" in item and item.split(":", 1)[0] in ALLOWED_COLLECTIONS
    ]
    return {"query": query, "total": len(icons), "icons": icons}


def fetch_icon(
    icon_id: str,
    *,
    token: str = "navy",
    size: int = 48,
    package_dir: Path | str | None = None,
    cache_dir: Path | str | None = None,
) -> dict[str, Any]:
    prefix, name, license_name = validate_icon_id(icon_id)
    theme = load_theme()
    color_hex = resolve_color(token, theme)
    c_dir = Path(cache_dir or ICONIFY_CACHE_DIR).expanduser().resolve()
    c_dir.mkdir(parents=True, exist_ok=True)
    raw_cache = c_dir / f"{prefix}_{name}.svg"
    url = f"{ICONIFY_API}/{prefix}/{name}.svg?width={size}&height={size}"

    cached = raw_cache.is_file()
    if cached:
        svg_raw = raw_cache.read_text(encoding="utf-8")
    else:
        req = Request(url, headers={"User-Agent": "coach-studio-vectorcraft/0.1"})
        with urlopen(req, timeout=15) as resp:
            svg_raw = resp.read().decode("utf-8")
        if "<svg" not in svg_raw.lower():
            raise IconifyError(f"Unexpected non-SVG response from {url}")
        raw_cache.write_text(svg_raw, encoding="utf-8")

    colored = recolor_svg(svg_raw, color_hex)
    colored_path = c_dir / f"{prefix}_{name}_{token.lower()}.svg"
    colored_path.write_text(colored, encoding="utf-8")

    provenance_recorded = False
    if package_dir and RECORD_PROVENANCE_SCRIPT.is_file():
        src_id = f"ICON-{prefix.upper()}-{name.upper()}"
        subprocess.run(
            [
                sys.executable,
                str(RECORD_PROVENANCE_SCRIPT),
                "--dir", str(Path(package_dir).expanduser().resolve()),
                "--id", src_id,
                "--type", "web",
                "--title", f"Iconify icon {prefix}:{name}",
                "--url", f"https://icon-sets.iconify.design/{prefix}/{name}/",
                "--notes", f"License: {license_name} ({prefix} collection via Iconify API); recolored to {token} ({color_hex}).",
            ],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=15,
            check=True,
        )
        provenance_recorded = True

    return {
        "status": "ok",
        "id": f"{prefix}:{name}",
        "license": license_name,
        "token": token,
        "color": color_hex,
        "cached": cached,
        "rawPath": str(raw_cache),
        "svgPath": str(colored_path),
        "provenanceRecorded": provenance_recorded,
    }
