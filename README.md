# 🛡️ 2027 AI 账号 / 代充 / 中转站防骗核验 CLI & 留证清单

购买 ChatGPT Plus/Pro、Claude、Cursor、Gemini 账号或充值 API 中转站前，先用一条命令核验商家/域名/QQ/微信是否命中社区黑名单，并生成标准留证清单。

## 已核验黑名单（每 12 小时自动同步）

<!-- BLACKLIST_START -->
> 同步时间：`2027-01-02 12:15 CST`（完整证据与投诉入口：[aibuy.top/risk](https://aibuy.top/risk)）

| 编号 | 涉事账号 / 域名 | 风险类型 | 涉及金额 | 摘要 | 详情 |
| ---: | --- | --- | --- | --- | --- |
| #64 | `zl.lingxuapi.com` | 交易风险预警 | ¥149.75 | LXAI（zl.lingxuapi.com / QQ 646244428）Claude 暗乘 1.70× 假 Token 偷倍率 | [证据 ↗](https://aibuy.top/share/risk/64) |
| #63 | `2447728213` | 交易风险预警 | ¥55.00 | QQ 2447728213 打包售卖 11 个所谓“二验”ChatGPT 账号（¥55），大量无换绑资格或已过期且拒不退款 | [证据 ↗](https://aibuy.top/share/risk/63) |
| #46 | `zH201__1` | 中转站跑路 / 关站 | ¥20 | “郝难人AI / 自动化凯哥”承诺随便退却偷改按次计费，拖延换 Sub2API 后注销拉黑跑路 | [证据 ↗](https://aibuy.top/share/risk/46) |
| #45 | `ai.max66.xyz` | 中转站跑路 / 关站 | ¥388 | MaxAI / MaxAPI（ai.max66.xyz / lingzhan.xyz）虚假宣传自部署、涨价拒退、全员禁言且 40 | [证据 ↗](https://aibuy.top/share/risk/45) |
<!-- BLACKLIST_END -->

## 快速使用

```bash
# 1. 核验域名 / QQ / 微信（可附带商品描述做暗话风险扫描）
python3 verify_merchant.py "https://example-shop.com" --desc "UPI渠道无质保"

# 2. 联网拉取最新黑名单后核验
python3 verify_merchant.py "646244428" --online

# 3. 生成下单前与维权留证单
python3 evidence_pack.py --merchant "示例店" --product "GPT Plus 满月" --amount "¥59.8" --warranty "按日折算" > order-check.md

# 4. 运行测试
python3 -m unittest test_verifier.py
```

## 配套防骗与比价生态

- 在线防骗库与提交曝光：[aibuy.top/risk](https://aibuy.top/risk) ｜ 完整底价库：[aibuy.top/deals](https://aibuy.top/deals)
- [Sub2API-NewAPI-Relay-Benchmark-CN](https://github.com/LaoSun0720/Sub2API-NewAPI-Relay-Benchmark-CN)（虚标倍率探针）
- [Local-2FA-TOTP-Vault-CN](https://laosun0720.github.io/Local-2FA-TOTP-Vault-CN/)（离线 2FA 工具）

MIT License © 2027 AIBuy
