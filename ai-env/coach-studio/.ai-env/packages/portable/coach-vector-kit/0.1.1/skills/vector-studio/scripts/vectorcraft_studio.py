# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "click>=8.1.0",
#   "Pillow>=11.0.0",
#   "prompt_toolkit>=3.0.40",
# ]
# ///
"""PEP 723 launcher for cli-anything-vectorcraft (`uv run vectorcraft_studio.py ...`)."""

from pathlib import Path
import sys

sys.dont_write_bytecode = True

HARNESS_DIR = Path(__file__).resolve().parents[1] / "agent-harness"
if str(HARNESS_DIR) not in sys.path:
    sys.path.insert(0, str(HARNESS_DIR))

from cli_anything.vectorcraft.vectorcraft_cli import main  # noqa: E402

if __name__ == "__main__":
    main()
