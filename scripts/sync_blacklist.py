#!/usr/bin/env python3
"""Sync verified scam blacklist from AI-Price-And-Blacklist-CN/data/latest.json."""
import argparse
import json
import re
import urllib.request
from pathlib import Path

RAW_URL = "https://raw.githubusercontent.com/LaoSun0720/AI-Price-And-Blacklist-CN/main/data/latest.json"
ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "data" / "blacklist.json"
README_PATH = ROOT / "README.md"


def load_snapshot(local_path: str | None = None) -> dict:
    if local_path:
        return json.loads(Path(local_path).read_text(encoding="utf-8"))
    req = urllib.request.Request(RAW_URL, headers={"User-Agent": "AIBuy-AntiScam-Sync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_blacklist(snap: dict) -> dict:
    items = []
    for r in snap.get("blacklist") or []:
        items.append({
            "id": r.get("id"),
            "title": r.get("title") or "",
            "account": r.get("account") or "",
            "accountType": r.get("accountType") or "",
            "platform": r.get("platform") or "",
            "riskType": r.get("riskType") or "",
            "amountText": r.get("amountText") or "",
            "date": r.get("date") or "",
            "url": r.get("url") or "https://aibuy.top/risk",
        })
    return {"updatedAt": snap.get("updatedAt") or snap.get("date") or "", "source": "https://aibuy.top/risk", "items": items}


def update_readme(data: dict) -> None:
    if not README_PATH.is_file():
        return
    txt = README_PATH.read_text(encoding="utf-8")
    lines = [
        f"> 同步时间：`{data['updatedAt']}`（完整证据与投诉入口：[aibuy.top/risk](https://aibuy.top/risk)）",
        "",
        "| 编号 | 涉事账号 / 域名 | 风险类型 | 涉及金额 | 摘要 | 详情 |",
        "| ---: | --- | --- | --- | --- | --- |",
    ]
    for it in data["items"]:
        lines.append(
            f"| #{it['id']} | `{it['account']}` | {it['riskType']} | {it['amountText'] or '-'} | "
            f"{it['title'][:64]} | [证据 ↗]({it['url']}) |"
        )
    block = "\n".join(lines)
    new_txt, count = re.subn(
        r"(<!-- BLACKLIST_START -->).*?(<!-- BLACKLIST_END -->)",
        lambda m: f"{m.group(1)}\n{block}\n{m.group(2)}",
        txt,
        flags=re.S,
    )
    if count == 1 and new_txt != txt:
        README_PATH.write_text(new_txt, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--local")
    args = ap.parse_args()
    data = extract_blacklist(load_snapshot(args.local))
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    update_readme(data)
    print(f"SYNCED {len(data['items'])} verified blacklist entries ({data['updatedAt']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
