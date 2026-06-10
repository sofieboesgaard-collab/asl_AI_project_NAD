#!/usr/bin/env python3
"""Re-download the ASL-BIDS example datasets into data/.

The datasets are committed to this repo, so you normally don't need this. Use it only if
data/ is missing or you want a clean copy. Pulls the full-data (real signal) versions from
the ASL-BIDS OSF project (https://osf.io/yru2q/), which are released under CC0.

    python scripts/fetch_data.py            # fetch any missing datasets
    python scripts/fetch_data.py --force    # re-fetch all, overwriting

No third-party dependencies — standard library only.
"""
import argparse
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

OSF_NODE = "yru2q"
NODE_FILES_API = f"https://api.osf.io/v2/nodes/{OSF_NODE}/files/osfstorage/?page%5Bsize%5D=50"
ZIP_URL = "https://files.de-1.osf.io/v1/resources/{node}/providers/osfstorage/{fid}/?zip="

# OSF folder name -> local folder name. OSF names them "asl_001"; we use "asl001".
RENAME = {f"asl_{i:03d}": f"asl{i:03d}" for i in range(1, 6)}

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def discover_folders():
    """Return {osf_folder_name: file_id} for the top-level folders on the OSF node."""
    with urllib.request.urlopen(NODE_FILES_API, timeout=60) as resp:
        payload = json.load(resp)
    out = {}
    for entry in payload["data"]:
        attrs = entry["attributes"]
        if attrs["kind"] == "folder":
            out[attrs["name"]] = entry["id"]
    return out


def fetch_one(name, fid, dest):
    url = ZIP_URL.format(node=OSF_NODE, fid=fid)
    print(f"  downloading {name} -> {dest} ...", flush=True)
    with urllib.request.urlopen(url, timeout=300) as resp:
        blob = resp.read()
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        zf.extractall(dest)
    print(f"  done: {name} ({len(blob) / 1e6:.1f} MB)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="re-fetch even if the folder exists")
    args = ap.parse_args()

    try:
        folders = discover_folders()
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: could not reach the OSF API: {exc}", file=sys.stderr)
        return 1

    fetched = 0
    for osf_name, local_name in RENAME.items():
        fid = folders.get(osf_name)
        if fid is None:
            print(f"  WARNING: {osf_name} not found on OSF, skipping", file=sys.stderr)
            continue
        dest = DATA_DIR / local_name
        if dest.exists() and any(dest.iterdir()) and not args.force:
            print(f"  skip {local_name} (already present; use --force to overwrite)")
            continue
        fetch_one(osf_name, fid, dest)
        fetched += 1

    print(f"\nFinished. {fetched} dataset(s) downloaded into {DATA_DIR}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
