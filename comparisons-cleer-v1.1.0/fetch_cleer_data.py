"""Download the CLEER data files used by the notebooks.

The CLEER data (Sustainable AI Group, https://github.com/sustainableaigroup/CLEER) is licensed
CC BY-NC 4.0 and is not redistributed in this repository. This script downloads the four files
from a pinned commit and checks their SHA-256 digests, so every run uses exactly the release
the analysis was built on.

Usage:  python fetch_cleer_data.py            (writes into ./auxiliary_data)
        from fetch_cleer_data import ensure_cleer_data; ensure_cleer_data("auxiliary_data")
"""
import hashlib
import os
import sys
import urllib.request
from datetime import datetime, timezone

REPO = "sustainableaigroup/CLEER"
COMMIT = "ed242ea21e511a4406bfeb3fe92411026dd221b5"   # release 1.1.0 (0926): generated 2026-11-30, data updated 2026-09-29
UPSTREAM_DIR = "data/v1"
FILES = {
    "models.json":              "a6ac263d176f257298661ef13f1a2eb7e0bf2c6591b3e52323da391d9f7f061c",
    "cleer-dashboard-data.csv": "6a75e78b5adb8d7f28e7768e98ac0f0fa0078fca46c424ebb21a3f49513dd0f8",
    "meta.json":                "14a6131820d7dc7f9ea88d813376cf225c278dc65ac866c3e14c19fc8794e86a",
    "schema.md":                "0e0d403f834b5d89bf6a834f8825e6d474004aa3e78fd51dd97aad2a579a3cca",
}


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_cleer_data(data_dir="auxiliary_data", verbose=True):
    """Download any missing or modified CLEER file into data_dir and verify its SHA-256."""
    os.makedirs(data_dir, exist_ok=True)
    fetched = []
    for name, digest in FILES.items():
        path = os.path.join(data_dir, name)
        if os.path.exists(path) and _sha256(path) == digest:
            continue
        url = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/{UPSTREAM_DIR}/{name}"
        tmp = path + ".part"
        urllib.request.urlretrieve(url, tmp)
        got = _sha256(tmp)
        if got != digest:
            os.remove(tmp)
            raise RuntimeError(f"SHA-256 mismatch for {name}: expected {digest}, got {got}")
        os.replace(tmp, path)
        fetched.append(name)
    if fetched:
        with open(os.path.join(data_dir, "PROVENANCE.txt"), "w") as f:
            f.write(f"COMMIT:{COMMIT}\nSOURCE:https://github.com/{REPO}\n"
                    f"FETCHED:{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n"
                    "LICENSE:CC BY-NC 4.0 (Sustainable AI Group)\n")
    if verbose:
        state = f"downloaded {', '.join(fetched)}" if fetched else "already present"
        print(f"CLEER data @ {COMMIT[:7]}: {state}; SHA-256 verified")
    return fetched


if __name__ == "__main__":
    ensure_cleer_data(sys.argv[1] if len(sys.argv) > 1 else "auxiliary_data")
