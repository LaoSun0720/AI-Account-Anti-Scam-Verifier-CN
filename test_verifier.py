#!/usr/bin/env python3
"""Unit tests for verify_merchant.py, evidence_pack.py, and sync_blacklist.py."""
import json
import unittest
from pathlib import Path
from verify_merchant import audit_query, normalize_query
from evidence_pack import build_checklist
from scripts.sync_blacklist import extract_blacklist


class TestVerifier(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"id": 64, "account": "zl.lingxuapi.com", "title": "LXAI QQ 646244428 Claude 暗乘 1.70×", "riskType": "交易风险预警", "url": "https://aibuy.top/share/risk/64"},
        ]

    def test_domain_url_hit(self):
        self.assertEqual(normalize_query("https://www.zl.lingxuapi.com/pricing"), "zl.lingxuapi.com")
        res = audit_query("https://zl.lingxuapi.com/login", self.items)
        self.assertEqual(res["verdict"], "HIGH_RISK")
        self.assertEqual(len(res["blacklistHits"]), 1)

    def test_qq_hit_in_title(self):
        res = audit_query("646244428", self.items)
        self.assertEqual(res["verdict"], "HIGH_RISK")

    def test_keyword_warn_and_clean(self):
        warn = audit_query("unknown.shop", self.items, "UPI 渠道 无质保 不退不换")
        self.assertEqual(warn["verdict"], "WARN")
        self.assertGreaterEqual(len(warn["keywordWarnings"]), 2)
        clean = audit_query("clean-shop.example", self.items, "正规卡充带官方账单")
        self.assertEqual(clean["verdict"], "CLEAR_LOCAL")

    def test_evidence_pack(self):
        md = build_checklist("DemoShop", "ChatGPT Plus 30天", "¥59.8", "按日折算")
        self.assertIn("DemoShop", md)
        self.assertIn("aibuy.top/risk", md)

    def test_sync_extract(self):
        sample_p = Path(__file__).resolve().parent.parent.parent / "sample_latest.json"
        if not sample_p.is_file():
            self.skipTest("sample_latest.json not present")
        out = extract_blacklist(json.loads(sample_p.read_text(encoding="utf-8")))
        self.assertGreaterEqual(len(out["items"]), 1)


if __name__ == "__main__":
    unittest.main()
