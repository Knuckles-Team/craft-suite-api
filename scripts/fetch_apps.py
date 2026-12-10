#!/usr/bin/env python
"""Download the app packages in tests/apps.manifest.json, verify them and extract them.

Each package is checked against its recorded sha256 (a mismatch fails) and
extracted with ``dpkg-deb -x`` into ``<dest>/<app>``; nothing is installed.
Point ``CRAFT_SUITE_APPS_DIR`` at ``<dest>`` to run the live registry test.

Usage: python scripts/fetch_apps.py DEST [--cache DIR]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

MANIFEST = Path(__file__).resolve().parent.parent / "tests" / "apps.manifest.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch(entry: dict[str, str], cache: Path) -> Path:
    target = cache / entry["deb"]
    if not target.exists() or sha256(target) != entry["sha256"]:
        urllib.request.urlretrieve(
            entry["url"], target
        )  # https URL from the committed manifest
    found = sha256(target)
    if found != entry["sha256"]:
        raise SystemExit(
            f"{entry['deb']}: sha256 {found} != manifest {entry['sha256']}"
        )
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dest", type=Path)
    parser.add_argument("--cache", type=Path, default=None)
    args = parser.parse_args(argv)
    cache = args.cache or args.dest / ".debs"
    cache.mkdir(parents=True, exist_ok=True)
    for entry in json.loads(MANIFEST.read_text(encoding="utf-8"))["apps"]:
        deb = fetch(entry, cache)
        out = args.dest / entry["app"]
        out.mkdir(parents=True, exist_ok=True)
        subprocess.run(["dpkg-deb", "-x", str(deb), str(out)], check=True)
        print(f"ok {entry['app']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
