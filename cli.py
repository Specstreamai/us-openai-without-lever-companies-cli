#!/usr/bin/env python3
"""Zero dependency Python CLI to inspect the US Companies Using OpenAI Without Lever 2026 CSV sample or query the live SpecStream API."""

from __future__ import annotations

import argparse
import csv
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

SAMPLE_CSV = Path(__file__).with_name("sample.csv")
FULL_DATASET_URL = "https://specstream.ai/data/subprocessor-hypermatrix-lists/using-openai-without-lever-in-us"
API_BASE = "https://specstream.ai/api/v1"


def query_live_api(query: str, limit: int, api_key: str) -> dict:
    url = f"{API_BASE}/search?" + urllib.parse.urlencode({"q": query, "limit": limit})
    headers = {"User-Agent": "SpecStreamCLI/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect the SpecStream sample CSV or query the live SpecStream API.")
    ap.add_argument("--search", default="", help="Case insensitive substring filter across sample columns.")
    ap.add_argument("--live-query", default="", help="Run a live web data query via the SpecStream API (uses SPECSTREAM_API_KEY).")
    ap.add_argument("--limit", type=int, default=10, help="Maximum rows to print.")
    ap.add_argument("--json", action="store_true", help="Output matching rows as JSON.")
    args = ap.parse_args()

    if args.live_query:
        api_key = os.environ.get("SPECSTREAM_API_KEY", "").strip()
        if not api_key:
            print("Set SPECSTREAM_API_KEY to run live queries. Get $2 free API credit at https://specstream.ai/app")
            return 1
        result = query_live_api(args.live_query, max(1, args.limit), api_key)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    q = args.search.strip().lower()
    with SAMPLE_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if q:
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    out = rows[: max(1, args.limit)]
    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        for i, r in enumerate(out, 1):
            vals = " | ".join(f"{k}={v}" for k, v in list(r.items())[:5])
            print(f"{i}. {vals}")
        print(f"\nShowing {len(out)} of {len(rows)} matching sample rows. Full dataset (1,469 rows): {FULL_DATASET_URL}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
