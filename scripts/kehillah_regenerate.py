"""Run the library and study generators in their documented order.

    python scripts/kehillah_regenerate.py [root]

The order is the one in docs/implementation/2026-12-18-catalog-audit.md. Run it after any change
to the catalog, the reading tables or the topic tables. With no change it leaves the tree as it
was, so `git diff` afterwards shows only what the change did.
"""
import subprocess
import sys
import time
from pathlib import Path

ORDER = (
    "library_catalog", "writing_landmarks", "writing_sparks", "writing_artifact_loc",
    "writing_mastery_values", "book_contracts", "book_merchant", "book_offer_text",
    "crisis_loss_lists", "generate_ledger_assessment", "generate_ledger_view",
    "library_condition", "build_flag_scope_values", "study_completion", "study_flow",
    "study_read_preview", "study_guidance", "study_option_tooltips", "learning_window",
    "reading_option_groups", "reading_ways_gui", "study_gallery",
)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
    for name in ORDER:
        start = time.time()
        run = subprocess.run([sys.executable, f"kehillah_{name}.py"], cwd=root / "scripts",
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(f"{name}: {time.time() - start:.0f}s", flush=True)
        if run.returncode:
            sys.exit(f"{name} failed:\n{run.stdout[-1500:]}\n{run.stderr[-3000:]}")


if __name__ == "__main__":
    main()
