"""Machine-local JSONL telemetry ledger under D:\\Antigravity\\cache\\harness\\."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_TELEMETRY = Path(r"D:\Antigravity\cache\harness\telemetry.jsonl")


def record_event(event: dict, path: Path | None = None) -> bool:
    target = path or DEFAULT_TELEMETRY
    payload = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "machine": os.environ.get("COMPUTERNAME", "unknown"),
        **event,
    }
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
        return True
    except OSError:
        return False
