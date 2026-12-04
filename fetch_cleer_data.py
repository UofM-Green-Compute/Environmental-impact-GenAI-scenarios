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
COMMIT = "457c70e3f9a79d7af5770f16e5fd41bd4adaa46b"   # release 2026-09-09, schema v1.0.0
UPSTREAM_DIR = "data/v1"
FILES = {
    "models.json":              "522f5e1c4dc8ebd9251576b820b7ef9367299fc7a16022233329baf311a47aae",
    "cleer-dashboard-data.csv": "8e1aa9b2c43ddd07fcb030d72b56c1d9ccccef19e4d2a57cb57663d70689254c",
    "meta.json":                "7283872148179509afaba863941d5877bfa5e456d2bca88bd39806829697eec5",
    "schema.md":                "d13e380f970806813db6a66ac110775dc396983d66e8856000af46808ec71230",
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
