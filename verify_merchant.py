#!/usr/bin/env python3
"""Check a merchant, domain, QQ/WeChat ID, or listing description against AIBuy blacklist & risk signals."""
import argparse
import json
import re
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "blacklist.json"
REMOTE_RAW = "https://raw.githubusercontent.com/LaoSun0720/AI-Account-Anti-Scam-Verifier-CN/main/data/blacklist.json"

RISK_PATTERNS = [
    (r"无质保|不质保|不包首登|不售后|售出不退", "高风险售后条款：明确无质保或不包首登，翻车难以维权"),
    (r"upi", "UPI 渠道提示：常见于短保/无保日抛号，封禁与掉订阅率高，勿当满月正价买"),
    (r"1\.7\s*[x×倍]|虚标|假\s*token|偷倍率", "中转倍率异常关键词：建议先用 billing_units 探针测算真实扣费"),
    (r"wildcard|野卡", "WildCard 停服风险提示：谨防借「续费/替代激活」诱导先款转账"),
    (r"私下|先款|走微信直接转|口令红包", "脱离平台担保：私下转账无发卡站仲裁与退款通道"),
    (r"降智|轮询", "降智/轮询提示：属于低价共享/车位特性，务必核对是否符合你的业务要求"),
]


def normalize_query(q: str) -> str:
    s = q.strip().lower()
    if s.startswith("http://") or s.startswith("https://"):
        host = urlparse(s).netloc.lower()
        return host[4:] if host.startswith("www.") else host
    return s


def load_blacklist(online: bool = False) -> list[dict]:
    if online:
        req = urllib.request.Request(REMOTE_RAW, headers={"User-Agent": "AIBuy-Verify-CLI/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8")).get("items") or []
    return json.loads(DATA_PATH.read_text(encoding="utf-8")).get("items") or []


def audit_query(query: str, items: list[dict], listing_text: str = "") -> dict:
    nq = normalize_query(query)
    hits = []
    for it in items:
        acc = str(it.get("account") or "").lower()
        title = str(it.get("title") or "").lower()
        if nq and (nq in acc or (acc and acc in nq) or nq in title):
            hits.append(it)
    blob = (query + " " + listing_text).lower()
    warnings = [msg for pat, msg in RISK_PATTERNS if re.search(pat, blob, re.I)]
    verdict = "HIGH_RISK" if hits else ("WARN" if warnings else "CLEAR_LOCAL")
    return {
        "query": query,
        "verdict": verdict,
        "blacklistHits": hits,
        "keywordWarnings": warnings,
        "moreInfoUrl": "https://aibuy.top/risk",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify merchant/domain/QQ/WeChat against AIBuy scam blacklist")
    ap.add_argument("query", help="Domain, QQ, WeChat ID, shop URL, or merchant name")
    ap.add_argument("--desc", default="", help="Optional product listing text for risk-keyword audit")
    ap.add_argument("--online", action="store_true", help="Fetch latest blacklist.json from GitHub")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    res = audit_query(args.query, load_blacklist(args.online), args.desc)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[{res['verdict']}] 查询对象: {res['query']}")
        for h in res["blacklistHits"]:
            print(f"  🚨 命中黑名单 #{h['id']}: {h['title']} ({h['url']})")
        for w in res["keywordWarnings"]:
            print(f"  ⚠️  {w}")
        if res["verdict"] == "CLEAR_LOCAL":
            print("  ✅ 本地已核验黑名单未命中（仍建议按 evidence_pack.py 留证并查看 https://aibuy.top/risk）")
    return 1 if res["verdict"] == "HIGH_RISK" else 0


if __name__ == "__main__":
    raise SystemExit(main())
