"""
Dataset caching utility for XWorld Phase 2 notebooks.

Resolution order for each dataset:
  1. Phase 2 cache — notebooks_phase_2/data/<filename>
  2. Phase 1 cache — notebooks/data/<filename>      (read only, never written)
  3. Origin        — download_fn(), saved to the Phase 2 cache

Usage (run notebooks from notebooks_phase_2/):
    from data_utils import get_dataset
    raw = get_dataset('co2_mm_mlo.csv', fetch_co2)   # fetch_co2 returns bytes
"""
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
PHASE1_DATA_DIR = Path(__file__).parent.parent / "notebooks" / "data"


def get_dataset(filename: str, download_fn) -> bytes:
    """Return raw bytes for a dataset, caching it in the Phase 2 cache on first download."""
    for folder in (DATA_DIR, PHASE1_DATA_DIR):
        local = folder / filename
        if local.exists():
            return local.read_bytes()

    content = download_fn()
    DATA_DIR.mkdir(exist_ok=True)
    (DATA_DIR / filename).write_bytes(content)
    print(f"  [{filename}] downloaded from origin, saved to notebooks_phase_2/data/")
    return content
