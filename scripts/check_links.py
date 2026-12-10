#!/usr/bin/env python3
"""Concurrent liveness checker for all 100 reference websites in references/styles-20.json."""
import concurrent.futures
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

STYLES_PATH = Path(__file__).resolve().parent.parent / "references" / "styles-20.json"


def check_one(item: tuple) -> dict:
    style_id, name, url = item
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; PortfolioLinkChecker/1.0)"},
        method="HEAD",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return {"styleId": style_id, "name": name, "url": url, "status": resp.status, "ok": resp.status < 400}
    except urllib.error.HTTPError as e:
        if e.code in (403, 405):
            return {"styleId": style_id, "name": name, "url": url, "status": e.code, "ok": True, "note": "bot-shield/head-blocked"}
        return {"styleId": style_id, "name": name, "url": url, "status": e.code, "ok": False}
    except Exception as e:
        return {"styleId": style_id, "name": name, "url": url, "status": 0, "ok": False, "error": str(e)[:80]}


def main():
    styles = json.loads(STYLES_PATH.read_text(encoding="utf-8"))
    tasks = [(s["id"], site["name"], site["url"]) for s in styles for site in s.get("sites", [])]
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        results = list(ex.map(check_one, tasks))
    dead = [r for r in results if not r["ok"]]
    summary = {"total": len(results), "alive": len(results) - len(dead), "deadCount": len(dead), "dead": dead}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    sys.exit(0 if not dead else 1)


if __name__ == "__main__":
    main()
