# -*- coding: utf-8 -*-
"""Download HuggingFace model files using urllib (no httpx SSL issues)"""
import urllib.request
import json
import os
import sys
import shutil
from pathlib import Path

MODEL = "wambugu71/crop_leaf_diseases_vit"
CACHE_DIR = Path(__file__).resolve().parent.parent / "models" / "cache"
HF_URL = f"https://huggingface.co/{MODEL}/resolve/main"
HEADERS = {"User-Agent": "Mozilla/5.0"}


def download_file(url, dest):
    if dest.exists():
        print(f"  [SKIP] {dest.name} already exists")
        return True
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        resp = urllib.request.urlopen(req, timeout=120)
        size = int(resp.headers.get("Content-Length", 0))
        size_mb = size / (1024 * 1024) if size else 0
        dest.parent.mkdir(parents=True, exist_ok=True)
        downloaded = 0
        with open(dest, "wb") as f:
            while True:
                chunk = resp.read(4194304)  # 4MB
                if not chunk:
                    break
                f.write(chunk)
                downloaded += len(chunk)
                if size and size_mb > 1:
                    pct = downloaded / size * 100
                    mb_done = downloaded / (1024 * 1024)
                    print(f"\r  [{dest.name}]: {mb_done:.0f}/{size_mb:.0f}MB ({pct:.0f}%)", end="", flush=True)
        if size and size_mb > 1:
            print(f"\r  [OK] {dest.name}: {size_mb:.1f}MB download complete" + " " * 10)
        else:
            print(f"  [OK] {dest.name}")
        return True
    except Exception as e:
        print(f"\n  [FAIL] {dest.name}: {e}")
        if dest.exists():
            dest.unlink()
        return False


def main():
    print(f"Downloading model: {MODEL}")
    print(f"Cache dir: {CACHE_DIR}")
    print()

    # 1. Get file list from HF API
    print("[1/3] Fetching file list...")
    index_url = f"https://huggingface.co/api/models/{MODEL}"
    req = urllib.request.Request(index_url, headers=HEADERS)
    resp = urllib.request.urlopen(req, timeout=30)
    info = json.loads(resp.read())

    siblings = info.get("siblings", [])
    needed_files = ["config.json", "preprocessor_config.json", "model.safetensors"]
    files_to_dl = [s["rfilename"] for s in siblings if s["rfilename"] in needed_files]
    print(f"  Files to download: {len(files_to_dl)}: {files_to_dl}")

    # 2. Download
    print("\n[2/3] Downloading files...")
    for fname in files_to_dl:
        url = f"{HF_URL}/{fname}"
        dest = CACHE_DIR / fname
        if not download_file(url, dest):
            print(f"Download failed for {fname}")
            sys.exit(1)

    # 3. Copy to models dir (for local loading)
    print("\n[3/3] Setting up local model directory...")
    local_dir = CACHE_DIR.parent / "wambugu71--crop_leaf_diseases_vit"
    local_dir.mkdir(parents=True, exist_ok=True)
    for fname in files_to_dl:
        src = CACHE_DIR / fname
        dst = local_dir / fname
        if src.exists() and not dst.exists():
            shutil.copy2(str(src), str(dst))
            print(f"  Copied {fname} to local dir")

    print(f"\nModel cached at: {local_dir}")
    print("Done! Now start the server with: python run.py")


if __name__ == "__main__":
    main()
