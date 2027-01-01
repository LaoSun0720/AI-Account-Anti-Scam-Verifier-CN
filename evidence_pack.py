#!/usr/bin/env python3
"""Generate a standardized Markdown pre-purchase & dispute evidence checklist."""
import argparse
from datetime import datetime


def build_checklist(merchant: str, product: str, amount: str, warranty: str, order_id: str = "") -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"""# AI 数字商品下单核验与维权留证单

- **生成时间**：{now}
- **商家 / 站点**：{merchant}
- **购买规格**：{product}
- **实付金额**：{amount}
- **承诺质保**：{warranty}
- **订单号**：{order_id or "（下单后填写）"}

## 一、付款前 6 项必问核验
- [ ] 是否为独享账号？邮箱是否允许改密 / 换绑 2FA？
- [ ] 属于「官方正价卡充 / 礼品卡」还是「UPI / 共享车位 / 仅反代」？
- [ ] 「质保 30 天」是 **全额补发 / 按日折算退款** 还是 **仅换一次**？
- [ ] 出现二验（短信/邮箱）时是否提供取信链接或包换？
- [ ] 若是 API 中转站：是否支持小额实测 Claude `billing_units` 与并发流速？
- [ ] 是否已用 `verify_merchant.py` 与 [aibuy.top/risk](https://aibuy.top/risk) 查过涉事域名/QQ/微信？

## 二、付款与首登录屏留证
- [ ] 保留商品详情页完整截图（含价格、质保原文、商家店铺链接）
- [ ] 保留支付凭证（支付宝/微信/USDT 链上 TxID）
- [ ] 从「复制发货卡密 → 首登账号 → 检查订阅状态」全程一镜录屏
- [ ] 如遇翻车/虚标：导出 API 响应头、扣费明细与聊天记录完整截图

> 提交社区曝光核验或查询更多避坑案例：[https://aibuy.top/risk](https://aibuy.top/risk) ｜ 采购指南：[07 号售后证据清单](https://aibuy.top/guides/07-subscription-warranty-evidence.html)
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--merchant", required=True)
    ap.add_argument("--product", required=True)
    ap.add_argument("--amount", required=True)
    ap.add_argument("--warranty", default="待商家书面确认")
    ap.add_argument("--order-id", default="")
    args = ap.parse_args()
    print(build_checklist(args.merchant, args.product, args.amount, args.warranty, args.order_id))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
