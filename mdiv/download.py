"""Fetch only the pinned benchmark inputs required for an experiment."""
from pathlib import Path
import time

import requests

from .artifacts import checksum
from filelock import FileLock

MAGB = ("Sherirto/MAGB", "73a2a07864bbbffe969fbe349e92e588c3e138da")
MMGRAPH = ("mm-graph-org/mm-graph", "c707a3203b77a153f11370a05d2a9be6571f7670")


def fetch(root, source, folder, names):
    repo, revision = source
    base = f"https://huggingface.co"
    listing = requests.get(f"{base}/api/datasets/{repo}/tree/{revision}/{folder}", timeout=30)
    listing.raise_for_status()
    entries = {Path(item["path"]).name: item for item in listing.json()}
    for name in names:
        entry = entries[name]
        target = Path(root) / folder / name
        expected = entry.get("lfs", {}).get("oid")
        if target.exists() and target.stat().st_size == entry["size"] and (
            expected is None or checksum(target) == expected
        ):
            continue
        print(f"Fetching {folder}/{name} ({entry['size'] / 1e6:.1f} MB)", flush=True)
        target.parent.mkdir(parents=True, exist_ok=True)
        with FileLock(str(target) + ".lock"):
            if target.exists() and target.stat().st_size == entry["size"] and (
                expected is None or checksum(target) == expected
            ):
                continue
            temp = target.with_suffix(target.suffix + "." + revision + ".part")
            url = f"{base}/datasets/{repo}/resolve/{revision}/{entry['path']}"
            download_ranges(url, temp, entry["size"])
            if temp.stat().st_size != entry["size"] or (expected and checksum(temp) != expected):
                temp.unlink()
                raise ValueError(f"Integrity check failed for {name}")
            temp.replace(target)


def download_ranges(url, temp, size):
    failures = 0
    while not temp.exists() or temp.stat().st_size < size:
        start = temp.stat().st_size if temp.exists() else 0
        end = min(start + 32 * 1024 ** 2, size) - 1
        try:
            with requests.get(url, params={"offset": start}, headers={"Range": f"bytes={start}-{end}"},
                              stream=True, timeout=(20, 90)) as response:
                response.raise_for_status()
                if response.status_code == 206:
                    if response.headers.get("Content-Range") != f"bytes {start}-{end}/{size}":
                        raise ValueError("Unexpected byte range returned by dataset host")
                elif start or int(response.headers.get("Content-Length", 0)) != size:
                    raise ValueError("Dataset host did not honor range request")
                with temp.open("ab") as output:
                    for chunk in response.iter_content(1024 * 1024):
                        output.write(chunk)
            failures = 0
        except requests.RequestException:
            failures += 1
            if failures >= 4:
                raise
            time.sleep(2 ** failures)
