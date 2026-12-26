"""Download every raw file into data/raw. Files already present are kept.

    python pipeline/download.py            fetch what is missing
    python pipeline/download.py --refresh  fetch everything again
    python pipeline/download.py --check    compare the files here with the checksums in data/SOURCES.csv
"""
import csv
import datetime as dt
import hashlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from sources import SOURCES

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
LOG = ROOT / "data" / "SOURCES.csv"


def looks_wrong(path):
    """Web errors often arrive as small HTML or JSON pages with a normal name."""
    if path.stat().st_size < 500:
        return "too small"
    head = path.read_bytes()[:300].lstrip().lower()
    if head.startswith((b"<!doctype", b"<html")):
        return "a web page, not data"
    return None


def fetch(name, refresh):
    url = SOURCES[name][0]
    path = RAW / name
    if path.exists() and not refresh:
        return name, "kept"
    part = RAW / (name + ".part")
    run = subprocess.run(["curl", "-fsSL", "--retry", "3", "-A", "Mozilla/5.0", "-m", "1500", "-o", str(part), url],
                         capture_output=True, text=True)
    if run.returncode:
        return name, "FAILED " + run.stderr.strip()[-150:]
    if problem := looks_wrong(part):
        return name, "FAILED " + problem
    part.replace(path)
    return name, "downloaded"


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check():
    """Publishers update their files. This shows which ones differ from those behind the paper."""
    changed = False
    with LOG.open() as f:
        for r in csv.DictReader(f):
            path = RAW / r["file"]
            status = "not here" if not path.exists() else "same" if sha(path) == r["sha256"] else "CHANGED"
            changed |= status == "CHANGED"
            print(f"{r['file']:48} {status}")
    sys.exit(changed)


def main():
    if "--check" in sys.argv:
        check()
    RAW.mkdir(parents=True, exist_ok=True)
    refresh = "--refresh" in sys.argv
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda n: fetch(n, refresh), SOURCES))
        for name, status in results:
            print(f"{name:48} {status}")
        have = [n for n in SOURCES if (RAW / n).exists()]
        sums = list(pool.map(lambda n: sha(RAW / n), have))
    old = list(csv.reader(LOG.open()))[1:] if LOG.exists() else []
    with LOG.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "measures", "publisher", "url", "downloaded", "bytes", "sha256"])
        for n, s in zip(have, sums):
            st = (RAW / n).stat()
            day = dt.date.fromtimestamp(st.st_mtime).isoformat()
            w.writerow([n, SOURCES[n][2], SOURCES[n][1], SOURCES[n][0], day, st.st_size, s])
        # the two big archives may be deleted after extract.py; their record stays
        w.writerows(r for r in old if r[0] in SOURCES and r[0] not in have)
    if any(s.startswith("FAILED") for _, s in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
